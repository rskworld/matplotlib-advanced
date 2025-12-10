"""
Example: Big Data Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to visualize large datasets efficiently.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt
import time

# Add src to path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))
from plot_utils import set_publication_style, save_figure
from big_data_utils import (
    downsample_data,
    generate_large_dataset,
    create_2d_histogram
)

def main():
    # Set publication style
    set_publication_style()
    np.random.seed(42)
    
    print("Generating large dataset (500K rows)...")
    start_time = time.time()
    large_df = generate_large_dataset(n=500000, n_features=5)
    print(f"Generation time: {time.time() - start_time:.2f} seconds")
    print(f"Dataset shape: {large_df.shape}")
    print(f"Memory usage: {large_df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Create figure with multiple visualizations
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Big Data Visualization Examples', fontsize=18, fontweight='bold', y=0.995)
    
    # 1. Downsampled histogram
    print("\nDownsampling data...")
    downsampled = downsample_data(large_df['feature_1'], target_size=10000, method='random')
    axes[0, 0].hist(downsampled, bins=50, color='steelblue', alpha=0.7, edgecolor='black')
    axes[0, 0].set_title('Downsampled Histogram (10K points)', fontsize=12, fontweight='bold')
    axes[0, 0].set_xlabel('Value')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].grid(True, alpha=0.3, linestyle='--')
    
    # 2. 2D Histogram
    print("Creating 2D histogram...")
    x = large_df['feature_1'].values
    y = large_df['feature_2'].values
    H, x_edges, y_edges = create_2d_histogram(x, y, bins=50, downsample=True, max_points=100000)
    im = axes[0, 1].imshow(H.T, origin='lower', 
                          extent=[x_edges[0], x_edges[-1], y_edges[0], y_edges[-1]],
                          cmap='viridis', aspect='auto')
    axes[0, 1].set_title('2D Histogram', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Feature 1')
    axes[0, 1].set_ylabel('Feature 2')
    plt.colorbar(im, ax=axes[0, 1])
    
    # 3. Aggregated time series
    print("Aggregating time series...")
    time_agg = large_df.groupby(large_df['timestamp'].dt.hour)['feature_1'].mean()
    axes[1, 0].plot(time_agg.index, time_agg.values, 'o-', linewidth=2, color='coral', markersize=6)
    axes[1, 0].set_title('Hourly Aggregation', fontsize=12, fontweight='bold')
    axes[1, 0].set_xlabel('Hour of Day')
    axes[1, 0].set_ylabel('Mean Value')
    axes[1, 0].grid(True, alpha=0.3, linestyle='--')
    
    # 4. Category distribution
    print("Creating category distribution...")
    cat_counts = large_df['category'].value_counts()
    axes[1, 1].bar(cat_counts.index, cat_counts.values, 
                  color='purple', alpha=0.7, edgecolor='black')
    axes[1, 1].set_title('Category Distribution', fontsize=12, fontweight='bold')
    axes[1, 1].set_xlabel('Category')
    axes[1, 1].set_ylabel('Count')
    axes[1, 1].grid(True, alpha=0.3, linestyle='--', axis='y')
    
    plt.tight_layout()
    
    # Save figure
    save_figure(fig, 'big_data_example', dpi=300, formats=['png', 'pdf'])
    print("\nVisualization complete!")
    plt.show()

if __name__ == '__main__':
    main()

