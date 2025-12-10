"""
Advanced Plot Types for Matplotlib Visualizations
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module contains functions for creating advanced plot types.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import LinearSegmentedColormap
from typing import List, Tuple, Optional
import pandas as pd


def create_heatmap(data: np.ndarray,
                   x_labels: Optional[List] = None,
                   y_labels: Optional[List] = None,
                   cmap: str = 'viridis',
                   figsize: Tuple[int, int] = (10, 8)) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a publication-quality heatmap.
    
    Parameters:
    -----------
    data : np.ndarray
        2D array of data
    x_labels : List, optional
        X-axis labels
    y_labels : List, optional
        Y-axis labels
    cmap : str
        Colormap name
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    fig, ax
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    im = ax.imshow(data, cmap=cmap, aspect='auto', interpolation='nearest')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Value', fontsize=12, fontweight='bold')
    
    # Set labels
    if x_labels:
        ax.set_xticks(np.arange(len(x_labels)))
        ax.set_xticklabels(x_labels, rotation=45, ha='right')
    if y_labels:
        ax.set_yticks(np.arange(len(y_labels)))
        ax.set_yticklabels(y_labels)
    
    # Add text annotations
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            text = ax.text(j, i, f'{data[i, j]:.2f}',
                          ha="center", va="center", color="white", fontsize=8)
    
    ax.set_title('Heatmap', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    
    return fig, ax


def create_violin_plot(data: List[np.ndarray],
                      labels: Optional[List[str]] = None,
                      figsize: Tuple[int, int] = (10, 6)) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a violin plot for distribution comparison.
    
    Parameters:
    -----------
    data : List[np.ndarray]
        List of arrays, one per group
    labels : List[str], optional
        Group labels
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    fig, ax
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    parts = ax.violinplot(data, positions=range(len(data)), 
                         showmeans=True, showmedians=True)
    
    # Customize violin plots
    for pc in parts['bodies']:
        pc.set_facecolor('steelblue')
        pc.set_alpha(0.7)
    
    if labels:
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, fontsize=12)
    
    ax.set_ylabel('Value', fontsize=14, fontweight='bold')
    ax.set_title('Violin Plot', fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    plt.tight_layout()
    return fig, ax


def create_ridge_plot(data_dict: dict,
                     figsize: Tuple[int, int] = (12, 8),
                     overlap: float = 0.8) -> Tuple[plt.Figure, List]:
    """
    Create a ridge plot (joy plot) for multiple distributions.
    
    Parameters:
    -----------
    data_dict : dict
        Dictionary of {label: data_array}
    figsize : Tuple
        Figure size
    overlap : float
        Overlap factor between plots (0-1)
        
    Returns:
    --------
    fig, axes
    """
    n_plots = len(data_dict)
    fig, axes = plt.subplots(n_plots, 1, figsize=figsize, sharex=True)
    
    if n_plots == 1:
        axes = [axes]
    
    colors = plt.cm.viridis(np.linspace(0, 1, n_plots))
    
    for idx, (label, data) in enumerate(data_dict.items()):
        ax = axes[idx]
        
        # Create KDE
        from scipy.stats import gaussian_kde
        kde = gaussian_kde(data)
        x = np.linspace(data.min(), data.max(), 200)
        y = kde(x)
        
        # Normalize and offset
        y_norm = y / y.max() * overlap
        y_offset = idx * (1 - overlap)
        
        ax.fill_between(x, y_offset, y_offset + y_norm, 
                        color=colors[idx], alpha=0.7, edgecolor='black')
        ax.plot(x, y_offset + y_norm, color='black', linewidth=1.5)
        
        ax.set_ylabel(label, fontsize=12, fontweight='bold', rotation=0, ha='right')
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        if idx == n_plots - 1:
            ax.set_xlabel('Value', fontsize=14, fontweight='bold')
        else:
            ax.set_xticks([])
    
    fig.suptitle('Ridge Plot (Joy Plot)', fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    return fig, axes


def create_waterfall_chart(categories: List[str],
                          values: np.ndarray,
                          figsize: Tuple[int, int] = (12, 6)) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a waterfall chart.
    
    Parameters:
    -----------
    categories : List[str]
        Category labels
    values : np.ndarray
        Values for each category
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    fig, ax
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Calculate cumulative values
    cumulative = np.cumsum(np.concatenate([[0], values]))
    
    # Colors: green for positive, red for negative
    colors = ['green' if v >= 0 else 'red' for v in values]
    
    # Plot bars
    for i in range(len(values)):
        ax.bar(i, values[i], bottom=cumulative[i], 
               color=colors[i], alpha=0.7, edgecolor='black', linewidth=1.5)
    
    # Add value labels
    for i in range(len(values)):
        height = cumulative[i] + values[i] / 2
        ax.text(i, height, f'{values[i]:.1f}', 
               ha='center', va='center', fontsize=10, fontweight='bold')
    
    ax.set_xticks(range(len(categories)))
    ax.set_xticklabels(categories, rotation=45, ha='right')
    ax.set_ylabel('Cumulative Value', fontsize=14, fontweight='bold')
    ax.set_title('Waterfall Chart', fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    plt.tight_layout()
    return fig, ax


def create_sankey_diagram(source: List[int],
                        target: List[int],
                        value: List[float],
                        labels: Optional[List[str]] = None,
                        figsize: Tuple[int, int] = (12, 8)) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a simple Sankey diagram representation.
    Note: For full Sankey diagrams, consider using plotly or other libraries.
    This is a simplified matplotlib version.
    
    Parameters:
    -----------
    source : List[int]
        Source node indices
    target : List[int]
        Target node indices
    value : List[float]
        Flow values
    labels : List[str], optional
        Node labels
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    fig, ax
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Simplified representation
    unique_nodes = sorted(set(source + target))
    n_nodes = len(unique_nodes)
    
    # Create node positions
    node_positions = {node: i for i, node in enumerate(unique_nodes)}
    
    # Normalize values for visualization
    max_val = max(value)
    normalized_values = [v / max_val for v in value]
    
    # Draw connections
    for s, t, v, nv in zip(source, target, value, normalized_values):
        y1 = node_positions[s]
        y2 = node_positions[t]
        
        # Draw curved connection
        x = np.linspace(0, 1, 100)
        y = y1 + (y2 - y1) * x + nv * 0.3 * np.sin(np.pi * x)
        
        ax.plot(x, y, linewidth=nv * 10, alpha=0.6, color='steelblue')
    
    # Draw nodes
    for node in unique_nodes:
        y_pos = node_positions[node]
        label = labels[node] if labels and node < len(labels) else f'Node {node}'
        ax.scatter([0, 1], [y_pos, y_pos], s=200, c='coral', 
                  edgecolors='black', linewidth=2, zorder=5)
        ax.text(-0.1, y_pos, label, ha='right', va='center', fontsize=10)
        ax.text(1.1, y_pos, label, ha='left', va='center', fontsize=10)
    
    ax.set_xlim(-0.3, 1.3)
    ax.set_ylim(-0.5, n_nodes - 0.5)
    ax.axis('off')
    ax.set_title('Sankey Diagram (Simplified)', fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    return fig, ax


def create_radar_chart(categories: List[str],
                      values: List[float],
                      title: str = 'Radar Chart',
                      figsize: Tuple[int, int] = (8, 8)) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a radar chart (spider chart).
    
    Parameters:
    -----------
    categories : List[str]
        Category labels
    values : List[float]
        Values for each category (should be normalized 0-1)
    title : str
        Chart title
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    fig, ax
    """
    fig, ax = plt.subplots(figsize=figsize, subplot_kw=dict(projection='polar'))
    
    # Number of categories
    N = len(categories)
    
    # Compute angle for each category
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]  # Complete the circle
    
    # Values
    values += values[:1]
    
    # Plot
    ax.plot(angles, values, 'o-', linewidth=2, color='steelblue')
    ax.fill(angles, values, alpha=0.25, color='steelblue')
    
    # Add category labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=12)
    
    # Set y-axis limits
    ax.set_ylim(0, 1)
    ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], fontsize=10)
    ax.grid(True)
    
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    return fig, ax

