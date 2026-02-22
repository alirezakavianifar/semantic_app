# Methodology: Semantic Evolution Analysis

## Overview

This document describes the methodology for analyzing semantic evolution of Information Science concepts across four time periods (1995-2014) using word embeddings.

## Corpus Construction

### Data Source
- **Database**: OpenAlex
- **Field**: Information Science (Concept ID: C95831776)
- **Document Type**: Journal articles only
- **Language**: English
- **Abstracts**: Required (all articles include abstracts)

### Time Periods
- **P1**: 1995-1999 (440 articles)
- **P2**: 2000-2004 (500 articles)
- **P3**: 2005-2009 (500 articles)
- **P4**: 2010-2014 (500 articles)

**Total Corpus Size**: 1,940 articles

### Text Fields Used
Combined title and abstract for each article to provide richer context for embedding training.

## Preprocessing

### Standard NLP Pipeline
1. **Lowercasing**: All text converted to lowercase
2. **Tokenization**: Word-level tokenization using NLTK
3. **Punctuation/Digit Removal**: Removed standalone punctuation and digits
4. **Stop Word Removal**: Removed standard English stop words plus domain-specific generic words (study, paper, approach, etc.)
5. **Lemmatization**: WordNet lemmatization (preferred over stemming for semantic analysis)

### Domain-Specific Normalization
1. **Acronym Expansion**: Common Information Science acronyms expanded to full terms
   - IR → information_retrieval
   - IS → information_system
   - AI → artificial_intelligence
   - etc.

2. **Term Normalization**: Variant spellings and formats unified
   - "information-retrieval", "information retrieval" → information_retrieval
   - "knowledge-management" → knowledge_management

3. **Multi-Word Expression Detection**: PMI-based bigram detection to identify common phrases

### Preprocessing Rationale
- Consistent preprocessing across all periods ensures fair comparison
- Domain-specific normalization improves semantic coherence
- Phrase detection captures domain-specific multi-word concepts

## Embedding Training

### Model Choice
- **Algorithm**: Word2Vec Continuous Bag of Words (CBOW)
- **Justification**: 
  - Standard in semantic change studies
  - Interpretable results
  - Efficient training on corpus size
  - Good performance for semantic analysis

### Hyperparameters
All hyperparameters kept **identical** across periods (methodologically critical):

- **Vector Size**: 200 dimensions
- **Window Size**: 5 (context window of 5 words on each side)
- **Minimum Count**: 5 (words appearing fewer than 5 times excluded)
- **Training Epochs**: 10
- **Algorithm**: CBOW (sg=0)

### Training Process
- Separate model trained for each time period
- Models trained independently to capture period-specific semantic spaces
- Vocabulary sizes vary by period based on corpus characteristics

## Embedding Alignment

### Why Alignment is Necessary
Embeddings trained separately exist in different vector spaces. Without alignment:
- Cosine similarity across periods is meaningless
- Vector comparisons are arbitrary
- Semantic change cannot be measured

### Alignment Method
**Orthogonal Procrustes Analysis**:
- Finds orthogonal transformation matrix that minimizes distance between anchor words
- Preserves vector space geometry (distances and angles)
- Sequential alignment: each period aligned to previous one (P2→P1, P3→P2, P4→P3)
- P1 serves as reference (no transformation)

### Anchor Word Selection
Anchor words are high-frequency common terms that:
- Appear in multiple periods (minimum 3 periods)
- Have minimum frequency threshold (default: 10 occurrences per period)
- Likely maintain stable meaning across time
- Provide stable reference points for alignment

### Alignment Validation
- Alignment quality validated by checking anchor word similarity after transformation
- Average cosine similarity of anchor words should be high (>0.7) after alignment

## Semantic Change Metrics

### Cosine Similarity
- Measures angle between concept vectors across periods
- Range: -1 to 1 (higher = more similar)
- Interpretation:
  - 1.0 = identical meaning
  - >0.8 = stable meaning
  - 0.7-0.8 = moderate drift
  - <0.7 = significant semantic change

### Neighborhood Overlap (Jaccard Similarity)
- Compares top-N nearest neighbors across periods
- Jaccard = intersection / union of neighbor sets
- Range: 0 to 1 (higher = more overlap)
- Captures changes in semantic associations

### Vector Displacement (L2 Norm)
- Euclidean distance between concept vectors
- Measures magnitude of semantic movement
- Range: 0 to infinity (higher = greater change)
- Provides complementary information to cosine similarity

### Neighbor Evolution Analysis
- Track which words appear/disappear from concept neighborhoods
- Identify new associations and lost connections
- Qualitative interpretation of quantitative metrics

## Visualization

### Figures Generated
1. **Similarity Over Time**: Line plots showing cosine similarity trajectories
2. **Neighborhood Evolution**: Heatmaps showing neighbor presence/absence across periods
3. **t-SNE Projections**: 2D visualizations of concept and neighbor positions
4. **Displacement Over Time**: Magnitude of semantic movement

## Validation and Robustness

### Sensitivity Analysis
Test robustness to hyperparameter variations:
- Different window sizes (3, 5, 7)
- Different vector dimensions (100, 200, 300)
- Different time slicing

### Baseline Comparison
- Static embeddings (all periods combined) for comparison
- Randomized controls where appropriate

### Statistical Testing
- Descriptive statistics for all metrics
- Period-to-period comparisons
- Concept-level analysis

## Limitations

1. **Corpus Size**: Smaller corpus for P1 (440 vs 500 articles) may affect representativeness
2. **Concept Selection**: Results specific to selected concepts (information, knowledge, information_retrieval)
3. **Temporal Resolution**: Five-year periods may miss finer-grained changes
4. **Alignment Assumptions**: Assumes anchor words maintain stable meaning (may not always hold)
5. **Embedding Limitations**: Word2Vec captures distributional semantics but may miss some nuanced meanings

## Reproducibility

All code, data, and configuration files are available for full reproducibility:
- Configuration: `config.yaml`
- Source code: `src/` directory
- Main execution: `main.py` or `semantic_evolution_analysis.ipynb`
- Outputs saved with timestamps

## References

- Mikolov, T., et al. (2013). Efficient estimation of word representations in vector space.
- Hamilton, W. L., et al. (2016). Diachronic word embeddings reveal statistical laws of semantic change.
- Kutuzov, A., et al. (2018). Diachronic word embeddings and semantic shifts: a survey.

