import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from scipy.stats import linregress
import io
import base64

# Set page configuration
st.set_page_config(
    page_title="Sea Level Predictor",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_data():
    """Load the EPA sea level data"""
    try:
        df = pd.read_csv('epa-sea-level.csv')
        return df
    except FileNotFoundError:
        st.error("Data file 'epa-sea-level.csv' not found. Please ensure the file is in the same directory as the application.")
        return None

def perform_regression_analysis(df):
    """Perform linear regression analysis on the data"""
    # Full dataset regression (1880-2023)
    slope_full, intercept_full, r_value_full, p_value_full, std_err_full = linregress(
        df['Year'], df['CSIRO Adjusted Sea Level']
    )
    
    # Recent data regression (2000-2023)
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )
    
    return {
        'full': {
            'slope': slope_full,
            'intercept': intercept_full,
            'r_value': r_value_full,
            'p_value': p_value_full,
            'std_err': std_err_full
        },
        'recent': {
            'slope': slope_recent,
            'intercept': intercept_recent,
            'r_value': r_value_recent,
            'p_value': p_value_recent,
            'std_err': std_err_recent
        }
    }

def create_matplotlib_plot(df, regression_stats):
    """Create matplotlib plot with regression lines"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Scatter plot of actual data
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.6, s=30)
    
    # Full dataset regression line (1880-2050)
    years_extended = np.arange(1880, 2051)
    full_line = regression_stats['full']['intercept'] + regression_stats['full']['slope'] * years_extended
    ax.plot(years_extended, full_line, 'r-', label='Fit all data (1880-2050)', linewidth=2)
    
    # Recent data regression line (2000-2050)
    years_recent = np.arange(2000, 2051)
    recent_line = regression_stats['recent']['intercept'] + regression_stats['recent']['slope'] * years_recent
    ax.plot(years_recent, recent_line, 'green', label='Fit since 2000', linewidth=2)
    
    # Formatting
    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('Sea Level (inches)', fontsize=12)
    ax.set_title('Rise in Sea Level', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Highlight prediction years
    ax.axvline(x=2023, color='gray', linestyle='--', alpha=0.7, label='Current Year')
    ax.axvline(x=2050, color='orange', linestyle='--', alpha=0.7, label='Prediction Target')
    ax.legend()
    
    return fig

def create_plotly_plot(df, regression_stats):
    """Create interactive Plotly plot"""
    fig = go.Figure()
    
    # Scatter plot of actual data
    fig.add_trace(go.Scatter(
        x=df['Year'],
        y=df['CSIRO Adjusted Sea Level'],
        mode='markers',
        name='Actual Data',
        marker=dict(size=6, opacity=0.7),
        hovertemplate='Year: %{x}<br>Sea Level: %{y:.2f} inches<extra></extra>'
    ))
    
    # Full dataset regression line
    years_extended = np.arange(1880, 2051)
    full_line = regression_stats['full']['intercept'] + regression_stats['full']['slope'] * years_extended
    fig.add_trace(go.Scatter(
        x=years_extended,
        y=full_line,
        mode='lines',
        name='Fit all data (1880-2050)',
        line=dict(color='red', width=2),
        hovertemplate='Year: %{x}<br>Predicted Sea Level: %{y:.2f} inches<extra></extra>'
    ))
    
    # Recent data regression line
    years_recent = np.arange(2000, 2051)
    recent_line = regression_stats['recent']['intercept'] + regression_stats['recent']['slope'] * years_recent
    fig.add_trace(go.Scatter(
        x=years_recent,
        y=recent_line,
        mode='lines',
        name='Fit since 2000',
        line=dict(color='green', width=2),
        hovertemplate='Year: %{x}<br>Predicted Sea Level: %{y:.2f} inches<extra></extra>'
    ))
    
    # Add vertical lines for reference
    fig.add_vline(x=2023, line_dash="dash", line_color="gray", 
                  annotation_text="Current Year", annotation_position="top")
    fig.add_vline(x=2050, line_dash="dash", line_color="orange", 
                  annotation_text="Prediction Target", annotation_position="top")
    
    # Update layout
    fig.update_layout(
        title='Rise in Sea Level',
        xaxis_title='Year',
        yaxis_title='Sea Level (inches)',
        hovermode='closest',
        height=600
    )
    
    return fig

def calculate_predictions(regression_stats):
    """Calculate predictions for 2050"""
    full_prediction = regression_stats['full']['intercept'] + regression_stats['full']['slope'] * 2050
    recent_prediction = regression_stats['recent']['intercept'] + regression_stats['recent']['slope'] * 2050
    
    return {
        'full_data_2050': full_prediction,
        'recent_data_2050': recent_prediction
    }

def get_download_link(fig, filename):
    """Generate download link for matplotlib figure"""
    img_buffer = io.BytesIO()
    fig.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
    img_buffer.seek(0)
    img_data = base64.b64encode(img_buffer.read()).decode()
    return f'<a href="data:image/png;base64,{img_data}" download="{filename}">Download Chart as PNG</a>'

def main():
    st.title("🌊 Sea Level Rise Predictor")
    st.markdown("### Analyzing Global Sea Level Changes and Predicting Future Trends Through 2050")
    
    # Load data
    df = load_data()
    if df is None:
        return
    
    # Sidebar for controls
    st.sidebar.header("Analysis Options")
    
    chart_type = st.sidebar.selectbox(
        "Choose Chart Type",
        ["Interactive (Plotly)", "Static (Matplotlib)"],
        help="Interactive charts allow zooming and hovering for details"
    )
    
    show_statistics = st.sidebar.checkbox("Show Regression Statistics", value=True)
    show_raw_data = st.sidebar.checkbox("Show Raw Data", value=False)
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📊 Data Overview")
        st.write(f"**Dataset Range:** {df['Year'].min()} - {df['Year'].max()}")
        st.write(f"**Total Records:** {len(df)}")
        st.write(f"**Sea Level Range:** {df['CSIRO Adjusted Sea Level'].min():.2f} to {df['CSIRO Adjusted Sea Level'].max():.2f} inches")
    
    with col2:
        st.subheader("📈 Key Metrics")
        latest_year = df['Year'].max()
        latest_level = df[df['Year'] == latest_year]['CSIRO Adjusted Sea Level'].values[0]
        st.metric("Latest Year", str(latest_year))
        st.metric("Current Sea Level", f"{latest_level:.2f} inches")
    
    # Perform regression analysis
    with st.spinner("Performing regression analysis..."):
        regression_stats = perform_regression_analysis(df)
    
    # Calculate predictions
    predictions = calculate_predictions(regression_stats)
    
    # Display predictions prominently
    st.subheader("🎯 2050 Predictions")
    pred_col1, pred_col2 = st.columns(2)
    
    with pred_col1:
        st.metric(
            "Using All Data (1880-2023)",
            f"{predictions['full_data_2050']:.2f} inches",
            delta=f"{predictions['full_data_2050'] - latest_level:.2f} from current"
        )
    
    with pred_col2:
        st.metric(
            "Using Recent Data (2000-2023)",
            f"{predictions['recent_data_2050']:.2f} inches",
            delta=f"{predictions['recent_data_2050'] - latest_level:.2f} from current"
        )
    
    # Create and display chart
    st.subheader("📊 Sea Level Analysis and Predictions")
    
    if chart_type == "Interactive (Plotly)":
        plotly_fig = create_plotly_plot(df, regression_stats)
        st.plotly_chart(plotly_fig, use_container_width=True)
    else:
        matplotlib_fig = create_matplotlib_plot(df, regression_stats)
        st.pyplot(matplotlib_fig)
        
        # Download link for matplotlib
        download_link = get_download_link(matplotlib_fig, "sea_level_analysis.png")
        st.markdown(download_link, unsafe_allow_html=True)
    
    # Regression statistics
    if show_statistics:
        st.subheader("📈 Regression Statistics")
        
        stats_col1, stats_col2 = st.columns(2)
        
        with stats_col1:
            st.write("**Full Dataset Analysis (1880-2023)**")
            st.write(f"- Slope: {regression_stats['full']['slope']:.4f} inches/year")
            st.write(f"- R-squared: {regression_stats['full']['r_value']**2:.4f}")
            st.write(f"- P-value: {regression_stats['full']['p_value']:.2e}")
            
        with stats_col2:
            st.write("**Recent Data Analysis (2000-2023)**")
            st.write(f"- Slope: {regression_stats['recent']['slope']:.4f} inches/year")
            st.write(f"- R-squared: {regression_stats['recent']['r_value']**2:.4f}")
            st.write(f"- P-value: {regression_stats['recent']['p_value']:.2e}")
    
    # Raw data display
    if show_raw_data:
        st.subheader("📋 Raw Data")
        st.dataframe(df, use_container_width=True)
        
        # Data export
        csv = df.to_csv(index=False)
        st.download_button(
            label="Download Raw Data as CSV",
            data=csv,
            file_name="epa_sea_level_data.csv",
            mime="text/csv"
        )
    
    # Insights and interpretation
    st.subheader("🔍 Key Insights")
    
    full_annual_rise = regression_stats['full']['slope']
    recent_annual_rise = regression_stats['recent']['slope']
    
    st.write(f"**Historical Trend (1880-2023):** Sea level has been rising at an average rate of {full_annual_rise:.3f} inches per year.")
    st.write(f"**Recent Trend (2000-2023):** The rate has accelerated to {recent_annual_rise:.3f} inches per year since 2000.")
    
    if recent_annual_rise > full_annual_rise:
        st.warning("⚠️ **Acceleration Detected:** The rate of sea level rise has increased significantly in recent decades.")
    
    difference = predictions['recent_data_2050'] - predictions['full_data_2050']
    if predictions['full_data_2050'] < latest_level:
        st.info("📈 **Important Note:** The historical trend prediction appears lower than current levels because the long-term average (1880-2023) includes many decades of much slower sea level rise. This demonstrates why the recent acceleration is concerning.")
    
    if abs(difference) > 1:
        st.info(f"📊 **Prediction Variance:** There's a {abs(difference):.1f} inch difference between the two prediction models, highlighting the dramatic impact of recent acceleration on future projections.")

if __name__ == "__main__":
    main()
