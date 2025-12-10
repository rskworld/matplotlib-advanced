"""
Example: Advanced Histogram Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to create publication-quality histograms.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))
from plot_utils import set_publication_style, save_figure
from data_generator import generate_normal_data

def main():
    # Set publication style
    set_publication_style()
    np.random.seed(42)
    
    # Generate sample data
    data = generate_normal_data(n=1000, mean=50, std=10)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot histogram
    n, bins, patches = ax.hist(data, bins=30, edgecolor='black', alpha=0.7, color='steelblue')
    
    # Customize
    ax.set_xlabel('Value', fontsize=14, fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=14, fontweight='bold')
    ax.set_title('Histogram of Normal Distribution', fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add statistics
    mean_val = np.mean(data)
    std_val = np.std(data)
    ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
    ax.axvline(mean_val + std_val, color='orange', linestyle='--', linewidth=2, label=f'±1 SD')
    ax.axvline(mean_val - std_val, color='orange', linestyle='--', linewidth=2)
    
    ax.legend(fontsize=12)
    plt.tight_layout()
    
    # Save figure
    save_figure(fig, 'histogram_example', dpi=300, formats=['png', 'pdf'])
    plt.show()

if __name__ == '__main__':
    main()

