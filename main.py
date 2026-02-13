# File: main.py

"""
Main script to run the Stock Portfolio Analyzer.
Run this file to analyze your portfolio and generate reports.
"""

from src.analysis.portfolio_analysis import (
    analyze_portfolio,
    compare_with_benchmark,
    generate_analysis_report,
    get_portfolio_summary
)
from src.visualization.charts import create_all_charts


def main():
    """Main execution function."""
    
    print("=" * 60)
    print("STOCK PORTFOLIO ANALYZER")
    print("=" * 60)
    print()
    
    # Define your portfolio
    # Format: 'TICKER': {'shares': number_of_shares, 'purchase_date': 'YYYY-MM-DD'}
    portfolio = {
        'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'},
        'GOOGL': {'shares': 5, 'purchase_date': '2023-01-01'},
        'MSFT': {'shares': 8, 'purchase_date': '2023-01-01'}
    }
    
    # Analysis parameters
    start_date = '2023-01-01'
    end_date = '2023-12-31'
    use_mock_data = True  # Set to False to use real stock data
    
    print(f"Portfolio: {list(portfolio.keys())}")
    print(f"Analysis Period: {start_date} to {end_date}")
    print(f"Using {'Mock' if use_mock_data else 'Real'} Data")
    print()
    
    # Step 1: Analyze portfolio
    print("Step 1: Analyzing portfolio...")
    results = analyze_portfolio(
        portfolio=portfolio,
        start_date=start_date,
        end_date=end_date,
        use_mock=use_mock_data
    )
    print("✓ Portfolio analysis completed")
    print()
    
    # Step 2: Compare with benchmark
    print("Step 2: Comparing with benchmark...")
    benchmark = compare_with_benchmark(
        results,
        start_date=start_date,
        end_date=end_date
    )
    print("✓ Benchmark comparison completed")
    print()
    
    # Step 3: Generate report
    print("Step 3: Generating analysis report...")
    report = generate_analysis_report(results, benchmark)
    print(report)
    print()
    
    # Step 4: Get portfolio summary
    print("Step 4: Creating portfolio summary...")
    summary = get_portfolio_summary(portfolio, results)
    print("\nPortfolio Holdings Summary:")
    print(summary.to_string(index=False))
    print()
    
    # Step 5: Create visualizations
    print("Step 5: Creating visualizations...")
    saved_files = create_all_charts(
        results,
        benchmark_comparison=benchmark,
        portfolio_summary=summary,
        output_dir='outputs'
    )
    print()
    
    # Summary
    print("=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\n📊 Generated {len(saved_files)} charts in 'outputs/' directory:")
    for file in saved_files:
        print(f"  - {file}")
    print("\n✅ All analysis completed successfully!")
    print()


if __name__ == '__main__':
    main()