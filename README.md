# Advanced Matplotlib Visualizations

<!--
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
Description: Advanced statistical charts and plots using Matplotlib
-->

## Description

This project showcases advanced Matplotlib visualization techniques for statistical analysis. It includes custom styling, subplot arrangements, 3D plots, and publication-quality figures. Perfect for creating professional statistical visualizations.

## Features

### Core Features
- Custom plot styling and themes
- Multi-panel figure layouts
- 3D visualizations
- Publication-quality figures
- Statistical annotation and labeling

### Advanced Features
- **Big Data Handling**: Efficient visualization of large datasets (1M+ rows)
  - Data downsampling (random, uniform, quantile methods)
  - Memory optimization
  - 2D histograms for large scatter plots
  - Streaming aggregation

- **Advanced Chart Types**
  - Heatmaps and correlation matrices
  - Violin plots for distribution comparison
  - Ridge plots (Joy plots)
  - Waterfall charts
  - Radar charts (Spider charts)
  - Sankey diagrams

- **Animation Support**
  - Animated time series
  - Scatter plot evolution
  - Export to GIF format

- **Performance Optimization**
  - Automatic downsampling for large datasets
  - Efficient binning algorithms
  - Memory-aware visualization

## Technologies

- Python
- Matplotlib
- Pandas
- NumPy
- SciPy
- Jupyter Notebook

## Installation

1. Clone or download this repository
2. Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

Open the Jupyter notebooks in the `notebooks/` directory to explore different visualization techniques:

### Basic Visualizations
- `01_histograms_and_distributions.ipynb` - Histogram and distribution plots
- `02_scatter_plots.ipynb` - Advanced scatter plot visualizations
- `03_bar_charts.ipynb` - Custom bar chart designs
- `04_subplot_layouts.ipynb` - Multi-panel figure arrangements
- `05_3d_visualizations.ipynb` - 3D plotting examples
- `06_custom_styling.ipynb` - Custom themes and styling
- `07_statistical_annotations.ipynb` - Statistical annotations and labels

### Advanced Visualizations
- `08_heatmaps_and_correlation.ipynb` - Heatmaps and correlation matrices
- `09_violin_and_ridge_plots.ipynb` - Violin plots and ridge plots (Joy plots)
- `10_big_data_visualization.ipynb` - **Big data visualization techniques**
- `11_advanced_charts.ipynb` - Waterfall charts, radar charts, and more
- `12_animations.ipynb` - Animated visualizations

## Project Structure

```
matplotlib-advanced/
├── notebooks/          # Jupyter notebooks with examples (12 notebooks)
├── src/               # Python modules and utilities
│   ├── plot_utils.py          # Core plotting utilities
│   ├── data_generator.py      # Data generation functions
│   ├── big_data_utils.py      # Big data handling utilities
│   ├── advanced_plots.py      # Advanced chart types
│   └── animation_utils.py     # Animation utilities
├── examples/          # Standalone example scripts
│   ├── example_histogram.py
│   ├── example_scatter.py
│   ├── example_3d.py
│   ├── example_big_data.py    # Big data examples
│   └── example_heatmap.py
├── scripts/           # Utility scripts
│   ├── generate_sample_data.py
│   └── create_project_image.py
├── data/              # Sample datasets (generated)
├── output/            # Generated visualization outputs
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## Big Data Capabilities

This project includes specialized utilities for handling large datasets:

- **Downsampling**: Reduce dataset size while preserving statistical properties
- **Aggregation**: Efficient grouping and aggregation for visualization
- **2D Histograms**: Handle millions of points in scatter plots
- **Memory Optimization**: Automatic memory management for large datasets
- **Streaming**: Process data in chunks for real-time visualization

Example usage:
```python
from src.big_data_utils import downsample_data, generate_large_dataset

# Generate 1M row dataset
large_df = generate_large_dataset(n=1000000)

# Downsample for visualization
downsampled = downsample_data(large_df['feature_1'], target_size=10000)
```

## Author

**RSK World**
- Website: https://rskworld.in
- Email: help@rskworld.in
- Phone: +91 93305 39277

## License

This project is provided as free programming resources and source code.

