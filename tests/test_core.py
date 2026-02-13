"""
Unit tests for core portfolio analysis functions.
Run with: pytest tests/test_core.py -v --cov=src
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime

from src.utils.functional_helpers import (
    compose, pipe, safe_divide, filter_dict, map_dict, flatten_list, group_by
)
from src.data_processing.portfolio_metrics import (
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_volatility,
    calculate_sharpe_ratio,
    calculate_max_drawdown,
    calculate_portfolio_value,
    calculate_total_return,
    calculate_annualized_return
)
from src.data_processing.data_fetcher import (
    _generate_mock_data,
    fetch_stock_data,
    generate_benchmark_data
)
from src.analysis.portfolio_analysis import (
    analyze_portfolio,
    _calculate_performance_metrics
)


# ===== Tests for functional_helpers.py =====

def test_compose():
    """Test function composition."""
    add_one = lambda x: x + 1
    double = lambda x: x * 2
    composed = compose(double, add_one)
    
    assert composed(3) == 8  # (3 + 1) * 2


def test_pipe():
    """Test function piping."""
    add_one = lambda x: x + 1
    double = lambda x: x * 2
    piped = pipe(add_one, double)
    
    assert piped(3) == 8  # (3 + 1) * 2


def test_safe_divide():
    """Test safe division with zero handling."""
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0, default=0.0) == 0.0
    assert safe_divide(10, 0, default=-1.0) == -1.0


def test_filter_dict():
    """Test dictionary filtering."""
    data = {'a': 1, 'b': 2, 'c': 3}
    result = filter_dict(lambda k, v: v > 1, data)
    
    assert result == {'b': 2, 'c': 3}


def test_map_dict():
    """Test dictionary mapping."""
    data = {'a': 1, 'b': 2, 'c': 3}
    result = map_dict(lambda x: x * 2, data)
    
    assert result == {'a': 2, 'b': 4, 'c': 6}


def test_flatten_list():
    """Test list flattening."""
    nested = [[1, 2], [3, 4], [5]]
    result = flatten_list(nested)
    
    assert result == [1, 2, 3, 4, 5]


def test_group_by():
    """Test grouping by key function."""
    items = [1, 2, 3, 4, 5, 6]
    result = group_by(lambda x: x % 2, items)
    
    assert result == {1: [1, 3, 5], 0: [2, 4, 6]}


# ===== Tests for portfolio_metrics.py =====

def test_calculate_daily_returns():
    """Test daily returns calculation."""
    prices = pd.Series([100, 102, 101, 105])
    returns = calculate_daily_returns(prices)
    
    assert len(returns) == 4
    assert returns.iloc[0] == 0.0  # First return is 0
    assert abs(returns.iloc[1] - 0.02) < 0.001  # 2% gain


def test_calculate_daily_returns_empty():
    """Test daily returns with empty series."""
    prices = pd.Series(dtype=float)
    returns = calculate_daily_returns(prices)
    
    assert returns.empty


def test_calculate_cumulative_returns():
    """Test cumulative returns calculation."""
    daily_returns = pd.Series([0.01, 0.02, -0.01])
    cum_returns = calculate_cumulative_returns(daily_returns)
    
    assert len(cum_returns) == 3
    assert cum_returns.iloc[-1] > 0  # Overall positive return


def test_calculate_volatility():
    """Test volatility calculation."""
    np.random.seed(42)
    returns = pd.Series(np.random.normal(0.001, 0.02, 100))
    
    vol = calculate_volatility(returns, annualize=False)
    assert vol > 0
    
    vol_annual = calculate_volatility(returns, annualize=True)
    assert vol_annual > vol  # Annualized should be larger


def test_calculate_volatility_edge_cases():
    """Test volatility with edge cases."""
    # Empty series
    assert calculate_volatility(pd.Series(dtype=float)) == 0.0
    
    # Single value
    assert calculate_volatility(pd.Series([0.01])) == 0.0


def test_calculate_sharpe_ratio():
    """Test Sharpe ratio calculation."""
    # Positive returns should give positive Sharpe
    returns = pd.Series([0.001] * 100)
    sharpe = calculate_sharpe_ratio(returns, risk_free_rate=0.0)
    
    assert sharpe > 0


def test_calculate_sharpe_ratio_edge_cases():
    """Test Sharpe ratio with edge cases."""
    # Empty series
    assert calculate_sharpe_ratio(pd.Series(dtype=float)) == 0.0
    
    # Single value
    assert calculate_sharpe_ratio(pd.Series([0.01])) == 0.0


def test_calculate_max_drawdown():
    """Test maximum drawdown calculation."""
    # Create series with known drawdown
    cum_returns = pd.Series([0.1, 0.2, 0.05, 0.15])
    mdd = calculate_max_drawdown(cum_returns)
    
    assert mdd < 0  # Drawdown should be negative
    assert mdd >= -1  # Cannot be less than -100%


def test_calculate_max_drawdown_no_drawdown():
    """Test max drawdown with constantly increasing returns."""
    cum_returns = pd.Series([0.0, 0.1, 0.2, 0.3])
    mdd = calculate_max_drawdown(cum_returns)
    
    assert mdd == 0.0


def test_calculate_portfolio_value():
    """Test portfolio value calculation."""
    dates = pd.date_range('2023-01-01', periods=3)
    stock_data = {
        'AAPL': pd.DataFrame({'Close': [100, 110, 105]}, index=dates),
        'GOOGL': pd.DataFrame({'Close': [200, 210, 215]}, index=dates)
    }
    holdings = {'AAPL': 10, 'GOOGL': 5}
    
    portfolio_value = calculate_portfolio_value(stock_data, holdings)
    
    assert len(portfolio_value) == 3
    assert portfolio_value.iloc[0] == 2000  # 10*100 + 5*200


def test_calculate_portfolio_value_empty():
    """Test portfolio value with empty inputs."""
    result = calculate_portfolio_value({}, {})
    assert result.empty


def test_calculate_total_return():
    """Test total return calculation."""
    values = pd.Series([1000, 1100, 1200])
    total_return = calculate_total_return(values)
    
    assert abs(total_return - 0.2) < 0.001  # 20% gain


def test_calculate_total_return_edge_cases():
    """Test total return with edge cases."""
    # Empty series
    assert calculate_total_return(pd.Series(dtype=float)) == 0.0
    
    # Single value
    assert calculate_total_return(pd.Series([1000])) == 0.0


def test_calculate_annualized_return():
    """Test annualized return calculation."""
    # 10% return over 365 days should be ~10% annualized
    ann_return = calculate_annualized_return(0.1, 365)
    
    assert 0.09 < ann_return < 0.11


def test_calculate_annualized_return_edge_cases():
    """Test annualized return with edge cases."""
    assert calculate_annualized_return(0.1, 0) == 0.0
    assert calculate_annualized_return(0.1, -10) == 0.0


# ===== Tests for data_fetcher.py =====

def test_generate_mock_data():
    """Test mock data generation."""
    df = _generate_mock_data('AAPL', '2023-01-01', '2023-01-31')
    
    assert not df.empty
    assert 'Close' in df.columns
    assert len(df) > 0


def test_fetch_stock_data_mock():
    """Test fetching stock data with mock mode."""
    df = fetch_stock_data('AAPL', '2023-01-01', '2023-01-31', use_mock=True)
    
    assert not df.empty
    assert 'Close' in df.columns


def test_generate_benchmark_data():
    """Test benchmark data generation."""
    df = generate_benchmark_data('2023-01-01', '2023-01-31', initial_value=100.0)
    
    assert not df.empty
    assert df['Close'].iloc[0] == 100.0


# ===== Tests for portfolio_analysis.py =====

def test_analyze_portfolio():
    """Test complete portfolio analysis."""
    portfolio = {
        'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'},
        'GOOGL': {'shares': 5, 'purchase_date': '2023-01-01'}
    }
    
    results = analyze_portfolio(
        portfolio,
        '2023-01-01',
        '2023-12-31',
        use_mock=True
    )
    
    assert 'portfolio_value' in results
    assert 'daily_returns' in results
    assert 'cumulative_returns' in results
    assert 'metrics' in results
    assert 'stock_data' in results
    
    # Check metrics
    metrics = results['metrics']
    assert 'total_return' in metrics
    assert 'volatility' in metrics
    assert 'sharpe_ratio' in metrics
    assert 'max_drawdown' in metrics


def test_analyze_portfolio_empty():
    """Test portfolio analysis with empty portfolio."""
    with pytest.raises(ValueError):
        analyze_portfolio({}, '2023-01-01', '2023-12-31', use_mock=True)


def test_calculate_performance_metrics():
    """Test performance metrics calculation."""
    dates = pd.date_range('2023-01-01', periods=100)
    np.random.seed(42)
    
    values = pd.Series(1000 * (1 + np.cumsum(np.random.normal(0.001, 0.02, 100))), index=dates)
    daily_returns = calculate_daily_returns(values)
    cumulative_returns = calculate_cumulative_returns(daily_returns)
    
    metrics = _calculate_performance_metrics(values, daily_returns, cumulative_returns)
    
    assert 'total_return' in metrics
    assert 'annualized_return' in metrics
    assert 'volatility' in metrics
    assert 'sharpe_ratio' in metrics
    assert 'max_drawdown' in metrics
    assert 'num_days' in metrics
    
    assert metrics['num_days'] == 100


# ===== Integration Tests =====

def test_full_analysis_workflow():
    """Test complete analysis workflow from start to finish."""
    # Define portfolio
    portfolio = {
        'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'},
        'MSFT': {'shares': 8, 'purchase_date': '2023-01-01'}
    }
    
    # Run analysis
    results = analyze_portfolio(
        portfolio,
        '2023-01-01',
        '2023-06-30',
        use_mock=True
    )
    
    # Verify results structure
    assert not results['portfolio_value'].empty
    assert not results['daily_returns'].empty
    assert not results['cumulative_returns'].empty
    
    # Verify metrics are reasonable
    metrics = results['metrics']
    assert -1 <= metrics['total_return'] <= 10  # Reasonable return range
    assert 0 <= metrics['volatility'] <= 1  # Reasonable volatility
    assert -5 <= metrics['sharpe_ratio'] <= 5  # Reasonable Sharpe ratio
    assert -1 <= metrics['max_drawdown'] <= 0  # Drawdown is negative


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--cov=src', '--cov-report=term-missing'])