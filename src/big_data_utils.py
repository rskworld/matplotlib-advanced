"""
Big Data Utilities for Advanced Matplotlib Visualizations
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module contains utilities for handling large datasets efficiently.
"""

import numpy as np
import pandas as pd
from typing import Tuple, Optional, Union
from scipy import stats


def downsample_data(data: Union[np.ndarray, pd.Series], 
                    target_size: int = 10000,
                    method: str = 'random') -> Union[np.ndarray, pd.Series]:
    """
    Downsample large datasets for visualization.
    
    Parameters:
    -----------
    data : np.ndarray or pd.Series
        Input data to downsample
    target_size : int
        Target number of samples
    method : str
        Downsampling method ('random', 'uniform', 'quantile')
        
    Returns:
    --------
    Downsampled data
    """
    if len(data) <= target_size:
        return data
    
    if method == 'random':
        indices = np.random.choice(len(data), target_size, replace=False)
        indices = np.sort(indices)
        return data[indices] if isinstance(data, np.ndarray) else data.iloc[indices]
    
    elif method == 'uniform':
        step = len(data) // target_size
        indices = np.arange(0, len(data), step)[:target_size]
        return data[indices] if isinstance(data, np.ndarray) else data.iloc[indices]
    
    elif method == 'quantile':
        # Sample from quantiles to preserve distribution
        quantiles = np.linspace(0, 1, target_size)
        if isinstance(data, pd.Series):
            return data.quantile(quantiles)
        else:
            sorted_data = np.sort(data)
            indices = (quantiles * (len(data) - 1)).astype(int)
            return sorted_data[indices]
    
    return data


def aggregate_large_dataframe(df: pd.DataFrame, 
                              group_cols: list,
                              agg_dict: dict,
                              max_groups: int = 1000) -> pd.DataFrame:
    """
    Aggregate large dataframes for visualization.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    group_cols : list
        Columns to group by
    agg_dict : dict
        Aggregation dictionary
    max_groups : int
        Maximum number of groups (will downsample if exceeded)
        
    Returns:
    --------
    Aggregated dataframe
    """
    grouped = df.groupby(group_cols).agg(agg_dict).reset_index()
    
    if len(grouped) > max_groups:
        # Downsample groups
        indices = np.random.choice(len(grouped), max_groups, replace=False)
        return grouped.iloc[indices]
    
    return grouped


def hexbin_data(x: np.ndarray, y: np.ndarray, 
                gridsize: int = 50) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Prepare data for hexbin visualization (efficient for large datasets).
    
    Parameters:
    -----------
    x, y : np.ndarray
        Input arrays
    gridsize : int
        Number of hexagons in x direction
        
    Returns:
    --------
    Tuple of (x_centers, y_centers, counts)
    """
    # Use hexbin for efficient binning
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(1, 1))
    hb = ax.hexbin(x, y, gridsize=gridsize, extent=None)
    plt.close(fig)  # Close the figure, we just want the binning
    
    # Get hexbin centers and counts
    counts = hb.get_array()
    offsets = hb.get_offsets()
    if len(offsets) > 0:
        x_centers, y_centers = offsets.T
    else:
        x_centers = np.array([])
        y_centers = np.array([])
    
    return x_centers, y_centers, counts


def create_2d_histogram(x: np.ndarray, y: np.ndarray,
                       bins: int = 50,
                       downsample: bool = True,
                       max_points: int = 100000) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Create 2D histogram for large datasets.
    
    Parameters:
    -----------
    x, y : np.ndarray
        Input arrays
    bins : int
        Number of bins
    downsample : bool
        Whether to downsample if data is too large
    max_points : int
        Maximum points before downsampling
        
    Returns:
    --------
    Tuple of (H, x_edges, y_edges)
    """
    if downsample and len(x) > max_points:
        indices = np.random.choice(len(x), max_points, replace=False)
        x = x[indices]
        y = y[indices]
    
    H, x_edges, y_edges = np.histogram2d(x, y, bins=bins)
    return H, x_edges, y_edges


def streaming_aggregate(data_stream, window_size: int = 1000):
    """
    Generator for streaming aggregation of data.
    
    Parameters:
    -----------
    data_stream : iterable
        Stream of data points
    window_size : int
        Size of aggregation window
        
    Yields:
    -------
    Aggregated statistics for each window
    """
    window = []
    for point in data_stream:
        window.append(point)
        if len(window) >= window_size:
            yield {
                'mean': np.mean(window),
                'std': np.std(window),
                'min': np.min(window),
                'max': np.max(window),
                'count': len(window)
            }
            window = []
    
    # Yield remaining data
    if window:
        yield {
            'mean': np.mean(window),
            'std': np.std(window),
            'min': np.min(window),
            'max': np.max(window),
            'count': len(window)
        }


def generate_large_dataset(n: int = 1000000,
                          n_features: int = 10,
                          noise_level: float = 0.1) -> pd.DataFrame:
    """
    Generate a large synthetic dataset for testing.
    
    Parameters:
    -----------
    n : int
        Number of samples
    n_features : int
        Number of features
    noise_level : float
        Noise level
        
    Returns:
    --------
    pd.DataFrame with generated data
    """
    np.random.seed(42)
    
    # Generate correlated features
    data = {}
    base_feature = np.random.normal(0, 1, n)
    
    for i in range(n_features):
        # Create correlated features
        feature = base_feature + np.random.normal(0, noise_level, n) * (i + 1)
        data[f'feature_{i+1}'] = feature
    
    # Add some categorical data
    categories = ['A', 'B', 'C', 'D', 'E']
    data['category'] = np.random.choice(categories, n)
    
    # Add timestamp
    data['timestamp'] = pd.date_range('2020-01-01', periods=n, freq='1min')
    
    return pd.DataFrame(data)


def optimize_for_visualization(df: pd.DataFrame,
                               target_memory_mb: float = 100) -> pd.DataFrame:
    """
    Optimize dataframe memory usage for visualization.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    target_memory_mb : float
        Target memory usage in MB
        
    Returns:
    --------
    Optimized dataframe
    """
    current_memory = df.memory_usage(deep=True).sum() / 1024**2
    
    if current_memory <= target_memory_mb:
        return df
    
    # Downsample to target size
    target_rows = int(len(df) * (target_memory_mb / current_memory))
    
    if target_rows < len(df):
        indices = np.random.choice(len(df), target_rows, replace=False)
        return df.iloc[indices].copy()
    
    return df

