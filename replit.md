# Sea Level Predictor

## Overview

This is a data science application that analyzes and predicts sea level changes using EPA sea level data from 1880 to present. The application performs linear regression analysis on historical sea level measurements to make predictions through 2050. Built with Streamlit for interactive visualization, the app provides both statistical analysis and visual representations of sea level trends, comparing predictions based on full historical data versus recent data (2000 onwards).

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit-based web application with interactive dashboard
- **Visualization**: Dual plotting system using both Matplotlib and Plotly for different visualization needs
- **Layout**: Wide layout configuration with expandable sidebar for controls and parameters
- **User Interface**: Real-time data exploration with interactive charts and statistical summaries

### Data Processing Architecture
- **Data Source**: CSV-based data loading from EPA sea level measurements ('epa-sea-level.csv')
- **Statistical Analysis**: Scipy-based linear regression with dual analysis approach:
  - Full dataset regression (1880-2023) for long-term trends
  - Recent dataset regression (2000-2023) for contemporary acceleration patterns
- **Prediction Engine**: Extrapolation-based forecasting extending trends to 2050

### Core Components
- **Data Layer**: Pandas DataFrame operations for data manipulation and filtering
- **Analysis Layer**: Statistical regression analysis with confidence intervals and error metrics
- **Visualization Layer**: Multi-library approach combining Matplotlib for static plots and Plotly for interactive visualizations
- **Export Functionality**: PNG export capabilities for generated visualizations

### Design Patterns
- **Modular Functions**: Separated concerns with dedicated functions for data loading, regression analysis, and visualization
- **Error Handling**: Graceful degradation with user-friendly error messages for missing data files
- **Dual Analysis Approach**: Comparative analysis strategy showing both historical and recent trend predictions to highlight potential acceleration in sea level rise

## External Dependencies

### Python Libraries
- **streamlit**: Web application framework for interactive dashboard
- **pandas**: Data manipulation and analysis
- **matplotlib**: Static plotting and chart generation
- **plotly**: Interactive plotting with express and graph objects modules
- **scipy**: Statistical analysis, specifically linear regression from scipy.stats
- **numpy**: Numerical computing and array operations

### Data Dependencies
- **EPA Sea Level Dataset**: CSV file containing historical sea level measurements with CSIRO adjusted values
- **File System**: Local file storage for data persistence and image export functionality

### Visualization Dependencies
- **Base64 Encoding**: For image handling and export functionality
- **IO Operations**: For in-memory file operations and data streaming