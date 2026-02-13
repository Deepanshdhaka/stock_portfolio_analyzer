"""
Pure functions for calculating portfolio financial metrics.
All functions are stateless and have no side effects.
"""

import numpy as np
import pandas as pd
from typing import List, Dict
from ..utils.functional_helpers import safe_divide


def calculate_daily_returns(prices: pd.Series) -> pd.Series:
    """
    Calculate daily percentage returns from price series.
    
    Args:
        prices: Series of stock prices
        
    Returns:
        pd.Series: Daily returns (percentage change)
        
    Example:
        >>> prices = pd.Series([100, 102, 101, 105])
        >>> returns = calculate_daily_returns(prices)
        >>> len(returns) == len(prices)
        True
    """
    if prices.empty:
        return pd.Series(dtype=float)
    
    return prices.pct_change().fillna(0.0)


def calculate_cumulative_returns(daily_returns: pd.Series) -> pd.Series:
    """
    Calculate cumulative returns from daily returns.
    
    Args:
        daily_returns: Series of daily returns
        
    Returns:
        pd.Series: Cumulative returns
        
    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01])
        >>> cum_returns = calculate_cumulative_returns(returns)
        >>> len(cum_returns) == len(returns)
        True
    """
    if daily_returns.empty:
        return pd.Series(dtype=float)
    
    return (1 + daily_returns).cumprod() - 1


def calculate_volatility(daily_returns: pd.Series, annualize: bool = True) -> float:
    """
    Calculate volatility (standard deviation) of returns.
    
    Args:
        daily_returns: Series of daily returns
        annualize: If True, annualize the volatility (multiply by sqrt(252))
        
    Returns:
        float: Volatility measure
        
    Example:
        >>> returns = pd.Series([0.01, 0.02, -0.01, 0.005])
        >>> vol = calculate_volatility(returns, annualize=False)
        >>> vol > 0
        True
    """
    if daily_returns.empty or len(daily_returns) < 2:
        return 0.0
    
    volatility = daily_returns.std()
    
    if annualize:
        # Annualize using 252 trading days per year
        volatility *= np.sqrt(252)
    
    return volatility


def calculate_sharpe_ratio(
    daily_returns: pd.Series,
    risk_free_rate: float = 0.02
) -> float:
    """
    Calculate Sharpe ratio (risk-adjusted return).
    
    Args:
        daily_returns: Series of daily returns
        risk_free_rate: Annual risk-free rate (default 2%)
        
    Returns:
        float: Sharpe ratio
        
    Example:
        >>> returns = pd.Series([0.001] * 100)
        >>> sharpe = calculate_sharpe_ratio(returns)
        >>> isinstance(sharpe, float)
        True
    """
    if daily_returns.empty or len(daily_returns) < 2:
        return 0.0
    
    # Convert annual risk-free rate to daily
    daily_risk_free = risk_free_rate / 252
    
    # Calculate excess returns
    excess_returns = daily_returns - daily_risk_free
    
    # Calculate mean and std of excess returns
    mean_excess = excess_returns.mean()
    std_excess = excess_returns.std()
    
    # Annualize Sharpe ratio
    sharpe = safe_divide(mean_excess, std_excess, default=0.0) * np.sqrt(252)
    
    return sharpe


def calculate_max_drawdown(cumulative_returns: pd.Series) -> float:
    """
    Calculate maximum drawdown (largest peak-to-trough decline).
    
    Args:
        cumulative_returns: Series of cumulative returns
        
    Returns:
        float: Maximum drawdown as a negative percentage
        
    Example:
        >>> cum_returns = pd.Series([0.1, 0.2, 0.05, 0.15])
        >>> mdd = calculate_max_drawdown(cum_returns)
        >>> mdd <= 0
        True
    """
    if cumulative_returns.empty:
        return 0.0
    
    # Convert cumulative returns to wealth index
    wealth_index = 1 + cumulative_returns
    
    # Calculate running maximum
    running_max = wealth_index.expanding().max()
    
    # Calculate drawdown from peak
    drawdown = (wealth_index - running_max) / running_max
    
    # Return maximum drawdown (most negative value)
    return drawdown.min()


def calculate_portfolio_value(
    stock_data: Dict[str, pd.DataFrame],
    holdings: Dict[str, int]
) -> pd.Series:
    """
    Calculate total portfolio value over time.
    
    Args:
        stock_data: Dictionary mapping tickers to price DataFrames
        holdings: Dictionary mapping tickers to number of shares
        
    Returns:
        pd.Series: Portfolio value over time
        
    Example:
        >>> data = {'AAPL': pd.DataFrame({'Close': [100, 110]}, index=pd.date_range('2023-01-01', periods=2))}
        >>> holdings = {'AAPL': 10}
        >>> values = calculate_portfolio_value(data, holdings)
        >>> len(values) > 0
        True
    """
    if not stock_data or not holdings:
        return pd.Series(dtype=float)
    
    # Get all unique dates across all stocks
    all_dates = pd.DatetimeIndex([])
    for df in stock_data.values():
        all_dates = all_dates.union(df.index)
    
    # Calculate value for each stock
    portfolio_values = pd.DataFrame(index=all_dates)
    
    for ticker, shares in holdings.items():
        if ticker in stock_data:
            # Forward fill prices for days when market is closed
            stock_prices = stock_data[ticker]['Close'].reindex(all_dates, method='ffill')
            portfolio_values[ticker] = stock_prices * shares
    
    # Sum across all stocks to get total portfolio value
    total_value = portfolio_values.sum(axis=1)
    
    return total_value


def calculate_portfolio_returns(portfolio_value: pd.Series) -> pd.Series:
    """
    Calculate portfolio returns from portfolio value series.
    
    Args:
        portfolio_value: Series of portfolio values over time
        
    Returns:
        pd.Series: Portfolio returns
        
    Example:
        >>> values = pd.Series([1000, 1020, 1010], index=pd.date_range('2023-01-01', periods=3))
        >>> returns = calculate_portfolio_returns(values)
        >>> len(returns) == len(values)
        True
    """
    return calculate_daily_returns(portfolio_value)


def calculate_total_return(portfolio_value: pd.Series) -> float:
    """
    Calculate total return from start to end of period.
    
    Args:
        portfolio_value: Series of portfolio values
        
    Returns:
        float: Total return as a percentage
        
    Example:
        >>> values = pd.Series([1000, 1100, 1200])
        >>> total_ret = calculate_total_return(values)
        >>> total_ret == 0.2  # 20% gain
        True
    """
    if portfolio_value.empty or len(portfolio_value) < 2:
        return 0.0
    
    initial_value = portfolio_value.iloc[0]
    final_value = portfolio_value.iloc[-1]
    
    return safe_divide(final_value - initial_value, initial_value, default=0.0)


def calculate_annualized_return(total_return: float, num_days: int) -> float:
    """
    Convert total return to annualized return.
    
    Args:
        total_return: Total return over the period
        num_days: Number of days in the period
        
    Returns:
        float: Annualized return
        
    Example:
        >>> ann_return = calculate_annualized_return(0.1, 365)
        >>> 0.09 < ann_return < 0.11
        True
    """
    if num_days <= 0:
        return 0.0
    
    years = num_days / 365.0
    
    if years == 0:
        return 0.0
    
    # Annualized return: (1 + total_return)^(1/years) - 1
    annualized = (1 + total_return) ** (1 / years) - 1
    
    return annualized