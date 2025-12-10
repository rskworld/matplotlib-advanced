"""
Test script to verify all imports work correctly
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test all module imports"""
    print("Testing imports...")
    
    try:
        from plot_utils import (
            set_publication_style,
            create_custom_colormap,
            add_statistical_annotation,
            save_figure,
            create_subplot_grid
        )
        print("✓ plot_utils imported successfully")
    except Exception as e:
        print(f"✗ plot_utils import failed: {e}")
        return False
    
    try:
        from data_generator import (
            generate_normal_data,
            generate_correlation_data,
            generate_time_series_data,
            generate_categorical_data,
            generate_3d_data,
            generate_large_time_series,
            generate_large_correlation_matrix
        )
        print("✓ data_generator imported successfully")
    except Exception as e:
        print(f"✗ data_generator import failed: {e}")
        return False
    
    try:
        from big_data_utils import (
            downsample_data,
            aggregate_large_dataframe,
            hexbin_data,
            create_2d_histogram,
            streaming_aggregate,
            generate_large_dataset,
            optimize_for_visualization
        )
        print("✓ big_data_utils imported successfully")
    except Exception as e:
        print(f"✗ big_data_utils import failed: {e}")
        return False
    
    try:
        from advanced_plots import (
            create_heatmap,
            create_violin_plot,
            create_ridge_plot,
            create_waterfall_chart,
            create_sankey_diagram,
            create_radar_chart
        )
        print("✓ advanced_plots imported successfully")
    except Exception as e:
        print(f"✗ advanced_plots import failed: {e}")
        return False
    
    try:
        from animation_utils import (
            animate_time_series,
            animate_scatter_evolution,
            save_animation
        )
        print("✓ animation_utils imported successfully")
    except Exception as e:
        print(f"✗ animation_utils import failed: {e}")
        return False
    
    print("\nAll imports successful! ✓")
    return True

def test_basic_functionality():
    """Test basic functionality"""
    print("\nTesting basic functionality...")
    
    try:
        import numpy as np
        from data_generator import generate_normal_data
        from plot_utils import set_publication_style
        
        # Test data generation
        data = generate_normal_data(n=100, mean=50, std=10)
        assert len(data) == 100, "Data generation failed"
        print("✓ Data generation works")
        
        # Test style setting
        set_publication_style()
        print("✓ Style setting works")
        
        # Test downsampling
        from big_data_utils import downsample_data
        downsampled = downsample_data(data, target_size=50)
        assert len(downsampled) == 50, "Downsampling failed"
        print("✓ Downsampling works")
        
        print("\nAll functionality tests passed! ✓")
        return True
    except Exception as e:
        print(f"✗ Functionality test failed: {e}")
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("Advanced Matplotlib Visualizations - Test Suite")
    print("=" * 50)
    
    success = True
    success &= test_imports()
    success &= test_basic_functionality()
    
    print("\n" + "=" * 50)
    if success:
        print("All tests passed! ✓")
        sys.exit(0)
    else:
        print("Some tests failed! ✗")
        sys.exit(1)

