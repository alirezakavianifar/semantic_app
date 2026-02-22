"""
Semantic change measurement module.

Calculates metrics to quantify semantic evolution of concepts across
time periods using aligned embeddings.
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Tuple, Optional
from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity
import json


def get_concept_vector(model: Word2Vec, concept: str) -> Optional[np.ndarray]:
    """
    Get vector representation of a concept from model.
    
    Args:
        model: Word2Vec model
        concept: Concept string (may contain underscores)
        
    Returns:
        Concept vector or None if not found
    """
    # Try exact match first
    if concept in model.wv:
        return model.wv[concept]
    
    # Try variants
    variants = [
        concept.replace('_', ' '),
        concept.replace(' ', '_'),
        concept.replace('-', '_'),
        concept.lower(),
        concept.upper()
    ]
    
    for variant in variants:
        if variant in model.wv:
            return model.wv[variant]
    
    return None


def cosine_similarity_vectors(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two vectors.
    
    Args:
        v1: First vector
        v2: Second vector
        
    Returns:
        Cosine similarity value (between -1 and 1)
    """
    # Reshape to 2D for sklearn
    v1 = v1.reshape(1, -1)
    v2 = v2.reshape(1, -1)
    
    similarity = cosine_similarity(v1, v2)[0][0]
    return float(similarity)


def nearest_neighbors(model: Word2Vec, concept: str, k: int = 20,
                     exclude_concept: bool = True) -> List[Tuple[str, float]]:
    """
    Find k nearest neighbors of a concept in embedding space.
    
    Args:
        model: Word2Vec model
        concept: Concept string
        k: Number of neighbors to return
        exclude_concept: Whether to exclude the concept itself from results
        
    Returns:
        List of (word, similarity) tuples, sorted by similarity
    """
    concept_vec = get_concept_vector(model, concept)
    if concept_vec is None:
        return []
    
    # Get most similar words
    try:
        similar_words = model.wv.most_similar(concept, topn=k*2)  # Get extra in case we need to filter
    except KeyError:
        return []
    
    # Filter out the concept itself if requested
    if exclude_concept:
        similar_words = [(word, sim) for word, sim in similar_words 
                        if word.lower() != concept.lower()]
    
    return similar_words[:k]


def neighborhood_overlap(neighbors_p1: List[Tuple[str, float]], 
                        neighbors_p2: List[Tuple[str, float]], 
                        top_n: int = 20) -> float:
    """
    Calculate Jaccard similarity (overlap) between two neighbor sets.
    
    Args:
        neighbors_p1: Neighbors from period 1 (list of (word, similarity) tuples)
        neighbors_p2: Neighbors from period 2 (list of (word, similarity) tuples)
        top_n: Number of top neighbors to consider
        
    Returns:
        Jaccard similarity score (between 0 and 1)
    """
    # Extract just the words
    words_p1 = {word for word, _ in neighbors_p1[:top_n]}
    words_p2 = {word for word, _ in neighbors_p2[:top_n]}
    
    if not words_p1 or not words_p2:
        return 0.0
    
    intersection = len(words_p1 & words_p2)
    union = len(words_p1 | words_p2)
    
    if union == 0:
        return 0.0
    
    jaccard = intersection / union
    return jaccard


def vector_displacement(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Calculate L2 norm (Euclidean distance) between two vectors.
    
    Args:
        v1: First vector
        v2: Second vector
        
    Returns:
        L2 norm (displacement magnitude)
    """
    displacement = np.linalg.norm(v2 - v1)
    return float(displacement)


def cosine_similarity_across_periods(concept: str, aligned_models: Dict[str, Word2Vec],
                                    base_period: Optional[str] = None) -> pd.DataFrame:
    """
    Calculate cosine similarity of a concept across all periods.
    
    Args:
        concept: Concept string to analyze
        aligned_models: Dictionary mapping period names to aligned models
        base_period: Period to use as baseline (default: first period)
        
    Returns:
        DataFrame with similarity scores per period
    """
    periods = list(aligned_models.keys())
    
    if base_period is None:
        base_period = periods[0]
    
    # Get base vector
    base_model = aligned_models[base_period]
    base_vector = get_concept_vector(base_model, concept)
    
    if base_vector is None:
        print(f"Warning: Concept '{concept}' not found in base period {base_period}")
        return pd.DataFrame()
    
    results = []
    
    for period in periods:
        model = aligned_models[period]
        period_vector = get_concept_vector(model, concept)
        
        if period_vector is None:
            similarity = None
        else:
            if period == base_period:
                similarity = 1.0
            else:
                similarity = cosine_similarity_vectors(base_vector, period_vector)
        
        results.append({
            'period': period,
            'similarity_to_base': similarity
        })
    
    df = pd.DataFrame(results)
    return df


def calculate_all_metrics(concepts: List[str], aligned_models: Dict[str, Word2Vec],
                         top_n_neighbors: int = 20) -> pd.DataFrame:
    """
    Calculate all semantic change metrics for all concepts across all periods.
    
    Args:
        concepts: List of concept strings to analyze
        aligned_models: Dictionary mapping period names to aligned models
        top_n_neighbors: Number of neighbors to consider for overlap calculation
        
    Returns:
        DataFrame with all metrics for each concept-period combination
    """
    periods = list(aligned_models.keys())
    base_period = periods[0]
    
    all_results = []
    
    for concept in concepts:
        print(f"\nCalculating metrics for concept: {concept}")
        
        # Get base period vector and neighbors
        base_model = aligned_models[base_period]
        base_vector = get_concept_vector(base_model, concept)
        
        if base_vector is None:
            print(f"  Warning: Concept '{concept}' not found in base period")
            continue
        
        base_neighbors = nearest_neighbors(base_model, concept, k=top_n_neighbors)
        
        # Calculate metrics for each period
        for period in periods:
            model = aligned_models[period]
            period_vector = get_concept_vector(model, concept)
            
            if period_vector is None:
                print(f"  Warning: Concept '{concept}' not found in period {period}")
                continue
            
            # Cosine similarity to base
            if period == base_period:
                similarity = 1.0
                overlap = 1.0
                displacement = 0.0
            else:
                similarity = cosine_similarity_vectors(base_vector, period_vector)
                period_neighbors = nearest_neighbors(model, concept, k=top_n_neighbors)
                overlap = neighborhood_overlap(base_neighbors, period_neighbors, top_n_neighbors)
                displacement = vector_displacement(base_vector, period_vector)
            
            # Get period neighbors for reporting
            period_neighbors = nearest_neighbors(model, concept, k=top_n_neighbors)
            
            all_results.append({
                'concept': concept,
                'period': period,
                'similarity_to_base': similarity,
                'neighborhood_overlap': overlap,
                'displacement': displacement,
                'neighbors': [word for word, _ in period_neighbors[:10]]  # Top 10 for reference
            })
    
    df = pd.DataFrame(all_results)
    return df


def save_metrics(metrics_df: pd.DataFrame, output_path: str) -> None:
    """
    Save metrics DataFrame to CSV file.
    
    Args:
        metrics_df: DataFrame with semantic change metrics
        output_path: Path to save CSV file
    """
    from pathlib import Path
    
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Save main metrics (excluding neighbors list for CSV)
    csv_df = metrics_df.drop(columns=['neighbors'], errors='ignore')
    csv_df.to_csv(output_file, index=False)
    
    print(f"Metrics saved to {output_file}")
    
    # Also save full version with neighbors as JSON
    json_file = output_file.with_suffix('.json')
    records = metrics_df.to_dict('records')
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    
    print(f"Full metrics with neighbors saved to {json_file}")


def load_metrics(metrics_path: str) -> pd.DataFrame:
    """
    Load metrics DataFrame from CSV file.
    
    Args:
        metrics_path: Path to CSV file
        
    Returns:
        DataFrame with semantic change metrics
    """
    df = pd.read_csv(metrics_path)
    return df


def get_neighbor_evolution(concept: str, aligned_models: Dict[str, Word2Vec],
                          k: int = 20) -> pd.DataFrame:
    """
    Get evolution of nearest neighbors across periods.
    
    Args:
        concept: Concept string
        aligned_models: Dictionary mapping period names to aligned models
        k: Number of neighbors to retrieve per period
        
    Returns:
        DataFrame with neighbors per period
    """
    periods = list(aligned_models.keys())
    
    evolution_data = []
    
    for period in periods:
        model = aligned_models[period]
        neighbors = nearest_neighbors(model, concept, k=k)
        
        for rank, (word, similarity) in enumerate(neighbors, 1):
            evolution_data.append({
                'period': period,
                'rank': rank,
                'neighbor': word,
                'similarity': similarity
            })
    
    df = pd.DataFrame(evolution_data)
    return df

