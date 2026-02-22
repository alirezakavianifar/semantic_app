# Semantic Evolution Analysis

A complete pipeline for analyzing semantic evolution of Information Science concepts across time periods using word embeddings. This project includes data download, preprocessing, embedding training, alignment, and quantitative semantic change analysis.

## Features

- Download works filtered by concept (e.g., "Information Science")
- Filter by publication year range
- Pagination support for large datasets
- Saves data in JSON Lines format (`.jsonl`)
- Configurable rate limiting to be respectful to the API
- Command-line interface with flexible options

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Download Information Science works:
```bash
python download_openalex.py
```

### Advanced Examples

Download Information Science works from 2020-2024:
```bash
python download_openalex.py --concept "Information Science" --start-year 2020 --end-year 2024
```

Download first 1000 works (for testing):
```bash
python download_openalex.py --concept "Information Science" --max-results 1000
```

Download all works without concept filter (just year range):
```bash
python download_openalex.py --start-year 2020 --end-year 2024
```

Custom output directory and filename:
```bash
python download_openalex.py --concept "Information Science" --output-dir "my_data" --output-file "is_works.jsonl"
```

### Command-Line Options

- `--concept`: Concept name to filter by (default: "Information Science")
- `--start-year`: Start year for publication date filter
- `--end-year`: End year for publication date filter
- `--max-results`: Maximum number of works to download (default: unlimited)
- `--output-dir`: Output directory (default: "data")
- `--output-file`: Output filename (default: auto-generated)
- `--delay`: Delay between API requests in seconds (default: 0.1)

### Programmatic Usage

You can also use the downloader as a Python module:

```python
from download_openalex import OpenAlexDownloader

downloader = OpenAlexDownloader(output_dir="data")
downloader.download_works(
    concept="Information Science",
    start_year=2020,
    end_year=2024,
    max_results=1000
)
```

## Output Format

The script saves data in JSON Lines format (`.jsonl`), where each line is a JSON object representing a work. This format:
- Is easy to process line-by-line
- Matches the OpenAlex snapshot format
- Can be efficiently streamed for large datasets

## Data Structure

Each work object includes:
- `id`: OpenAlex work ID
- `title`: Work title
- `abstract`: Abstract (if available)
- `publication_date`: Publication date
- `publication_year`: Publication year
- `authorships`: Author information
- `concepts`: Associated concepts
- `cited_by_count`: Citation count
- And many more fields (see [OpenAlex API documentation](https://docs.openalex.org/api-entities/works))

## Notes

- The OpenAlex API is free and doesn't require authentication
- The script includes a small delay between requests (0.1s by default) to be respectful
- For very large downloads, consider using the full snapshot download method
- The API has a rate limit, but it's quite generous for normal use

## Alternative: Full Snapshot Download

If you need the entire OpenAlex dataset (100-300 GB), you can download the full snapshot:

```bash
aws s3 sync "s3://openalex" "openalex-snapshot" --no-sign-request
```

See the [OpenAlex documentation](https://docs.openalex.org/download-all-data/openalex-snapshot) for more details.

---

## Semantic Evolution Analysis Pipeline

### Overview

This project analyzes semantic evolution of key Information Science concepts (information, knowledge, information_retrieval) across four time periods (1995-2014) using Word2Vec embeddings and orthogonal Procrustes alignment.

### Quick Start

1. **Setup virtual environment and install dependencies**:
```bash
uv venv
.venv\Scripts\Activate.ps1  # Windows PowerShell
# or: source .venv/bin/activate  # Linux/Mac
uv pip install -r requirements.txt
```

2. **Run the complete pipeline**:
```bash
python main.py
```

3. **Or use the Jupyter notebook**:
```bash
jupyter notebook semantic_evolution_analysis.ipynb
```

### Project Structure

```
semanticApp/
├── data/                          # Input CSV files (1,940 articles)
├── src/                           # Source code modules
│   ├── preprocessing.py          # Text cleaning and normalization
│   ├── embeddings.py             # Word2Vec training
│   ├── alignment.py              # Procrustes alignment
│   ├── semantic_change.py        # Metrics calculation
│   ├── visualization.py          # Plotting functions
│   └── validation.py             # Robustness checks
├── outputs/                       # Generated outputs
│   ├── embeddings/               # Trained models
│   ├── aligned_embeddings/       # Aligned models
│   ├── metrics/                  # Semantic change metrics
│   └── figures/                  # Visualization plots
├── config.yaml                   # Configuration file
├── main.py                       # Main execution script
└── semantic_evolution_analysis.ipynb  # Complete notebook
```

### Usage

#### Command Line

Run the full pipeline:
```bash
python main.py
```

With options:
```bash
python main.py --skip-preprocessing  # Use existing tokenized data
python main.py --skip-training       # Use existing embeddings
python main.py --skip-alignment      # Use existing aligned embeddings
```

#### Jupyter Notebook

Open and run the notebook for an interactive walkthrough:
```bash
jupyter notebook semantic_evolution_analysis.ipynb
```

The notebook includes:
- Data exploration
- Preprocessing walkthrough
- Embedding training demonstration
- Alignment explanation
- Semantic change analysis
- Visualization generation
- Results interpretation

### Configuration

Edit `config.yaml` to customize:
- Target concepts
- Time periods
- Embedding hyperparameters
- Visualization settings

### Outputs

After running the pipeline, you'll find:

- **Embeddings**: Trained Word2Vec models for each period (`outputs/embeddings/`)
- **Aligned Embeddings**: Aligned models in same vector space (`outputs/aligned_embeddings/`)
- **Metrics**: Semantic change metrics CSV/JSON (`outputs/metrics/`)
- **Figures**: Publication-ready visualizations (`outputs/figures/`)
  - Similarity over time plots
  - Neighborhood evolution heatmaps
  - t-SNE projections
  - Displacement plots

### Methodology

See [METHODOLOGY.md](METHODOLOGY.md) for detailed methodology documentation including:
- Corpus construction details
- Preprocessing rationale
- Embedding training approach
- Alignment method explanation
- Metric interpretations
- Validation procedures

### Requirements

All dependencies are listed in `requirements.txt`. Key packages:
- gensim (Word2Vec)
- nltk (text preprocessing)
- scikit-learn (metrics, alignment)
- scipy (Procrustes analysis)
- matplotlib, seaborn (visualization)
- pandas, numpy (data processing)
- jupyter (notebooks)

### Data

The project uses 1,940 journal articles from OpenAlex:
- P1 (1995-1999): 440 articles
- P2 (2000-2004): 500 articles
- P3 (2005-2009): 500 articles
- P4 (2010-2014): 500 articles

Data files are in CSV format in the `data/` directory.

### Citation

If you use this code for research, please cite appropriately and refer to the methodology document for full methodological details.

