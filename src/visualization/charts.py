"""
Visualization functions for portfolio analysis.
Creates charts and saves them to output directory.
"""

import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, Optional, List
from pathlib import Path


def plot_portfolio_performance(
    portfolio_value: pd.Series,
    benchmark_value: Optional[pd.Series] = None,
    save_path: Optional[str] = None,
    title: str = "Portfolio Performance Over Time"
) -> None:
    plt.figure(figsize=(12, 6))
    
    # Plot portfolio
    plt.plot(portfolio_value.index, portfolio_value.values, 
             label='Portfolio', linewidth=2, color='#2E86AB')
    
    # Plot benchmark if provided
    if benchmark_value is not None:
        plt.plot(benchmark_value.index, benchmark_value.values,
                label='S&P 500 (Benchmark)', linewidth=2, 
                color='#A23B72', linestyle='--')
    
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Portfolio Value ($)', fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_cumulative_returns(
    portfolio_returns: pd.Series,
    benchmark_returns: Optional[pd.Series] = None,
    save_path: Optional[str] = None,
    title: str = "Cumulative Returns Comparison"
) -> None:
    """
    Plot cumulative returns for portfolio and benchmark.
    
    Args:
        portfolio_returns: Series of portfolio cumulative returns
        benchmark_returns: Optional benchmark cumulative returns
        save_path: Path to save the plot
        title: Chart title
        
    Example:
        >>> returns = pd.Series([0.01, 0.02, 0.03], index=pd.date_range('2023-01-01', periods=3))
        >>> plot_cumulative_returns(returns, save_path='outputs/returns.png')
    """
    plt.figure(figsize=(12, 6))
    
    # Convert to percentage
    portfolio_pct = portfolio_returns * 100
    
    plt.plot(portfolio_pct.index, portfolio_pct.values,
            label='Portfolio', linewidth=2, color='#2E86AB')
    
    if benchmark_returns is not None:
        benchmark_pct = benchmark_returns * 100
        plt.plot(benchmark_pct.index, benchmark_pct.values,
                label='S&P 500 (Benchmark)', linewidth=2,
                color='#A23B72', linestyle='--')
    
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Cumulative Return (%)', fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    plt.tight_layout()
    
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_drawdown(
    cumulative_returns: pd.Series,
    save_path: Optional[str] = None,
    title: str = "Portfolio Drawdown Over Time"
) -> None:
    """
    Plot drawdown chart showing peak-to-trough declines.
    
    Args:
        cumulative_returns: Series of cumulative returns
        save_path: Path to save the plot
        title: Chart title
        
    Example:
        >>> returns = pd.Series([0.1, 0.05, 0.15], index=pd.date_range('2023-01-01', periods=3))
        >>> plot_drawdown(returns, save_path='outputs/drawdown.png')
    """
    # Calculate drawdown
    wealth_index = 1 + cumulative_returns
    running_max = wealth_index.expanding().max()
    drawdown = (wealth_index - running_max) / running_max * 100
    
    plt.figure(figsize=(12, 6))
    
    plt.fill_between(drawdown.index, drawdown.values, 0,
                     alpha=0.3, color='#E63946', label='Drawdown')
    plt.plot(drawdown.index, drawdown.values, 
            color='#E63946', linewidth=1.5)
    
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Drawdown (%)', fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=10)
    plt.tight_layout()
    
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_returns_distribution(
    daily_returns: pd.Series,
    save_path: Optional[str] = None,
    title: str = "Distribution of Daily Returns"
) -> None:
    """
    Plot histogram of daily returns distribution.
    
    Args:
        daily_returns: Series of daily returns
        save_path: Path to save the plot
        title: Chart title
        
    Example:
        >>> returns = pd.Series([0.01, -0.01, 0.02, -0.005], index=pd.date_range('2023-01-01', periods=4))
        >>> plot_returns_distribution(returns, save_path='outputs/distribution.png')
    """
    returns_pct = daily_returns * 100
    
    plt.figure(figsize=(10, 6))
    
    plt.hist(returns_pct.dropna(), bins=50, alpha=0.7, 
            color='#2E86AB', edgecolor='black')
    
    # Add mean line
    mean_return = returns_pct.mean()
    plt.axvline(mean_return, color='#E63946', linestyle='--', 
               linewidth=2, label=f'Mean: {mean_return:.3f}%')
    
    plt.xlabel('Daily Return (%)', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.title(title, fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def plot_portfolio_allocation(
    portfolio_summary: pd.DataFrame,
    save_path: Optional[str] = None,
    title: str = "Portfolio Allocation"
) -> None:
    """
    Plot pie chart showing portfolio allocation by stock.
    
    Args:
        portfolio_summary: DataFrame with portfolio holdings summary
        save_path: Path to save the plot
        title: Chart title
        
    Example:
        >>> summary = pd.DataFrame({'Ticker': ['AAPL', 'GOOGL'], 'Current Value': [5000, 3000]})
        >>> plot_portfolio_allocation(summary, save_path='outputs/allocation.png')
    """
    if portfolio_summary.empty:
        print("No data to plot")
        return
    
    plt.figure(figsize=(10, 8))
    
    # Create pie chart
    colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#6A994E']
    explode = [0.05] * len(portfolio_summary)
    
    plt.pie(portfolio_summary['Current Value'], 
           labels=portfolio_summary['Ticker'],
           autopct='%1.1f%%',
           startangle=90,
           colors=colors[:len(portfolio_summary)],
           explode=explode)
    
    plt.title(title, fontsize=14, fontweight='bold')
    plt.axis('equal')
    plt.tight_layout()
    
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
    
    plt.close()


def create_all_charts(
    portfolio_results: Dict,
    benchmark_comparison: Optional[Dict] = None,
    portfolio_summary: Optional[pd.DataFrame] = None,
    output_dir: str = "outputs"
) -> List[str]:
    """
    Create all analysis charts and save to output directory.
    
    Args:
        portfolio_results: Results from analyze_portfolio()
        benchmark_comparison: Optional benchmark comparison results
        portfolio_summary: Optional portfolio summary DataFrame
        output_dir: Directory to save charts
        
    Returns:
        List[str]: List of saved file paths
        
    Example:
        >>> portfolio = {'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}}
        >>> from src.analysis.portfolio_analysis import analyze_portfolio
        >>> results = analyze_portfolio(portfolio, '2023-01-01', '2023-12-31', use_mock=True)
        >>> files = create_all_charts(results, output_dir='outputs')
        >>> len(files) > 0
        True
    """
    saved_files = []
    
    # Create output directory
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Portfolio performance chart
    benchmark_value = None
    if benchmark_comparison:
        benchmark_value = benchmark_comparison['benchmark_value']
    
    path1 = f"{output_dir}/portfolio_performance.png"
    plot_portfolio_performance(
        portfolio_results['portfolio_value'],
        benchmark_value,
        save_path=path1
    )
    saved_files.append(path1)
    
    # Cumulative returns chart
    benchmark_cumulative = None
    if benchmark_comparison:
        benchmark_cumulative = benchmark_comparison['benchmark_cumulative']
    
    path2 = f"{output_dir}/cumulative_returns.png"
    plot_cumulative_returns(
        portfolio_results['cumulative_returns'],
        benchmark_cumulative,
        save_path=path2
    )
    saved_files.append(path2)
    
    # Drawdown chart
    path3 = f"{output_dir}/drawdown.png"
    plot_drawdown(
        portfolio_results['cumulative_returns'],
        save_path=path3
    )
    saved_files.append(path3)
    
    # Returns distribution
    path4 = f"{output_dir}/returns_distribution.png"
    plot_returns_distribution(
        portfolio_results['daily_returns'],
        save_path=path4
    )
    saved_files.append(path4)
    
    # Portfolio allocation (if summary provided)
    if portfolio_summary is not None and not portfolio_summary.empty:
        path5 = f"{output_dir}/portfolio_allocation.png"
        plot_portfolio_allocation(
            portfolio_summary,
            save_path=path5
        )
        saved_files.append(path5)
    
    print(f"\nAll charts saved to {output_dir}/")
    return saved_files