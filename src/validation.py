"""
Validation and robustness checking module.

Performs sensitivity analysis and baseline comparisons to validate
semantic evolution findings.
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional
from gensim.models import Word2Vec
from src.embeddings import train_embeddings
from src.semantic_change import calculate_all_metrics, cosine_similarity_vectors, get_concept_vector
import json


def sensitivity_analysis(base_config: Dict, variations: Dict,
                        tokenized_periods: Dict[str, List[List[str]]],
                        concepts: List[str]) -> Dict:
    """
    Perform sensitivity analysis by varying hyperparameters.
    
    Args:
        base_config: Base configuration dictionary
        variations: Dictionary with hyperparameter variations to test
        tokenized_periods: Dictionary mapping period names to tokenized documents
        concepts: List of concept strings to analyze
        
    Returns:
        Dictionary with sensitivity analysis results
    """
    results = {
        'base_config': base_config,
        'variations': variations,
        'results': {}
    }
    
    print("\nPerforming sensitivity analysis...")
    
    # Test each variation
    for var_name, var_values in variations.items():
        print(f"\nTesting variation: {var_name}")
        var_results = {}
        
        for var_value in var_values:
            print(f"  Testing {var_name} = {var_value}")
            
            # Create modified config
            test_config = base_config.copy()
            if var_name in test_config['embeddings']:
                test_config['embeddings'] = test_config['embeddings'].copy()
                test_config['embeddings'][var_name] = var_value
            
            # Train models with modified config
            try:
                from src.embeddings import train_all_embeddings
                models = train_all_embeddings(tokenized_periods, test_config)
                
                # Align models
                from src.alignment import align_embeddings_sequential
                aligned_models = align_embeddings_sequential(models, test_config)
                
                # Calculate metrics
                metrics = calculate_all_metrics(concepts, aligned_models)
                
                # Store summary statistics
                var_results[str(var_value)] = {
                    'mean_similarity': metrics['similarity_to_base'].mean(),
                    'std_similarity': metrics['similarity_to_base'].std(),
                    'min_similarity': metrics['similarity_to_base'].min(),
                    'max_similarity': metrics['similarity_to_base'].max(),
                    'mean_displacement': metrics['displacement'].mean(),
                    'std_displacement': metrics['displacement'].std()
                }
                
            except Exception as e:
                print(f"    Error with {var_name}={var_value}: {e}")
                var_results[str(var_value)] = {'error': str(e)}
        
        results['results'][var_name] = var_results
    
    return results


def train_static_baseline(all_periods: List[List[str]], config: Dict) -> Word2Vec:
    """
    Train a single static embedding model using all periods combined.
    
    This serves as a baseline to compare against time-aware models.
    
    Args:
        all_periods: List of tokenized documents from all periods combined
        config: Configuration dictionary
        
    Returns:
        Trained Word2Vec model
    """
    print("\nTraining static baseline model (all periods combined)...")
    
    # Flatten all periods into single corpus
    combined_corpus = []
    for period_docs in all_periods:
        combined_corpus.extend(period_docs)
    
    print(f"  Total documents: {len(combined_corpus)}")
    print(f"  Total tokens: {sum(len(doc) for doc in combined_corpus)}")
    
    # Train with same hyperparameters
    model = train_embeddings("static_baseline", combined_corpus, config)
    
    return model


def compare_to_static_baseline(aligned_models: Dict[str, Word2Vec],
                               static_model: Word2Vec, concepts: List[str]) -> pd.DataFrame:
    """
    Compare time-period models to static baseline.
    
    Args:
        aligned_models: Dictionary mapping period names to aligned models
        static_model: Static baseline model
        concepts: List of concept strings
        
    Returns:
        DataFrame with comparison metrics
    """
    comparison_results = []
    
    for concept in concepts:
        static_vec = get_concept_vector(static_model, concept)
        if static_vec is None:
            continue
        
        for period, model in aligned_models.items():
            period_vec = get_concept_vector(model, concept)
            if period_vec is None:
                continue
            
            similarity = cosine_similarity_vectors(static_vec, period_vec)
            displacement = np.linalg.norm(period_vec - static_vec)
            
            comparison_results.append({
                'concept': concept,
                'period': period,
                'similarity_to_static': similarity,
                'displacement_from_static': displacement
            })
    
    df = pd.DataFrame(comparison_results)
    return df


def statistical_test(results: pd.DataFrame, metric_column: str = 'similarity_to_base') -> Dict:
    """
    Perform basic statistical tests on semantic change metrics.
    
    Args:
        results: DataFrame with semantic change metrics
        metric_column: Column name to analyze
        
    Returns:
        Dictionary with statistical test results
    """
    stats = {
        'metric': metric_column,
        'descriptive_stats': {},
        'period_comparisons': {}
    }
    
    # Descriptive statistics
    stats['descriptive_stats'] = {
        'mean': float(results[metric_column].mean()),
        'std': float(results[metric_column].std()),
        'min': float(results[metric_column].min()),
        'max': float(results[metric_column].max()),
        'median': float(results[metric_column].median())
    }
    
    # Compare periods
    periods = sorted(results['period'].unique())
    
    for i, period1 in enumerate(periods):
        for period2 in periods[i+1:]:
            period1_data = results[results['period'] == period1][metric_column]
            period2_data = results[results['period'] == period2][metric_column]
            
            if len(period1_data) > 0 and len(period2_data) > 0:
                mean_diff = float(period1_data.mean() - period2_data.mean())
                
                stats['period_comparisons'][f"{period1}_vs_{period2}"] = {
                    'mean_difference': mean_diff,
                    'period1_mean': float(period1_data.mean()),
                    'period2_mean': float(period2_data.mean())
                }
    
    return stats


def validate_alignment_quality(aligned_models: Dict[str, Word2Vec],
                               anchor_words: List[str]) -> Dict:
    """
    Validate quality of embedding alignment.
    
    Args:
        aligned_models: Dictionary mapping period names to aligned models
        anchor_words: List of anchor words used for alignment
        
    Returns:
        Dictionary with alignment quality metrics
    """
    from src.alignment import extract_anchor_vectors
    
    periods = sorted(aligned_models.keys())
    
    quality_metrics = {
        'anchor_words_used': len(anchor_words),
        'period_comparisons': {}
    }
    
    # Compare anchor word positions across periods
    for i, period1 in enumerate(periods):
        for period2 in periods[i+1:]:
            model1 = aligned_models[period1]
            model2 = aligned_models[period2]
            
            try:
                vecs1, anchors1 = extract_anchor_vectors(model1, anchor_words)
                vecs2, anchors2 = extract_anchor_vectors(model2, anchor_words)
                
                # Find common anchors
                common_anchors = list(set(anchors1) & set(anchors2))
                
                if len(common_anchors) > 0:
                    # Get vectors for common anchors
                    common_vecs1 = np.array([vecs1[anchors1.index(a)] for a in common_anchors])
                    common_vecs2 = np.array([vecs2[anchors2.index(a)] for a in common_anchors])
                    
                    # Calculate average cosine similarity
                    similarities = []
                    for v1, v2 in zip(common_vecs1, common_vecs2):
                        sim = cosine_similarity_vectors(v1, v2)
                        similarities.append(sim)
                    
                    avg_similarity = np.mean(similarities)
                    
                    quality_metrics['period_comparisons'][f"{period1}_vs_{period2}"] = {
                        'common_anchors': len(common_anchors),
                        'average_similarity': float(avg_similarity),
                        'min_similarity': float(np.min(similarities)),
                        'max_similarity': float(np.max(similarities))
                    }
            
            except Exception as e:
                quality_metrics['period_comparisons'][f"{period1}_vs_{period2}"] = {
                    'error': str(e)
                }
    
    return quality_metrics


def run_validation(models: Dict[str, Word2Vec], config: Dict,
                  tokenized_periods: Optional[Dict[str, List[List[str]]]] = None,
                  metrics: Optional[pd.DataFrame] = None) -> Dict:
    """
    Run comprehensive validation suite.
    
    Args:
        models: Dictionary mapping period names to models
        config: Configuration dictionary
        tokenized_periods: Optional tokenized documents for sensitivity analysis
        metrics: Optional pre-computed metrics DataFrame
        
    Returns:
        Dictionary with validation results
    """
    validation_results = {
        'statistical_tests': {},
        'validation_summary': {}
    }
    
    print("\n" + "="*60)
    print("Running Validation Suite")
    print("="*60)
    
    # Statistical tests on metrics if available
    if metrics is not None:
        print("\nPerforming statistical tests...")
        validation_results['statistical_tests']['similarity'] = statistical_test(
            metrics, 'similarity_to_base'
        )
        validation_results['statistical_tests']['displacement'] = statistical_test(
            metrics, 'displacement'
        )
        
        print(f"  Similarity statistics:")
        print(f"    Mean: {validation_results['statistical_tests']['similarity']['descriptive_stats']['mean']:.3f}")
        print(f"    Std: {validation_results['statistical_tests']['similarity']['descriptive_stats']['std']:.3f}")
    
    # Basic validation summary
    validation_results['validation_summary'] = {
        'num_periods': len(models),
        'periods_analyzed': list(models.keys()),
        'vocabulary_sizes': {
            period: len(model.wv.index_to_key) 
            for period, model in models.items()
        }
    }
    
    print("\nValidation summary:")
    print(f"  Periods analyzed: {validation_results['validation_summary']['num_periods']}")
    for period, vocab_size in validation_results['validation_summary']['vocabulary_sizes'].items():
        print(f"  {period}: {vocab_size:,} vocabulary words")
    
    return validation_results


def save_validation_results(validation_results: Dict, output_path: str) -> None:
    """
    Save validation results to JSON file.
    
    Args:
        validation_results: Dictionary with validation results
        output_path: Path to save JSON file
    """
    from pathlib import Path
    
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(validation_results, f, indent=2, ensure_ascii=False, default=str)
    
    print(f"\nValidation results saved to {output_file}")

