"""
Example: Heatmap Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to create publication-quality heatmaps.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))
from plot_utils import set_publication_style, save_figure
from advanced_plots import create_heatmap
from data_generator import generate_large_correlation_matrix

def main():
    # Set publication style
    set_publication_style()
    np.random.seed(42)
    
    # Generate correlation matrix
    print("Generating correlation matrix data...")
    df = generate_large_correlation_matrix(n_features=15, n_samples=1000, correlation_structure='block')
    corr_matrix = df.corr()
    
    # Create heatmap
    fig, ax = create_heatmap(corr_matrix.values,
                            x_labels=[f'F{i+1}' for i in range(len(corr_matrix))],
                            y_labels=[f'F{i+1}' for i in range(len(corr_matrix))],
                            cmap='coolwarm',
                            figsize=(12, 10))
    
    ax.set_title('Correlation Matrix Heatmap', fontsize=16, fontweight='bold', pad=20)
    
    # Save figure
    save_figure(fig, 'heatmap_example', dpi=300, formats=['png', 'pdf'])
    plt.show()

if __name__ == '__main__':
    main()

