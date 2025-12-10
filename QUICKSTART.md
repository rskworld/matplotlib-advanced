# Quick Start Guide

<!--
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
-->

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate sample data (optional):**
   ```bash
   python scripts/generate_sample_data.py
   ```

3. **Create project image (optional):**
   ```bash
   python scripts/create_project_image.py
   ```

## Running Examples

### Jupyter Notebooks

1. Start Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

2. Navigate to the `notebooks/` directory and open any notebook:
   - `01_histograms_and_distributions.ipynb` - Learn histogram techniques
   - `02_scatter_plots.ipynb` - Advanced scatter plot methods
   - `03_bar_charts.ipynb` - Bar chart customization
   - `04_subplot_layouts.ipynb` - Multi-panel layouts
   - `05_3d_visualizations.ipynb` - 3D plotting
   - `06_custom_styling.ipynb` - Custom themes and styling
   - `07_statistical_annotations.ipynb` - Statistical annotations

### Python Scripts

Run example scripts directly:

```bash
# Histogram example
python examples/example_histogram.py

# Scatter plot example
python examples/example_scatter.py

# 3D visualization example
python examples/example_3d.py
```

## Project Structure

```
matplotlib-advanced/
├── notebooks/              # Jupyter notebooks with tutorials
│   ├── 01_histograms_and_distributions.ipynb
│   ├── 02_scatter_plots.ipynb
│   ├── 03_bar_charts.ipynb
│   ├── 04_subplot_layouts.ipynb
│   ├── 05_3d_visualizations.ipynb
│   ├── 06_custom_styling.ipynb
│   └── 07_statistical_annotations.ipynb
├── src/                    # Reusable Python modules
│   ├── plot_utils.py       # Plotting utilities
│   └── data_generator.py   # Data generation functions
├── examples/               # Standalone example scripts
│   ├── example_histogram.py
│   ├── example_scatter.py
│   └── example_3d.py
├── scripts/                # Utility scripts
│   ├── generate_sample_data.py
│   └── create_project_image.py
├── data/                   # Sample datasets (generated)
├── output/                 # Generated visualizations (created automatically)
├── requirements.txt        # Python dependencies
├── README.md              # Main documentation
└── index.html             # Demo page
```

## Key Features

- **Publication-quality figures** with customizable styling
- **Multiple visualization types**: histograms, scatter plots, bar charts, 3D plots, heatmaps, violin plots
- **Big Data Support**: Efficient visualization of datasets with 1M+ rows
- **Statistical annotations** for significance testing
- **Multi-panel layouts** for complex figure arrangements
- **Animation support** for time-evolving data
- **Advanced charts**: Waterfall, radar, ridge plots, and more
- **Export capabilities** in PNG, PDF, SVG formats

## Need Help?

- Website: https://rskworld.in
- Email: help@rskworld.in
- Phone: +91 93305 39277

## License

This project is provided as free programming resources and source code.

