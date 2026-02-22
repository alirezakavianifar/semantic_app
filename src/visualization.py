"""
Visualization module for semantic evolution analysis.

Creates publication-ready plots and figures for analyzing semantic change.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Optional
from gensim.models import Word2Vec
from sklearn.manifold import TSNE
import warnings
warnings.filterwarnings('ignore')


# Set style for publication-ready figures
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except OSError:
    try:
        plt.style.use('seaborn-darkgrid')
    except OSError:
        plt.style.use('default')
sns.set_palette("husl")


def plot_similarity_over_time(metrics: pd.DataFrame, output_path: str,
                              figsize: tuple = (10, 6), dpi: int = 300) -> None:
    """
    Plot cosine similarity over time for each concept.
    
    Args:
        metrics: DataFrame with columns: concept, period, similarity_to_base
        output_path: Path to save figure
        figsize: Figure size (width, height)
        dpi: Resolution for saved figure
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Get unique concepts
    concepts = metrics['concept'].unique()
    
    # Order periods
    period_order = sorted(metrics['period'].unique())
    
    # Plot each concept
    for concept in concepts:
        concept_data = metrics[metrics['concept'] == concept]
        concept_data = concept_data.sort_values('period')
        
        # Map periods to numeric values for x-axis
        period_numeric = [period_order.index(p) for p in concept_data['period']]
        
        ax.plot(period_numeric, concept_data['similarity_to_base'], 
               marker='o', linewidth=2, markersize=8, label=concept.replace('_', ' ').title())
    
    # Set x-axis labels
    ax.set_xticks(range(len(period_order)))
    ax.set_xticklabels(period_order)
    
    ax.set_xlabel('Period', fontsize=12, fontweight='bold')
    ax.set_ylabel('Cosine Similarity to Base Period', fontsize=12, fontweight='bold')
    ax.set_title('Semantic Drift Over Time', fontsize=14, fontweight='bold')
    ax.legend(loc='best', frameon=True, shadow=True)
    ax.grid(True, alpha=0.3)
    ax.set_ylim([0, 1.1])
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight')
    plt.close()
    
    print(f"Saved similarity plot to {output_path}")


def create_neighborhood_table(concept: str, models: Dict[str, Word2Vec], 
                             k: int = 20) -> pd.DataFrame:
    """
    Create a table showing top neighbors for each period.
    
    Args:
        concept: Concept string
        models: Dictionary mapping period names to models
        k: Number of neighbors to show
        
    Returns:
        DataFrame with neighbors per period
    """
    from src.semantic_change import nearest_neighbors
    
    periods = sorted(models.keys())
    
    # Get neighbors for each period
    neighbors_data = {}
    for period in periods:
        neighbors = nearest_neighbors(models[period], concept, k=k)
        neighbors_data[period] = [word for word, _ in neighbors]
    
    # Create DataFrame with neighbors as columns
    max_neighbors = max(len(neighbors) for neighbors in neighbors_data.values())
    
    table_data = {}
    for period in periods:
        neighbors = neighbors_data[period]
        # Pad with empty strings if needed
        neighbors += [''] * (max_neighbors - len(neighbors))
        table_data[period] = neighbors
    
    df = pd.DataFrame(table_data)
    df.index = [f"Rank {i+1}" for i in range(max_neighbors)]
    
    return df


def plot_neighborhood_evolution(concept: str, models: Dict[str, Word2Vec],
                               output_path: str, k: int = 15,
                               figsize: tuple = (14, 8), dpi: int = 300) -> None:
    """
    Create a visualization showing how concept neighbors change over time.
    
    Args:
        concept: Concept string
        models: Dictionary mapping period names to models
        output_path: Path to save figure
        k: Number of neighbors to show
        figsize: Figure size
        dpi: Resolution
    """
    from src.semantic_change import nearest_neighbors, get_concept_vector
    
    periods = sorted(models.keys())
    
    # Get all unique neighbors across all periods
    all_neighbors = set()
    period_neighbors = {}
    
    for period in periods:
        neighbors = nearest_neighbors(models[period], concept, k=k)
        neighbor_words = [word for word, _ in neighbors]
        period_neighbors[period] = neighbor_words
        all_neighbors.update(neighbor_words)
    
    # Create matrix: neighbors x periods
    neighbor_list = sorted(list(all_neighbors))
    
    presence_matrix = np.zeros((len(neighbor_list), len(periods)))
    
    for i, neighbor in enumerate(neighbor_list):
        for j, period in enumerate(periods):
            if neighbor in period_neighbors[period]:
                # Get rank (inverse for visualization)
                rank = period_neighbors[period].index(neighbor)
                presence_matrix[i, j] = k - rank  # Higher value for higher rank
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=figsize)
    
    # Limit to top 50 neighbors for readability
    max_neighbors = min(50, len(neighbor_list))
    
    # Convert to DataFrame for easier plotting
    heatmap_df = pd.DataFrame(
        presence_matrix[:max_neighbors],
        index=neighbor_list[:max_neighbors],
        columns=periods
    )
    
    sns.heatmap(heatmap_df, annot=False, cmap='YlOrRd', 
               cbar_kws={'label': 'Neighbor Rank (higher = more similar)'},
               ax=ax, linewidths=0.5)
    
    ax.set_xlabel('Period', fontsize=12, fontweight='bold')
    ax.set_ylabel('Neighbor Words', fontsize=12, fontweight='bold')
    ax.set_title(f'Neighborhood Evolution: {concept.replace("_", " ").title()}', 
                fontsize=14, fontweight='bold')
    
    plt.xticks(rotation=0)
    plt.yticks(rotation=0, fontsize=8)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight')
    plt.close()
    
    print(f"Saved neighborhood evolution plot to {output_path}")


def plot_tsne_projection(concept: str, models: Dict[str, Word2Vec],
                        output_path: str, k: int = 30,
                        figsize: tuple = (12, 8), dpi: int = 300) -> None:
    """
    Create t-SNE projection showing concept and its neighbors across periods.
    
    Args:
        concept: Concept string
        models: Dictionary mapping period names to models
        output_path: Path to save figure
        k: Number of neighbors to include
        figsize: Figure size
        dpi: Resolution
    """
    from src.semantic_change import nearest_neighbors, get_concept_vector
    
    periods = sorted(models.keys())
    
    # Collect all vectors to project
    vectors = []
    labels = []
    colors = []
    
    color_map = {period: i for i, period in enumerate(periods)}
    
    for period in periods:
        model = models[period]
        
        # Get concept vector
        concept_vec = get_concept_vector(model, concept)
        if concept_vec is not None:
            vectors.append(concept_vec)
            labels.append(f"{concept} ({period})")
            colors.append(color_map[period])
        
        # Get neighbor vectors
        neighbors = nearest_neighbors(model, concept, k=k)
        for word, _ in neighbors[:k]:
            if word in model.wv:
                vectors.append(model.wv[word])
                labels.append(f"{word} ({period})")
                colors.append(color_map[period])
    
    if len(vectors) < 4:
        print(f"Warning: Insufficient vectors for t-SNE projection")
        return
    
    vectors_array = np.array(vectors)
    
    # Apply t-SNE
    print(f"Computing t-SNE projection for {len(vectors)} vectors...")
    tsne = TSNE(n_components=2, random_state=42, perplexity=min(30, len(vectors)-1))
    projections = tsne.fit_transform(vectors_array)
    
    # Plot
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot by period
    for period in periods:
        period_idx = [i for i, label in enumerate(labels) if period in label]
        if not period_idx:
            continue
        
        period_proj = projections[period_idx]
        period_colors = [colors[i] for i in period_idx]
        
        # Concept points (larger)
        concept_idx = [i for i in period_idx if concept in labels[i] and '(' in labels[i]]
        if concept_idx:
            concept_proj = projections[concept_idx]
            ax.scatter(concept_proj[:, 0], concept_proj[:, 1], 
                      s=200, marker='*', label=f'{concept} ({period})',
                      edgecolors='black', linewidths=1.5, alpha=0.8)
        
        # Neighbor points (smaller)
        neighbor_idx = [i for i in period_idx if concept not in labels[i] or '(' not in labels[i]]
        if neighbor_idx:
            neighbor_proj = projections[neighbor_idx]
            ax.scatter(neighbor_proj[:, 0], neighbor_proj[:, 1], 
                      s=30, alpha=0.5, label=f'Neighbors ({period})')
    
    ax.set_xlabel('t-SNE Dimension 1', fontsize=12, fontweight='bold')
    ax.set_ylabel('t-SNE Dimension 2', fontsize=12, fontweight='bold')
    ax.set_title(f't-SNE Projection: {concept.replace("_", " ").title()} and Neighbors', 
                fontsize=14, fontweight='bold')
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight')
    plt.close()
    
    print(f"Saved t-SNE projection to {output_path}")


def plot_displacement_over_time(metrics: pd.DataFrame, output_path: str,
                               figsize: tuple = (10, 6), dpi: int = 300) -> None:
    """
    Plot vector displacement magnitude over time for each concept.
    
    Args:
        metrics: DataFrame with columns: concept, period, displacement
        output_path: Path to save figure
        figsize: Figure size
        dpi: Resolution
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    concepts = metrics['concept'].unique()
    period_order = sorted(metrics['period'].unique())
    
    for concept in concepts:
        concept_data = metrics[metrics['concept'] == concept]
        concept_data = concept_data.sort_values('period')
        
        period_numeric = [period_order.index(p) for p in concept_data['period']]
        
        ax.plot(period_numeric, concept_data['displacement'], 
               marker='s', linewidth=2, markersize=8, 
               label=concept.replace('_', ' ').title())
    
    ax.set_xticks(range(len(period_order)))
    ax.set_xticklabels(period_order)
    
    ax.set_xlabel('Period', fontsize=12, fontweight='bold')
    ax.set_ylabel('Vector Displacement (L2 Norm)', fontsize=12, fontweight='bold')
    ax.set_title('Semantic Change Magnitude Over Time', fontsize=14, fontweight='bold')
    ax.legend(loc='best', frameon=True, shadow=True)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight')
    plt.close()
    
    print(f"Saved displacement plot to {output_path}")


def generate_all_visualizations(metrics: pd.DataFrame, aligned_models: Dict[str, Word2Vec],
                               config: Dict) -> None:
    """
    Generate all visualization figures.
    
    Args:
        metrics: DataFrame with semantic change metrics
        aligned_models: Dictionary mapping period names to aligned models
        config: Configuration dictionary
    """
    figures_dir = Path(config['paths']['figures_dir'])
    figures_dir.mkdir(parents=True, exist_ok=True)
    
    vis_config = config.get('visualization', {})
    dpi = vis_config.get('figure_dpi', 300)
    
    concepts = metrics['concept'].unique()
    
    print("\nGenerating visualizations...")
    
    # Similarity over time
    similarity_path = figures_dir / "similarity_over_time.png"
    plot_similarity_over_time(metrics, str(similarity_path), dpi=dpi)
    
    # Displacement over time
    displacement_path = figures_dir / "displacement_over_time.png"
    plot_displacement_over_time(metrics, str(displacement_path), dpi=dpi)
    
    # Per-concept visualizations
    for concept in concepts:
        concept_name = concept.replace('_', '_').lower()
        
        # Neighborhood evolution
        neighbor_path = figures_dir / f"neighborhood_evolution_{concept_name}.png"
        plot_neighborhood_evolution(concept, aligned_models, str(neighbor_path), dpi=dpi)
        
        # t-SNE projection
        tsne_path = figures_dir / f"tsne_{concept_name}.png"
        plot_tsne_projection(concept, aligned_models, str(tsne_path), dpi=dpi)
    
    print("\nAll visualizations generated successfully")

