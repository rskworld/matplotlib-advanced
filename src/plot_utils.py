"""
Plot Utilities for Advanced Matplotlib Visualizations
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module contains utility functions for creating publication-quality plots.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib import rcParams
from typing import Optional, Tuple, List


def set_publication_style(font_size: int = 12, font_family: str = 'serif'):
    """
    Set matplotlib style for publication-quality figures.
    
    Parameters:
    -----------
    font_size : int
        Base font size for the plot
    font_family : str
        Font family ('serif', 'sans-serif', 'monospace')
    """
    rcParams['font.size'] = font_size
    rcParams['font.family'] = font_family
    rcParams['axes.linewidth'] = 1.5
    rcParams['axes.labelsize'] = font_size + 2
    rcParams['axes.titlesize'] = font_size + 4
    rcParams['xtick.labelsize'] = font_size
    rcParams['ytick.labelsize'] = font_size
    rcParams['legend.fontsize'] = font_size
    rcParams['figure.titlesize'] = font_size + 6
    rcParams['lines.linewidth'] = 2
    rcParams['lines.markersize'] = 8


def create_custom_colormap(colors: List[str], name: str = 'custom'):
    """
    Create a custom colormap from a list of colors.
    
    Parameters:
    -----------
    colors : List[str]
        List of color names or hex codes
    name : str
        Name for the colormap
        
    Returns:
    --------
    matplotlib.colors.LinearSegmentedColormap
    """
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list(name, colors)


def add_statistical_annotation(ax, x1: float, x2: float, y: float, 
                               text: str = '*', line_height: float = 0.05):
    """
    Add statistical annotation between two groups.
    
    Parameters:
    -----------
    ax : matplotlib.axes.Axes
        Axes object to annotate
    x1, x2 : float
        X positions of the two groups
    y : float
        Y position for the annotation line
    text : str
        Annotation text (e.g., '*', '**', 'ns')
    line_height : float
        Height of the annotation line
    """
    # Draw line
    ax.plot([x1, x1, x2, x2], [y, y + line_height, y + line_height, y], 
            'k-', linewidth=1.5)
    # Add text
    ax.text((x1 + x2) / 2, y + line_height, text, 
            ha='center', va='bottom', fontsize=12, fontweight='bold')


def save_figure(fig, filename: str, dpi: int = 300, 
                formats: List[str] = ['png', 'pdf']):
    """
    Save figure in multiple formats for publication.
    
    Parameters:
    -----------
    fig : matplotlib.figure.Figure
        Figure object to save
    filename : str
        Base filename (without extension)
    dpi : int
        Resolution for raster formats
    formats : List[str]
        List of formats to save ('png', 'pdf', 'svg', 'eps')
    """
    import os
    os.makedirs('output', exist_ok=True)
    
    for fmt in formats:
        filepath = f'output/{filename}.{fmt}'
        fig.savefig(filepath, dpi=dpi, bbox_inches='tight', format=fmt)
        print(f"Saved: {filepath}")


def create_subplot_grid(n_plots: int, ncols: int = 3, 
                        figsize: Tuple[float, float] = (15, 5)) -> Tuple[plt.Figure, List]:
    """
    Create a grid of subplots with optimal layout.
    
    Parameters:
    -----------
    n_plots : int
        Number of plots needed
    ncols : int
        Number of columns
    figsize : Tuple[float, float]
        Figure size (width, height)
        
    Returns:
    --------
    fig : matplotlib.figure.Figure
    axes : List of axes objects
    """
    nrows = int(np.ceil(n_plots / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
    
    if n_plots == 1:
        axes = [axes]
    elif nrows == 1:
        axes = axes.flatten() if hasattr(axes, 'flatten') else [axes]
    else:
        axes = axes.flatten()
    
    # Hide unused subplots
    for i in range(n_plots, len(axes)):
        axes[i].axis('off')
    
    return fig, axes[:n_plots]

