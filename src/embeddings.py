"""
Word2Vec embedding training module.

Trains separate embedding models for each time period with consistent
hyperparameters to enable semantic evolution analysis.
"""

from pathlib import Path
from typing import List, Dict, Optional
from gensim.models import Word2Vec
from gensim.models.callbacks import CallbackAny2Vec
import pickle
import json


class EpochLogger(CallbackAny2Vec):
    """Callback to log training progress."""
    
    def __init__(self):
        self.epoch = 0
    
    def on_epoch_end(self, model):
        self.epoch += 1
        if self.epoch % 2 == 0:
            print(f"  Epoch {self.epoch} completed")


def train_embeddings(period: str, tokenized_corpus: List[List[str]], 
                    config: Dict) -> Word2Vec:
    """
    Train Word2Vec model for a specific period.
    
    Args:
        period: Period identifier (e.g., 'P1')
        tokenized_corpus: List of tokenized documents
        config: Configuration dictionary with embedding hyperparameters
        
    Returns:
        Trained Word2Vec model
    """
    emb_config = config['embeddings']
    
    print(f"Training embeddings for {period}...")
    print(f"  Corpus size: {len(tokenized_corpus)} documents")
    print(f"  Total tokens: {sum(len(doc) for doc in tokenized_corpus)}")
    
    # Setup callback for progress logging
    epoch_logger = EpochLogger()
    
    # Train model with specified hyperparameters
    model = Word2Vec(
        sentences=tokenized_corpus,
        vector_size=emb_config['vector_size'],
        window=emb_config['window'],
        min_count=emb_config['min_count'],
        epochs=emb_config['epochs'],
        sg=emb_config.get('sg', 0),  # 0 for CBOW, 1 for skip-gram
        workers=4,  # Use multiple threads for faster training
        callbacks=[epoch_logger]
    )
    
    print(f"  Training completed")
    print(f"  Vocabulary size: {len(model.wv.index_to_key)}")
    
    return model


def validate_concepts(model: Word2Vec, concepts: List[str]) -> Dict:
    """
    Validate that target concepts exist in model vocabulary.
    
    Args:
        model: Trained Word2Vec model
        concepts: List of concept strings to check
        
    Returns:
        Dictionary with validation results
    """
    results = {
        'concepts_checked': concepts,
        'found': [],
        'missing': [],
        'variants_found': {}
    }
    
    vocab_set = set(model.wv.index_to_key)
    
    for concept in concepts:
        # Check exact match
        if concept in vocab_set:
            results['found'].append(concept)
        else:
            results['missing'].append(concept)
            
            # Check for variants (with underscores, etc.)
            variants = []
            if concept.replace('_', ' ') in vocab_set:
                variants.append(concept.replace('_', ' '))
            if concept.replace(' ', '_') in vocab_set:
                variants.append(concept.replace(' ', '_'))
            if concept.replace('-', '_') in vocab_set:
                variants.append(concept.replace('-', '_'))
            
            if variants:
                results['variants_found'][concept] = variants
    
    return results


def save_embeddings(model: Word2Vec, period: str, output_dir: str) -> Path:
    """
    Save trained embedding model to disk.
    
    Args:
        model: Trained Word2Vec model
        period: Period identifier
        output_dir: Directory to save model
        
    Returns:
        Path to saved model file
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    model_file = output_path / f"period_{period.lower()}.model"
    
    # Save model
    model.save(str(model_file))
    
    print(f"  Model saved to {model_file}")
    
    return model_file


def load_embeddings(period: str, embeddings_dir: str) -> Word2Vec:
    """
    Load trained embedding model from disk.
    
    Args:
        period: Period identifier
        embeddings_dir: Directory containing saved models
        
    Returns:
        Loaded Word2Vec model
    """
    model_file = Path(embeddings_dir) / f"period_{period.lower()}.model"
    
    if not model_file.exists():
        raise FileNotFoundError(f"Model file not found: {model_file}")
    
    model = Word2Vec.load(str(model_file))
    
    return model


def train_all_embeddings(tokenized_periods: Dict[str, List[List[str]]], 
                        config: Dict) -> Dict[str, Word2Vec]:
    """
    Train embeddings for all periods.
    
    Args:
        tokenized_periods: Dictionary mapping period names to tokenized documents
        config: Configuration dictionary
        
    Returns:
        Dictionary mapping period names to trained models
    """
    models = {}
    embeddings_dir = config['paths']['embeddings_dir']
    
    for period, corpus in tokenized_periods.items():
        print(f"\n{'='*60}")
        print(f"Period: {period}")
        print(f"{'='*60}")
        
        # Train model
        model = train_embeddings(period, corpus, config)
        
        # Validate target concepts
        concepts = config['concepts']
        validation = validate_concepts(model, concepts)
        
        print(f"\nConcept validation for {period}:")
        print(f"  Found: {validation['found']}")
        if validation['missing']:
            print(f"  Missing: {validation['missing']}")
        if validation['variants_found']:
            print(f"  Variants found: {validation['variants_found']}")
        
        # Save model
        save_embeddings(model, period, embeddings_dir)
        
        models[period] = model
    
    return models


def load_all_embeddings(config: Dict) -> Dict[str, Word2Vec]:
    """
    Load all trained embedding models.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        Dictionary mapping period names to loaded models
    """
    models = {}
    embeddings_dir = config['paths']['embeddings_dir']
    periods = list(config['periods'].keys())
    
    for period in periods:
        try:
            model = load_embeddings(period, embeddings_dir)
            models[period] = model
            print(f"Loaded embeddings for {period}")
        except FileNotFoundError as e:
            print(f"Warning: {e}")
    
    return models

