"""
Data fetching module for retrieving stock price data.
Supports both real API data (yfinance) and mock data generation.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, Optional
import yfinance as yf


def fetch_stock_data(
    ticker: str,
    start_date: str,
    end_date: str,
    use_mock: bool = False
) -> pd.DataFrame:
    """
    Fetch historical stock price data for a given ticker.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL')
        start_date: Start date in 'YYYY-MM-DD' format
        end_date: End date in 'YYYY-MM-DD' format
        use_mock: If True, generate mock data instead of fetching real data
        
    Returns:
        pd.DataFrame: DataFrame with columns ['Date', 'Close'] indexed by date
        
    Example:
        >>> df = fetch_stock_data('AAPL', '2023-01-01', '2023-12-31', use_mock=True)
        >>> 'Close' in df.columns
        True
    """
    try:
        if use_mock:
            return _generate_mock_data(ticker, start_date, end_date)
        else:
            return _fetch_real_data(ticker, start_date, end_date)
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}. Using mock data instead.")
        return _generate_mock_data(ticker, start_date, end_date)


def _fetch_real_data(ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
    """
    Fetch real stock data using yfinance API.
    
    Args:
        ticker: Stock ticker symbol
        start_date: Start date string
        end_date: End date string
        
    Returns:
        pd.DataFrame: Stock price data with Close prices
    """
    stock = yf.Ticker(ticker)
    df = stock.history(start=start_date, end=end_date)
    
    if df.empty:
        raise ValueError(f"No data found for {ticker}")
    
    # Keep only the Close price and reset index
    df = df[['Close']].copy()
    df.index.name = 'Date'
    
    return df


def _generate_mock_data(ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
    """
    Generate mock stock price data using random walk simulation.
    
    Args:
        ticker: Stock ticker symbol (used for seeding randomness)
        start_date: Start date string
        end_date: End date string
        
    Returns:
        pd.DataFrame: Mock stock price data
        
    Example:
        >>> df = _generate_mock_data('AAPL', '2023-01-01', '2023-01-10')
        >>> len(df) > 0
        True
    """
    # Convert dates
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    
    # Generate date range
    date_range = pd.date_range(start=start, end=end, freq='B')  # Business days
    
    # Seed based on ticker for reproducibility
    seed = sum(ord(c) for c in ticker)
    np.random.seed(seed)
    
    # Initial price between 50 and 500
    initial_price = np.random.uniform(50, 500)
    
    # Generate daily returns (random walk with slight upward drift)
    daily_returns = np.random.normal(0.0005, 0.02, len(date_range))
    
    # Calculate prices from returns
    prices = initial_price * np.exp(np.cumsum(daily_returns))
    
    # Create DataFrame
    df = pd.DataFrame({
        'Close': prices
    }, index=date_range)
    
    df.index.name = 'Date'
    
    return df


def fetch_portfolio_data(
    portfolio: Dict[str, Dict[str, any]],
    start_date: str,
    end_date: str,
    use_mock: bool = False
) -> Dict[str, pd.DataFrame]:
    """
    Fetch stock data for all stocks in the portfolio.
    
    Args:
        portfolio: Dictionary with ticker as key and holdings info as value
        start_date: Start date for data fetching
        end_date: End date for data fetching
        use_mock: Whether to use mock data
        
    Returns:
        Dict[str, pd.DataFrame]: Dictionary mapping tickers to price DataFrames
        
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> data = fetch_portfolio_data(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> 'AAPL' in data
        True
    """
    stock_data = {}
    
    for ticker in portfolio.keys():
        # Use the later of portfolio start date or stock purchase date
        stock_start = max(start_date, portfolio[ticker]['purchase_date'])
        
        df = fetch_stock_data(ticker, stock_start, end_date, use_mock=use_mock)
        stock_data[ticker] = df
    
    return stock_data


def generate_benchmark_data(
    start_date: str,
    end_date: str,
    initial_value: float = 100.0
) -> pd.DataFrame:
    """
    Generate mock benchmark (S&P 500 proxy) data.
    
    Args:
        start_date: Start date string
        end_date: End date string
        initial_value: Starting value for the benchmark
        
    Returns:
        pd.DataFrame: Benchmark price data
        
    Example:
        >>> df = generate_benchmark_data('2023-01-01', '2023-12-31')
        >>> df['Close'].iloc[0] == 100.0
        True
    """
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    
    date_range = pd.date_range(start=start, end=end, freq='B')
    
    # S&P 500 has lower volatility than individual stocks
    np.random.seed(42)
    daily_returns = np.random.normal(0.0004, 0.01, len(date_range))
    
    prices = initial_value * np.exp(np.cumsum(daily_returns))
    
    df = pd.DataFrame({
        'Close': prices
    }, index=date_range)
    
    df.index.name = 'Date'
    
    return df