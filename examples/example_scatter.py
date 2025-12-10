"""
Example: Advanced Scatter Plot Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to create publication-quality scatter plots with regression lines.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))
from plot_utils import set_publication_style, save_figure
from data_generator import generate_correlation_data

def main():
    # Set publication style
    set_publication_style()
    np.random.seed(42)
    
    # Generate correlated data
    df = generate_correlation_data(n=300, correlation=0.75)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Scatter plot
    ax.scatter(df['x'], df['y'], alpha=0.6, s=50, color='steelblue', 
               edgecolors='black', linewidth=0.5)
    
    # Calculate and plot regression line
    slope, intercept, r_value, p_value, std_err = stats.linregress(df['x'], df['y'])
    line_x = np.linspace(df['x'].min(), df['x'].max(), 100)
    line_y = slope * line_x + intercept
    ax.plot(line_x, line_y, 'r-', linewidth=3, label=f'Regression (r={r_value:.3f})')
    
    # Add statistics text
    stats_text = f'r = {r_value:.3f}\np < 0.001'
    ax.text(0.05, 0.95, stats_text, transform=ax.transAxes, 
            fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax.set_xlabel('X Variable', fontsize=14, fontweight='bold')
    ax.set_ylabel('Y Variable', fontsize=14, fontweight='bold')
    ax.set_title('Scatter Plot with Linear Regression', fontsize=16, fontweight='bold', pad=20)
    ax.legend(fontsize=12)
    ax.grid(True, alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    
    # Save figure
    save_figure(fig, 'scatter_example', dpi=300, formats=['png', 'pdf'])
    plt.show()

if __name__ == '__main__':
    main()

