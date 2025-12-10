"""
Data Generator for Advanced Matplotlib Visualizations
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module generates sample datasets for visualization examples.
"""

import numpy as np
import pandas as pd
from scipy import stats


def generate_normal_data(n: int = 1000, mean: float = 0, std: float = 1) -> np.ndarray:
    """
    Generate normally distributed data.
    
    Parameters:
    -----------
    n : int
        Number of samples
    mean : float
        Mean of the distribution
    std : float
        Standard deviation
        
    Returns:
    --------
    np.ndarray
    """
    return np.random.normal(mean, std, n)


def generate_correlation_data(n: int = 500, correlation: float = 0.7) -> pd.DataFrame:
    """
    Generate correlated bivariate data.
    
    Parameters:
    -----------
    n : int
        Number of samples
    correlation : float
        Desired correlation coefficient
        
    Returns:
    --------
    pd.DataFrame with columns 'x' and 'y'
    """
    mean = [0, 0]
    cov = [[1, correlation], [correlation, 1]]
    data = np.random.multivariate_normal(mean, cov, n)
    return pd.DataFrame(data, columns=['x', 'y'])


def generate_time_series_data(n_points: int = 100, 
                              trend: float = 0.1,
                              seasonality: bool = True) -> pd.DataFrame:
    """
    Generate time series data with trend and seasonality.
    
    Parameters:
    -----------
    n_points : int
        Number of time points
    trend : float
        Linear trend coefficient
    seasonality : bool
        Whether to add seasonal component
        
    Returns:
    --------
    pd.DataFrame with columns 'time' and 'value'
    """
    time = np.arange(n_points)
    trend_component = trend * time
    noise = np.random.normal(0, 2, n_points)
    
    if seasonality:
        seasonal = 5 * np.sin(2 * np.pi * time / 12)
        value = 50 + trend_component + seasonal + noise
    else:
        value = 50 + trend_component + noise
    
    return pd.DataFrame({'time': time, 'value': value})


def generate_categorical_data(n_categories: int = 5, 
                              n_samples: int = 100) -> pd.DataFrame:
    """
    Generate categorical data with multiple groups.
    
    Parameters:
    -----------
    n_categories : int
        Number of categories
    n_samples : int
        Samples per category
        
    Returns:
    --------
    pd.DataFrame with columns 'category' and 'value'
    """
    categories = [f'Group {i+1}' for i in range(n_categories)]
    data = []
    
    for i, cat in enumerate(categories):
        values = np.random.normal(50 + i * 10, 10, n_samples)
        data.extend([(cat, val) for val in values])
    
    return pd.DataFrame(data, columns=['category', 'value'])


def generate_3d_data(n: int = 200) -> pd.DataFrame:
    """
    Generate 3D scatter plot data.
    
    Parameters:
    -----------
    n : int
        Number of points
        
    Returns:
    --------
    pd.DataFrame with columns 'x', 'y', 'z', 'color'
    """
    x = np.random.normal(0, 1, n)
    y = np.random.normal(0, 1, n)
    z = x + y + np.random.normal(0, 0.5, n)
    color = np.sqrt(x**2 + y**2 + z**2)
    
    return pd.DataFrame({'x': x, 'y': y, 'z': z, 'color': color})


def generate_large_time_series(n_points: int = 100000,
                               n_series: int = 5,
                               trend: float = 0.01,
                               seasonality: bool = True) -> pd.DataFrame:
    """
    Generate large time series dataset with multiple series.
    
    Parameters:
    -----------
    n_points : int
        Number of time points per series
    n_series : int
        Number of time series
    trend : float
        Linear trend coefficient
    seasonality : bool
        Whether to add seasonal component
        
    Returns:
    --------
    pd.DataFrame with columns 'time', 'series_id', 'value'
    """
    data = []
    time = np.arange(n_points)
    
    for i in range(n_series):
        trend_component = trend * time * (i + 1)
        noise = np.random.normal(0, 2, n_points)
        
        if seasonality:
            seasonal = 5 * np.sin(2 * np.pi * time / 12 + i)
            value = 50 + trend_component + seasonal + noise
        else:
            value = 50 + trend_component + noise
        
        series_data = pd.DataFrame({
            'time': time,
            'series_id': f'Series_{i+1}',
            'value': value
        })
        data.append(series_data)
    
    return pd.concat(data, ignore_index=True)


def generate_large_correlation_matrix(n_features: int = 100,
                                     n_samples: int = 10000,
                                     correlation_structure: str = 'random') -> pd.DataFrame:
    """
    Generate large dataset with correlation structure.
    
    Parameters:
    -----------
    n_features : int
        Number of features
    n_samples : int
        Number of samples
    correlation_structure : str
        Type of correlation ('random', 'block', 'hierarchical')
        
    Returns:
    --------
    pd.DataFrame with correlated features
    """
    np.random.seed(42)
    
    if correlation_structure == 'random':
        # Random correlation matrix
        A = np.random.randn(n_features, n_features)
        corr_matrix = np.dot(A, A.T)
        corr_matrix = corr_matrix / np.sqrt(np.diag(corr_matrix))[:, None]
        corr_matrix = corr_matrix / np.sqrt(np.diag(corr_matrix))[None, :]
    
    elif correlation_structure == 'block':
        # Block diagonal correlation
        block_size = n_features // 5
        corr_matrix = np.eye(n_features)
        for i in range(0, n_features, block_size):
            block = np.random.rand(block_size, block_size)
            block = (block + block.T) / 2
            block = block / block.max()
            end_idx = min(i + block_size, n_features)
            corr_matrix[i:end_idx, i:end_idx] = block[:end_idx-i, :end_idx-i]
    
    else:  # hierarchical
        # Hierarchical correlation
        corr_matrix = np.eye(n_features)
        for i in range(n_features):
            for j in range(i+1, n_features):
                corr = 0.9 ** abs(i - j)
                corr_matrix[i, j] = corr
                corr_matrix[j, i] = corr
    
    # Generate data from multivariate normal
    mean = np.zeros(n_features)
    data = np.random.multivariate_normal(mean, corr_matrix, n_samples)
    
    columns = [f'feature_{i+1}' for i in range(n_features)]
    return pd.DataFrame(data, columns=columns)

