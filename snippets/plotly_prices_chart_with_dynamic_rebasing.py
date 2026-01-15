"""
Interactive Price Chart with Dynamic Rebasing

Creates an interactive Plotly chart that displays price data with the ability
to dynamically rebase values to 100 for different time periods (1M, 3M, YTD, All).
This is useful for comparing relative performance across different time windows.

Features:
    - Interactive time period buttons (1M, 3M, YTD, CTD/All)
    - Automatic rebasing to 100 at the start of each period
    - Synthetic data generation for demonstration

Usage:
    python plotly_prices_chart_with_dynamic_rebasing.py
"""

import pandas as pd
import numpy as np
import plotly.graph_objs as go
from datetime import datetime
from pathlib import Path


def generate_sample_data(periods: int = 580, seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic price data for demonstration.

    Args:
        periods: Number of days of data to generate
        seed: Random seed for reproducibility

    Returns:
        DataFrame with 'Date' and 'Price' columns
    """
    np.random.seed(seed)
    dates = pd.date_range(end=pd.Timestamp.now().normalize(), periods=periods, freq='D')
    prices = np.random.rand(periods).cumsum() + 100
    return pd.DataFrame({'Date': dates, 'Price': prices})


def rebase_to_100(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rebase price series to start at 100.

    Args:
        df: DataFrame with 'Price' column

    Returns:
        DataFrame with additional 'Rebased_Price' column
    """
    df = df.copy()
    if not df.empty:
        df['Rebased_Price'] = (df['Price'] / df['Price'].iloc[0]) * 100
    else:
        df['Rebased_Price'] = np.nan
    return df


def filter_by_period(df: pd.DataFrame, period: str) -> pd.DataFrame:
    """
    Filter data to a specific time period.

    Args:
        df: DataFrame with 'Date' column
        period: One of '1m', '3m', 'ytd', or 'ctd' (complete to date)

    Returns:
        Filtered DataFrame
    """
    end_date = df.Date.iloc[-1]

    period_offsets = {
        '1m': pd.DateOffset(months=1),
        '3m': pd.DateOffset(months=3),
    }

    if period == 'ytd':
        start_date = datetime(end_date.year, 1, 1)
    elif period == 'ctd':
        return df
    else:
        start_date = end_date - period_offsets.get(period, pd.DateOffset(0))

    return df[df['Date'] >= start_date]


def create_rebased_chart(df: pd.DataFrame, output_path: str | None = None) -> go.Figure:
    """
    Create an interactive chart with period-based rebasing buttons.

    Args:
        df: DataFrame with 'Date' and 'Price' columns
        output_path: Optional path to save HTML output

    Returns:
        Plotly Figure object
    """
    df_rebased = rebase_to_100(df)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_rebased['Date'],
        y=df_rebased['Rebased_Price'],
        mode='lines',
        name='Price',
        line=dict(color='#2E86AB', width=2)
    ))

    # Create button configurations for each period
    buttons = []
    for label, period in [('1M', '1m'), ('3M', '3m'), ('YTD', 'ytd'), ('All', 'ctd')]:
        filtered = rebase_to_100(filter_by_period(df, period))
        buttons.append(dict(
            label=label,
            method="update",
            args=[{
                "x": [filtered['Date']],
                "y": [filtered['Rebased_Price']]
            }]
        ))

    fig.update_layout(
        updatemenus=[dict(
            type="buttons",
            direction="left",
            buttons=buttons,
            showactive=True,
            active=3,
            x=0.99,
            xanchor="right",
            y=1.05,
            yanchor="bottom"
        )],
        title="Price Performance (Rebased to 100)",
        xaxis_title="Date",
        yaxis_title="Rebased Price",
        template="plotly_white",
        hovermode="x unified"
    )

    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        fig.write_html(output_path)
        print(f"Chart saved to: {output_path}")

    return fig


if __name__ == "__main__":
    # Generate sample data and create chart
    df = generate_sample_data()
    fig = create_rebased_chart(df, output_path='output/price_chart.html')
    fig.show()
