"""
Main portfolio analysis functions combining data fetching and metrics calculation.
Provides high-level analysis functions for portfolio performance evaluation.
"""

import pandas as pd
from typing import Dict, Tuple
from ..data_processing.data_fetcher import (
    fetch_portfolio_data,
    generate_benchmark_data
)
from ..data_processing.portfolio_metrics import (
    calculate_portfolio_value,
    calculate_portfolio_returns,
    calculate_daily_returns,
    calculate_cumulative_returns,
    calculate_volatility,
    calculate_sharpe_ratio,
    calculate_max_drawdown,
    calculate_total_return,
    calculate_annualized_return
)


def analyze_portfolio(
    portfolio: Dict[str, Dict[str, any]],
    start_date: str,
    end_date: str,
    use_mock: bool = False
) -> Dict[str, any]:
    """
    Perform comprehensive portfolio analysis.
    
    Args:
        portfolio: Dictionary with stock holdings
            Format: {'TICKER': {'shares': int, 'purchase_date': 'YYYY-MM-DD'}}
        start_date: Analysis start date
        end_date: Analysis end date
        use_mock: Whether to use mock data
        
    Returns:
        Dict containing:
            - portfolio_value: Series of portfolio values
            - daily_returns: Series of daily returns
            - cumulative_returns: Series of cumulative returns
            - metrics: Dictionary of performance metrics
            - stock_data: Raw stock price data
            
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> results = analyze_portfolio(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> 'metrics' in results
        True
    """
    # Validate inputs
    if not portfolio:
        raise ValueError("Portfolio cannot be empty")
    
    # Extract share counts
    holdings = {ticker: info['shares'] for ticker, info in portfolio.items()}
    
    # Fetch stock data for all portfolio holdings
    print("Fetching stock data...")
    stock_data = fetch_portfolio_data(portfolio, start_date, end_date, use_mock=use_mock)
    
    # Calculate portfolio value over time
    print("Calculating portfolio values...")
    portfolio_value = calculate_portfolio_value(stock_data, holdings)
    
    if portfolio_value.empty:
        raise ValueError("No portfolio data available for the given date range")
    
    # Calculate returns
    daily_returns = calculate_portfolio_returns(portfolio_value)
    cumulative_returns = calculate_cumulative_returns(daily_returns)
    
    # Calculate performance metrics
    metrics = _calculate_performance_metrics(
        portfolio_value,
        daily_returns,
        cumulative_returns
    )
    
    return {
        'portfolio_value': portfolio_value,
        'daily_returns': daily_returns,
        'cumulative_returns': cumulative_returns,
        'metrics': metrics,
        'stock_data': stock_data
    }


def compare_with_benchmark(
    portfolio_results: Dict[str, any],
    start_date: str,
    end_date: str
) -> Dict[str, any]:
    """
    Compare portfolio performance with benchmark (S&P 500 proxy).
    
    Args:
        portfolio_results: Results from analyze_portfolio()
        start_date: Comparison start date
        end_date: Comparison end date
        
    Returns:
        Dict containing benchmark data and comparison metrics
        
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> results = analyze_portfolio(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> comparison = compare_with_benchmark(results, '2023-01-01', '2023-12-31')
        >>> 'benchmark_metrics' in comparison
        True
    """
    # Get initial portfolio value for scaling benchmark
    initial_value = portfolio_results['portfolio_value'].iloc[0]
    
    # Generate benchmark data
    print("Generating benchmark data...")
    benchmark_data = generate_benchmark_data(start_date, end_date, initial_value)
    
    # Calculate benchmark returns and metrics
    benchmark_returns = calculate_daily_returns(benchmark_data['Close'])
    benchmark_cumulative = calculate_cumulative_returns(benchmark_returns)
    
    benchmark_metrics = _calculate_performance_metrics(
        benchmark_data['Close'],
        benchmark_returns,
        benchmark_cumulative
    )
    
    # Calculate relative performance
    portfolio_final_return = portfolio_results['cumulative_returns'].iloc[-1]
    benchmark_final_return = benchmark_cumulative.iloc[-1]
    outperformance = portfolio_final_return - benchmark_final_return
    
    return {
        'benchmark_value': benchmark_data['Close'],
        'benchmark_returns': benchmark_returns,
        'benchmark_cumulative': benchmark_cumulative,
        'benchmark_metrics': benchmark_metrics,
        'outperformance': outperformance
    }


def _calculate_performance_metrics(
    value_series: pd.Series,
    daily_returns: pd.Series,
    cumulative_returns: pd.Series
) -> Dict[str, float]:
    """
    Calculate all performance metrics for a given series.
    
    Args:
        value_series: Series of portfolio/stock values
        daily_returns: Series of daily returns
        cumulative_returns: Series of cumulative returns
        
    Returns:
        Dict: Dictionary of calculated metrics
    """
    num_days = len(value_series)
    total_return = calculate_total_return(value_series)
    
    metrics = {
        'total_return': total_return,
        'annualized_return': calculate_annualized_return(total_return, num_days),
        'volatility': calculate_volatility(daily_returns, annualize=True),
        'sharpe_ratio': calculate_sharpe_ratio(daily_returns),
        'max_drawdown': calculate_max_drawdown(cumulative_returns),
        'num_days': num_days
    }
    
    return metrics


def generate_analysis_report(
    portfolio_results: Dict[str, any],
    benchmark_comparison: Dict[str, any] = None
) -> str:
    """
    Generate a text report summarizing portfolio analysis.
    
    Args:
        portfolio_results: Results from analyze_portfolio()
        benchmark_comparison: Optional results from compare_with_benchmark()
        
    Returns:
        str: Formatted analysis report
        
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> results = analyze_portfolio(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> report = generate_analysis_report(results)
        >>> 'Portfolio Performance' in report
        True
    """
    metrics = portfolio_results['metrics']
    
    report = []
    report.append("=" * 60)
    report.append("PORTFOLIO PERFORMANCE ANALYSIS")
    report.append("=" * 60)
    report.append("")
    
    # Portfolio metrics
    report.append("Portfolio Metrics:")
    report.append("-" * 60)
    report.append(f"Total Return:        {metrics['total_return']:>10.2%}")
    report.append(f"Annualized Return:   {metrics['annualized_return']:>10.2%}")
    report.append(f"Volatility (Annual): {metrics['volatility']:>10.2%}")
    report.append(f"Sharpe Ratio:        {metrics['sharpe_ratio']:>10.2f}")
    report.append(f"Maximum Drawdown:    {metrics['max_drawdown']:>10.2%}")
    report.append(f"Analysis Period:     {metrics['num_days']:>10} days")
    report.append("")
    
    # Benchmark comparison if available
    if benchmark_comparison:
        bench_metrics = benchmark_comparison['benchmark_metrics']
        outperformance = benchmark_comparison['outperformance']
        
        report.append("Benchmark Comparison (S&P 500 Proxy):")
        report.append("-" * 60)
        report.append(f"Benchmark Total Return:      {bench_metrics['total_return']:>10.2%}")
        report.append(f"Benchmark Annualized Return: {bench_metrics['annualized_return']:>10.2%}")
        report.append(f"Benchmark Volatility:        {bench_metrics['volatility']:>10.2%}")
        report.append(f"Benchmark Sharpe Ratio:      {bench_metrics['sharpe_ratio']:>10.2f}")
        report.append(f"Benchmark Max Drawdown:      {bench_metrics['max_drawdown']:>10.2%}")
        report.append("")
        report.append(f"Portfolio Outperformance:    {outperformance:>10.2%}")
        report.append("")
    
    report.append("=" * 60)
    
    return "\n".join(report)


def get_portfolio_summary(
    portfolio: Dict[str, Dict[str, any]],
    portfolio_results: Dict[str, any]
) -> pd.DataFrame:
    """
    Generate a summary DataFrame showing holdings and values.
    
    Args:
        portfolio: Original portfolio dictionary
        portfolio_results: Results from analyze_portfolio()
        
    Returns:
        pd.DataFrame: Summary with ticker, shares, and current value
        
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> results = analyze_portfolio(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> summary = get_portfolio_summary(portfolio, results)
        >>> 'Ticker' in summary.columns
        True
    """
    stock_data = portfolio_results['stock_data']
    
    summary_data = []
    
    for ticker, info in portfolio.items():
        if ticker in stock_data:
            current_price = stock_data[ticker]['Close'].iloc[-1]
            shares = info['shares']
            value = current_price * shares
            
            summary_data.append({
                'Ticker': ticker,
                'Shares': shares,
                'Current Price': current_price,
                'Current Value': value,
                'Purchase Date': info['purchase_date']
            })
    
    df = pd.DataFrame(summary_data)
    
    # Add percentage of portfolio
    if not df.empty:
        total_value = df['Current Value'].sum()
        df['% of Portfolio'] = (df['Current Value'] / total_value * 100).round(2)
    
    return df