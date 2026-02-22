"""
Embedding alignment module using Orthogonal Procrustes analysis.

Aligns embeddings from different time periods into the same vector space
to enable meaningful semantic evolution analysis.
"""

import numpy as np
from typing import List, Dict
from gensim.models import Word2Vec
from scipy.linalg import orthogonal_procrustes
from collections import Counter


def find_anchor_words(models: List[Word2Vec], min_freq: int = 10, 
                     min_periods: int = 3) -> List[str]:
    """
    Find stable anchor words that appear across multiple periods.
    
    Anchor words should be high-frequency common terms that are likely
    to maintain stable meaning across time periods.
    
    Args:
        models: List of Word2Vec models (one per period)
        min_freq: Minimum frequency in vocabulary to consider
        min_periods: Minimum number of periods word must appear in
        
    Returns:
        List of anchor word strings
    """
    # Collect vocabulary from all models
    all_vocabs = []
    vocab_freqs = []
    
    for model in models:
        vocab = set(model.wv.index_to_key)
        all_vocabs.append(vocab)
        
        # Get word frequencies (approximate from model's vocabulary)
        freq_dict = {}
        for word in vocab:
            # Try to get frequency from model if available
            try:
                freq_dict[word] = model.wv.get_vecattr(word, 'count', 1)
            except:
                freq_dict[word] = 1
        vocab_freqs.append(freq_dict)
    
    # Find words that appear in multiple periods
    period_counts = Counter()
    for vocab in all_vocabs:
        for word in vocab:
            period_counts[word] += 1
    
    # Filter by minimum periods
    candidates = [word for word, count in period_counts.items() 
                 if count >= min_periods]
    
    # Filter by minimum frequency in each period
    anchor_words = []
    for word in candidates:
        appears_in_all = True
        for i, freq_dict in enumerate(vocab_freqs):
            if word in all_vocabs[i]:
                freq = freq_dict.get(word, 0)
                if freq < min_freq:
                    appears_in_all = False
                    break
        
        if appears_in_all:
            anchor_words.append(word)
    
    # Sort by total frequency across periods for stability
    anchor_scores = {}
    for word in anchor_words:
        total_freq = sum(freq_dict.get(word, 0) for freq_dict in vocab_freqs)
        anchor_scores[word] = total_freq
    
    anchor_words.sort(key=lambda x: anchor_scores.get(x, 0), reverse=True)
    
    return anchor_words


def extract_anchor_vectors(model: Word2Vec, anchors: List[str]) -> np.ndarray:
    """
    Extract vectors for anchor words from a model.
    
    Args:
        model: Word2Vec model
        anchors: List of anchor word strings
        
    Returns:
        Matrix of anchor word vectors (n_anchors x vector_size)
    """
    vectors = []
    available_anchors = []
    
    for anchor in anchors:
        if anchor in model.wv:
            vectors.append(model.wv[anchor])
            available_anchors.append(anchor)
    
    if not vectors:
        raise ValueError("No anchor words found in model vocabulary")
    
    return np.array(vectors), available_anchors


def procrustes_alignment(source_vectors: np.ndarray, 
                        target_vectors: np.ndarray) -> np.ndarray:
    """
    Compute orthogonal transformation matrix using Procrustes analysis.
    
    Finds orthogonal matrix Q that minimizes ||target - source @ Q||
    
    Args:
        source_vectors: Source embedding vectors (n x d)
        target_vectors: Target embedding vectors (n x d)
        
    Returns:
        Orthogonal transformation matrix (d x d)
    """
    # Center the vectors
    source_mean = source_vectors.mean(axis=0, keepdims=True)
    target_mean = target_vectors.mean(axis=0, keepdims=True)
    
    source_centered = source_vectors - source_mean
    target_centered = target_vectors - target_mean
    
    # Compute optimal orthogonal transformation
    Q, _ = orthogonal_procrustes(source_centered, target_centered)
    
    return Q


def apply_transformation(model: Word2Vec, transformation: np.ndarray) -> Word2Vec:
    """
    Apply orthogonal transformation to all vectors in a model.
    
    Args:
        model: Word2Vec model to transform
        transformation: Orthogonal transformation matrix (d x d)
        
    Returns:
        New model with transformed vectors
    """
    # Create a copy to avoid modifying original
    import copy
    aligned_model = copy.deepcopy(model)
    
    # Transform all vectors
    for word in aligned_model.wv.index_to_key:
        original_vector = aligned_model.wv[word]
        transformed_vector = original_vector @ transformation
        aligned_model.wv[word] = transformed_vector
    
    return aligned_model


def align_embeddings_sequential(models: Dict[str, Word2Vec], 
                               config: Dict) -> Dict[str, Word2Vec]:
    """
    Align embeddings sequentially: each period aligned to the previous one.
    
    P1 serves as reference. P2 is aligned to P1, P3 to P2, P4 to P3, P5 to P4.
    
    Args:
        models: Dictionary mapping period names to Word2Vec models
        config: Configuration dictionary with alignment settings
        
    Returns:
        Dictionary mapping period names to aligned models
    """
    periods = list(models.keys())
    if len(periods) < 2:
        print("Need at least 2 periods for alignment")
        return models
    
    # P1 is the reference, no alignment needed
    aligned_models = {periods[0]: models[periods[0]]}
    
    align_config = config.get('alignment', {})
    min_anchor_freq = align_config.get('min_anchor_freq', 10)
    min_anchor_periods = align_config.get('min_anchor_periods', 3)
    
    print(f"\nAligning embeddings sequentially...")
    print(f"Reference period: {periods[0]} (no alignment needed)")
    
    # Align each subsequent period to the previous one
    for i in range(1, len(periods)):
        target_period = periods[i-1]
        source_period = periods[i]
        
        print(f"\nAligning {source_period} to {target_period}...")
        
        target_model = aligned_models[target_period]
        source_model = models[source_period]
        
        # Find anchor words that exist in both periods
        anchor_words = find_anchor_words(
            [target_model, source_model],
            min_freq=min_anchor_freq,
            min_periods=2
        )
        
        if len(anchor_words) < 10:
            print(f"Warning: Only {len(anchor_words)} anchor words found. Alignment may be unreliable.")
            print(f"Using all available common words...")
            # Fallback: use all common words
            target_vocab = set(target_model.wv.index_to_key)
            source_vocab = set(source_model.wv.index_to_key)
            anchor_words = list(target_vocab & source_vocab)[:1000]
        
        print(f"  Using {len(anchor_words)} anchor words")
        
        # Extract anchor vectors
        try:
            target_vectors, target_anchors = extract_anchor_vectors(target_model, anchor_words)
            source_vectors, source_anchors = extract_anchor_vectors(source_model, anchor_words)
        except ValueError as e:
            print(f"Error extracting anchor vectors: {e}")
            print(f"  Skipping alignment for {source_period}")
            aligned_models[source_period] = source_model
            continue
        
        # Find common anchors
        common_anchors = list(set(target_anchors) & set(source_anchors))
        if len(common_anchors) < 10:
            print(f"Warning: Only {len(common_anchors)} common anchor words. Using all available.")
            common_anchors = list(set(target_anchors) & set(source_anchors))
        
        # Re-extract using only common anchors
        anchor_indices = [anchor_words.index(a) for a in common_anchors if a in anchor_words]
        target_common = target_vectors[[anchor_words.index(a) for a in common_anchors if a in target_anchors]]
        source_common = source_vectors[[anchor_words.index(a) for a in common_anchors if a in source_anchors]]
        
        # Ensure same number of anchors
        min_anchors = min(len(target_common), len(source_common))
        if min_anchors < 10:
            print(f"Warning: Insufficient common anchors ({min_anchors}). Alignment may fail.")
        
        target_common = target_common[:min_anchors]
        source_common = source_common[:min_anchors]
        
        print(f"  Using {len(target_common)} common anchor vectors")
        
        # Compute transformation
        transformation = procrustes_alignment(source_common, target_common)
        
        # Apply transformation to source model
        aligned_source = apply_transformation(source_model, transformation)
        
        aligned_models[source_period] = aligned_source
        
        print(f"  Alignment completed for {source_period}")
    
    return aligned_models


def save_aligned_embeddings(aligned_models: Dict[str, Word2Vec], 
                           output_dir: str) -> None:
    """
    Save aligned embedding models to disk.
    
    Args:
        aligned_models: Dictionary mapping period names to aligned models
        output_dir: Directory to save models
    """
    from pathlib import Path
    
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    for period, model in aligned_models.items():
        model_file = output_path / f"aligned_period_{period.lower()}.model"
        model.save(str(model_file))
        print(f"  Saved aligned model for {period} to {model_file}")


def load_aligned_embeddings(config: Dict) -> Dict[str, Word2Vec]:
    """
    Load aligned embedding models from disk.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        Dictionary mapping period names to loaded aligned models
    """
    from pathlib import Path
    
    models = {}
    aligned_dir = config['paths']['aligned_embeddings_dir']
    periods = list(config['periods'].keys())
    
    for period in periods:
        model_file = Path(aligned_dir) / f"aligned_period_{period.lower()}.model"
        if model_file.exists():
            model = Word2Vec.load(str(model_file))
            models[period] = model
            print(f"Loaded aligned embeddings for {period}")
        else:
            print(f"Warning: Aligned model not found for {period}")
    
    return models

