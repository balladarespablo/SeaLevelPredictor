import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

def sea_level_predictor():
    """
    Analyze sea level data and create predictions through 2050.
    This is the original function adapted for use in the Streamlit app.
    """
    # Load data
    df = pd.read_csv('epa-sea-level.csv')
    
    # Create figure
    plt.figure(figsize=(12, 8))
    
    # Scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.6)
    
    # Linear regression 1 (all data)
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = np.arange(1880, 2051)
    plt.plot(years_extended, intercept + slope * years_extended, 'r', label='Fit all data')
    
    # Linear regression 2 (from 2000)
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = np.arange(2000, 2051)
    plt.plot(years_recent, intercept_recent + slope_recent * years_recent, 'green', label='Fit since 2000')
    
    # Chart configuration
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid(True)
    
    # Predict sea level in 2050
    sea_level_2050_full = intercept + slope * 2050
    sea_level_2050_recent = intercept_recent + slope_recent * 2050
    
    print(f"Predicted sea level in 2050 (all data): {sea_level_2050_full:.2f} inches")
    print(f"Predicted sea level in 2050 (since 2000): {sea_level_2050_recent:.2f} inches")
    
    plt.savefig('sea_level_rise.png')
    plt.show()
    
    return {
        'full_data_prediction': sea_level_2050_full,
        'recent_data_prediction': sea_level_2050_recent,
        'full_slope': slope,
        'recent_slope': slope_recent,
        'full_r_squared': r_value**2,
        'recent_r_squared': linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])[2]**2
    }

# Execute if run directly
if __name__ == "__main__":
    results = sea_level_predictor()
    print("Analysis complete!")
    print(f"Results: {results}")
