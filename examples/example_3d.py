"""
Example: 3D Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to create 3D visualizations.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))
from plot_utils import set_publication_style, save_figure
from data_generator import generate_3d_data

def main():
    # Set publication style
    set_publication_style()
    np.random.seed(42)
    
    # Generate 3D data
    df = generate_3d_data(n=300)
    
    # Create 3D scatter plot
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Scatter plot with color mapping
    scatter = ax.scatter(df['x'], df['y'], df['z'], 
                        c=df['color'], cmap='viridis', 
                        s=50, alpha=0.6, edgecolors='black', linewidth=0.5)
    
    ax.set_xlabel('X Axis', fontsize=12, fontweight='bold')
    ax.set_ylabel('Y Axis', fontsize=12, fontweight='bold')
    ax.set_zlabel('Z Axis', fontsize=12, fontweight='bold')
    ax.set_title('3D Scatter Plot', fontsize=16, fontweight='bold', pad=20)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax, shrink=0.5, aspect=20)
    cbar.set_label('Distance from Origin', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    # Save figure
    save_figure(fig, '3d_scatter_example', dpi=300, formats=['png', 'pdf'])
    plt.show()

if __name__ == '__main__':
    main()

