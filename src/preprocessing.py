"""
Text preprocessing module for semantic evolution analysis.

Handles text cleaning, normalization, tokenization, and domain-specific
standardization for Information Science corpus.
"""

import re
import pandas as pd
from pathlib import Path
from typing import List, Dict, Optional
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from collections import Counter
from itertools import combinations
import math

# Download NLTK data if not already present
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)


class Preprocessor:
    """Handles text preprocessing for Information Science corpus."""
    
    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize preprocessor with configuration.
        
        Args:
            config: Configuration dictionary with preprocessing settings
        """
        self.config = config or {}
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Domain-specific stop words to remove
        self.domain_stop_words = {
            'study', 'studies', 'paper', 'papers', 'article', 'articles',
            'research', 'approach', 'approaches', 'method', 'methods',
            'result', 'results', 'finding', 'findings', 'discuss', 'discussion',
            'conclusion', 'conclusions', 'abstract', 'introduction'
        }
        
        # Acronym mapping for Information Science domain
        self.acronym_map = {
            'ir': 'information_retrieval',
            'is': 'information_system',
            'ict': 'information_communication_technology',
            'ai': 'artificial_intelligence',
            'ml': 'machine_learning',
            'nlp': 'natural_language_processing',
            'dbms': 'database_management_system',
            'er': 'entity_relationship',
            'sql': 'structured_query_language',
            'api': 'application_programming_interface',
            'url': 'uniform_resource_locator',
            'uri': 'uniform_resource_identifier',
            'xml': 'extensible_markup_language',
            'html': 'hypertext_markup_language',
            'http': 'hypertext_transfer_protocol',
            'www': 'world_wide_web',
            'km': 'knowledge_management',
            'mis': 'management_information_system'
        }
        
        # Term normalization for Information Science
        self.term_normalization = {
            'information-retrieval': 'information_retrieval',
            'information retrieval': 'information_retrieval',
            'info retrieval': 'information_retrieval',
            'search-engine': 'search_engine',
            'search engine': 'search_engine',
            'searchengine': 'search_engine',
            'relevance': 'relevance',
            'information-system': 'information_system',
            'information system': 'information_system',
            'info system': 'information_system',
            'knowledge-management': 'knowledge_management',
            'knowledge management': 'knowledge_management',
            'digital-library': 'digital_library',
            'digital library': 'digital_library',
            'data-mining': 'data_mining',
            'data mining': 'data_mining',
            'data-base': 'database',
            'data base': 'database',
            'data-base': 'database',
            'web-service': 'web_service',
            'web service': 'web_service',
            'search-engine': 'search_engine',
            'search engine': 'search_engine'
        }
    
    def load_corpus(self, period: str, data_dir: str = "data") -> pd.DataFrame:
        """
        Load CSV file for a specific period.
        
        Args:
            period: Period identifier (e.g., 'p1', 'p2')
            data_dir: Directory containing CSV files
            
        Returns:
            DataFrame with corpus data
        """
        data_path = Path(data_dir)
        csv_file = data_path / f"openalex_period_{period}.csv"
        
        if not csv_file.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_file}")
        
        df = pd.read_csv(csv_file, encoding='utf-8')
        
        # Basic validation
        required_columns = ['title', 'abstract', 'period']
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        
        return df
    
    def combine_text_fields(self, df: pd.DataFrame, text_fields: List[str] = None) -> List[str]:
        """
        Combine specified text fields from dataframe.
        
        Args:
            df: DataFrame with text columns
            text_fields: List of column names to combine (default: ['title', 'abstract'])
            
        Returns:
            List of combined text strings
        """
        if text_fields is None:
            text_fields = self.config.get('text_fields', ['title', 'abstract'])
        
        combined_texts = []
        for _, row in df.iterrows():
            parts = []
            for field in text_fields:
                if field in row and pd.notna(row[field]):
                    parts.append(str(row[field]))
            combined_texts.append(' '.join(parts))
        
        return combined_texts
    
    def clean_text(self, text: str) -> str:
        """
        Basic text cleaning: lowercase, remove extra whitespace.
        
        Args:
            text: Input text string
            
        Returns:
            Cleaned text string
        """
        text = text.lower()
        text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
        text = text.strip()
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into words.
        
        Args:
            text: Input text string
            
        Returns:
            List of tokens
        """
        try:
            tokens = word_tokenize(text)
        except Exception:
            # Fallback to simple split if tokenization fails
            tokens = text.split()
        return tokens
    
    def remove_punctuation_and_digits(self, tokens: List[str]) -> List[str]:
        """
        Remove punctuation and standalone digits.
        
        Args:
            tokens: List of token strings
            
        Returns:
            Filtered list of tokens
        """
        filtered = []
        for token in tokens:
            # Keep tokens that are alphabetic or contain both letters and numbers
            if re.match(r'^[a-z]+$|^[a-z]+[0-9]+$|^[0-9]+[a-z]+$', token):
                filtered.append(token)
        return filtered
    
    def remove_stop_words(self, tokens: List[str]) -> List[str]:
        """
        Remove stop words (general + domain-specific).
        
        Args:
            tokens: List of token strings
            
        Returns:
            Filtered list of tokens
        """
        all_stop_words = self.stop_words | self.domain_stop_words
        return [token for token in tokens if token not in all_stop_words]
    
    def normalize_acronyms(self, tokens: List[str]) -> List[str]:
        """
        Replace acronyms with full terms using mapping.
        
        Args:
            tokens: List of token strings
            
        Returns:
            List with acronyms replaced
        """
        normalized = []
        for token in tokens:
            if token in self.acronym_map:
                # Split multi-word replacements and add all parts
                normalized.extend(self.acronym_map[token].split('_'))
            else:
                normalized.append(token)
        return normalized
    
    def normalize_domain_terms(self, tokens: List[str]) -> List[str]:
        """
        Normalize Information Science domain terms.
        
        Args:
            tokens: List of token strings
            
        Returns:
            List with normalized terms
        """
        # Convert list to string for pattern matching, then back to list
        text = ' '.join(tokens)
        
        # Apply term normalization
        for old_term, new_term in self.term_normalization.items():
            # Use word boundaries to match whole words/phrases
            pattern = r'\b' + re.escape(old_term) + r'\b'
            text = re.sub(pattern, new_term, text, flags=re.IGNORECASE)
        
        # Convert back to token list
        normalized_tokens = text.split()
        return normalized_tokens
    
    def lemmatize(self, tokens: List[str]) -> List[str]:
        """
        Lemmatize tokens using WordNet lemmatizer.
        
        Args:
            tokens: List of token strings
            
        Returns:
            List of lemmatized tokens
        """
        lemmatized = []
        for token in tokens:
            # Lemmatize as noun first (most common in academic text)
            lemma = self.lemmatizer.lemmatize(token, pos='n')
            # Try verb if different from original
            lemma_verb = self.lemmatizer.lemmatize(lemma, pos='v')
            if lemma_verb != lemma:
                lemma = lemma_verb
            lemmatized.append(lemma)
        return lemmatized
    
    def filter_by_length(self, tokens: List[str], min_length: int = 2) -> List[str]:
        """
        Filter tokens by minimum length.
        
        Args:
            tokens: List of token strings
            min_length: Minimum token length
            
        Returns:
            Filtered list of tokens
        """
        min_len = self.config.get('preprocessing', {}).get('min_word_length', min_length)
        return [token for token in tokens if len(token) >= min_len]
    
    def calculate_pmi(self, word1: str, word2: str, word_freq: Counter, 
                     bigram_freq: Counter, total_words: int) -> float:
        """
        Calculate Pointwise Mutual Information for a word pair.
        
        Args:
            word1: First word
            word2: Second word
            word_freq: Counter of word frequencies
            bigram_freq: Counter of bigram frequencies
            total_words: Total number of words in corpus
            
        Returns:
            PMI value
        """
        bigram = (word1, word2)
        if bigram not in bigram_freq or word_freq[word1] == 0 or word_freq[word2] == 0:
            return float('-inf')
        
        p_xy = bigram_freq[bigram] / total_words
        p_x = word_freq[word1] / total_words
        p_y = word_freq[word2] / total_words
        
        if p_x == 0 or p_y == 0:
            return float('-inf')
        
        pmi = math.log2(p_xy / (p_x * p_y))
        return pmi
    
    def detect_phrases(self, corpus: List[List[str]]) -> 'gensim.models.phrases.Phrases':
        """
        Detect common phrases using Gensim's Phrases model.
        
        Args:
            corpus: List of tokenized documents
            
        Returns:
            Gensim Phrases model
        """
        from gensim.models.phrases import Phrases, Phraser
        
        # Configure phrase detection
        min_count = self.config.get('preprocessing', {}).get('min_phrase_count', 5)
        threshold = self.config.get('preprocessing', {}).get('phrase_threshold', 10.0)
        
        phrases = Phrases(corpus, min_count=min_count, threshold=threshold)
        return Phraser(phrases)
    
    def merge_phrases(self, tokens: List[str], phrase_model) -> List[str]:
        """
        Merge detected phrases using a trained Gensim phrase model.
        
        Args:
            tokens: List of tokens
            phrase_model: Trained Gensim Phraser model
            
        Returns:
            List of tokens with phrases merged
        """
        if phrase_model is None:
            return tokens
        
        return phrase_model[tokens]
    
    def preprocess_text(self, text: str, phrase_model = None) -> List[str]:
        """
        Complete preprocessing pipeline for a single text.
        
        Args:
            text: Input text string
            phrase_model: Optional Gensim phrase model
            
        Returns:
            List of preprocessed tokens
        """
        # Basic cleaning
        text = self.clean_text(text)
        
        # Tokenization
        tokens = self.tokenize(text)
        
        # Remove punctuation and digits
        tokens = self.remove_punctuation_and_digits(tokens)
        
        # Remove stop words
        tokens = self.remove_stop_words(tokens)
        
        # Normalize acronyms
        tokens = self.normalize_acronyms(tokens)
        
        # Normalize domain terms
        tokens = self.normalize_domain_terms(tokens)
        
        # Merge phrases if provided
        if phrase_model:
            tokens = self.merge_phrases(tokens, phrase_model)
        
        # Lemmatization
        tokens = self.lemmatize(tokens)
        
        # Filter by length
        tokens = self.filter_by_length(tokens)
        
        return tokens
    
    def preprocess_corpus(self, texts: List[str], detect_phrases_flag: bool = True) -> List[List[str]]:
        """
        Preprocess entire corpus with optional phrase detection.
        
        Args:
            texts: List of text strings
            detect_phrases_flag: Whether to detect and merge phrases
            
        Returns:
            List of tokenized documents
        """
        print(f"Preprocessing {len(texts)} documents...")
        
        # First pass: basic preprocessing without phrase merging
        tokenized_docs = []
        for i, text in enumerate(texts):
            if i % 100 == 0:
                print(f"  Processed {i}/{len(texts)} documents", end='\r')
            tokens = self.preprocess_text(text, phrase_model=None)
            tokenized_docs.append(tokens)
        
        print(f"  Processed {len(texts)}/{len(texts)} documents")
        
        # Detect phrases if requested
        phrase_model = None
        if detect_phrases_flag:
            print("Detecting common phrases using Gensim...")
            phrase_model = self.detect_phrases(tokenized_docs)
            print(f"  Phrase detection model trained.")
        
        # Second pass: merge phrases if detected
        if phrase_model:
            print("Merging detected phrases...")
            final_docs = []
            for i, doc in enumerate(tokenized_docs):
                if i % 100 == 0:
                    print(f"  Processed {i}/{len(tokenized_docs)} documents", end='\r')
                merged_doc = self.merge_phrases(doc, phrase_model)
                final_docs.append(merged_doc)
            print(f"  Processed {len(tokenized_docs)}/{len(tokenized_docs)} documents")
            tokenized_docs = final_docs
        
        return tokenized_docs


def load_corpus(period: str, data_dir: str = "data") -> pd.DataFrame:
    """
    Convenience function to load corpus for a period.
    
    Args:
        period: Period identifier (e.g., 'p1')
        data_dir: Directory containing CSV files
        
    Returns:
        DataFrame with corpus data
    """
    preprocessor = Preprocessor()
    return preprocessor.load_corpus(period, data_dir)


def preprocess_all_periods(config: Dict) -> Dict[str, List[List[str]]]:
    """
    Preprocess all periods specified in config.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        Dictionary mapping period names to tokenized documents
    """
    preprocessor = Preprocessor(config)
    periods = list(config['periods'].keys())
    data_dir = config['paths']['data_dir']
    
    all_tokenized = {}
    
    for period in periods:
        period_key = period.lower()
        print(f"\nProcessing period {period}...")
        
        # Load corpus
        df = preprocessor.load_corpus(period_key, data_dir)
        
        # Combine text fields
        texts = preprocessor.combine_text_fields(df, config.get('text_fields'))
        
        # Preprocess
        tokenized = preprocessor.preprocess_corpus(texts, detect_phrases_flag=True)
        all_tokenized[period] = tokenized
    
    return all_tokenized

