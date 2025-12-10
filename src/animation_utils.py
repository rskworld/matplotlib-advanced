"""
Animation Utilities for Advanced Matplotlib Visualizations
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module contains utilities for creating animated visualizations.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from typing import Callable, Optional, Tuple
import pandas as pd


def animate_time_series(data: pd.DataFrame,
                       x_col: str,
                       y_col: str,
                       time_col: Optional[str] = None,
                       interval: int = 100,
                       figsize: Tuple[int, int] = (12, 6)) -> FuncAnimation:
    """
    Create an animated time series plot.
    
    Parameters:
    -----------
    data : pd.DataFrame
        Data with time series
    x_col : str
        X column name
    y_col : str
        Y column name
    time_col : str, optional
        Time column name (if None, uses index)
    interval : int
        Animation interval in milliseconds
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    FuncAnimation object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    if time_col is None:
        time_points = data.index
    else:
        time_points = data[time_col].unique()
    
    # Initialize empty line
    line, = ax.plot([], [], 'b-', linewidth=2, label=y_col)
    ax.set_xlim(data[x_col].min(), data[x_col].max())
    ax.set_ylim(data[y_col].min(), data[y_col].max())
    ax.set_xlabel(x_col, fontsize=14, fontweight='bold')
    ax.set_ylabel(y_col, fontsize=14, fontweight='bold')
    ax.set_title('Animated Time Series', fontsize=16, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend()
    
    def animate(frame):
        current_time = time_points[frame]
        if time_col:
            current_data = data[data[time_col] <= current_time]
        else:
            current_data = data.iloc[:frame+1]
        
        line.set_data(current_data[x_col], current_data[y_col])
        return line,
    
    anim = FuncAnimation(fig, animate, frames=len(time_points),
                       interval=interval, blit=True, repeat=True)
    
    return anim


def animate_scatter_evolution(x_data: np.ndarray,
                              y_data: np.ndarray,
                              n_frames: int = 50,
                              interval: int = 100,
                              figsize: Tuple[int, int] = (10, 8)) -> FuncAnimation:
    """
    Animate scatter plot evolution over time.
    
    Parameters:
    -----------
    x_data : np.ndarray
        X coordinates (2D: [n_points, n_frames])
    y_data : np.ndarray
        Y coordinates (2D: [n_points, n_frames])
    n_frames : int
        Number of animation frames
    interval : int
        Animation interval in milliseconds
    figsize : Tuple
        Figure size
        
    Returns:
    --------
    FuncAnimation object
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Initialize scatter
    scatter = ax.scatter([], [], s=50, alpha=0.6, c='steelblue', edgecolors='black')
    ax.set_xlim(x_data.min(), x_data.max())
    ax.set_ylim(y_data.min(), y_data.max())
    ax.set_xlabel('X', fontsize=14, fontweight='bold')
    ax.set_ylabel('Y', fontsize=14, fontweight='bold')
    ax.set_title('Animated Scatter Plot', fontsize=16, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--')
    
    def animate(frame):
        scatter.set_offsets(np.column_stack([x_data[:, frame], y_data[:, frame]]))
        return scatter,
    
    anim = FuncAnimation(fig, animate, frames=n_frames,
                       interval=interval, blit=True, repeat=True)
    
    return anim


def save_animation(animation: FuncAnimation,
                  filename: str,
                  fps: int = 10,
                  format: str = 'gif') -> None:
    """
    Save animation to file.
    
    Parameters:
    -----------
    animation : FuncAnimation
        Animation object
    filename : str
        Output filename
    fps : int
        Frames per second
    format : str
        Format ('gif', 'mp4')
    """
    import os
    os.makedirs('output', exist_ok=True)
    
    if format == 'gif':
        writer = PillowWriter(fps=fps)
        animation.save(f'output/{filename}.gif', writer=writer)
    elif format == 'mp4':
        writer = animation.to_html5_video()
        # Note: mp4 requires ffmpeg
        print(f"MP4 format requires ffmpeg. Saving as GIF instead.")
        writer = PillowWriter(fps=fps)
        animation.save(f'output/{filename}.gif', writer=writer)
    
    print(f"Animation saved to: output/{filename}.gif")

