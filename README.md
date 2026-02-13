# 📈 Stock Portfolio Analyzer

A clean, functional Python application for analyzing stock portfolio performance with comprehensive financial metrics and beautiful visualizations.

---

## 🎯 What Does This Do?

This tool helps you:
- ✅ Analyze your stock portfolio's performance over time
- ✅ Calculate important financial metrics (returns, volatility, Sharpe ratio, drawdown)
- ✅ Compare your portfolio against the S&P 500 benchmark
- ✅ Generate professional charts and reports
- ✅ Use real stock data or mock data for testing

---

## 📁 Project Structure

```
stock_portfolio_analyzer/
├── src/
│   ├── utils/
│   │   └── functional_helpers.py      # Pure utility functions
│   ├── data_processing/
│   │   ├── data_fetcher.py            # Fetch stock price data
│   │   └── portfolio_metrics.py       # Calculate financial metrics
│   ├── analysis/
│   │   └── portfolio_analysis.py      # Main analysis engine
│   └── visualization/
│       └── charts.py                  # Generate charts
├── tests/
│   └── test_core.py                   # Unit tests (70%+ coverage)
├── data/                              # Data files (empty initially)
├── outputs/                           # Generated charts go here
├── main.py                            # Run this to start analysis
├── requirements.txt                   # Python dependencies
└── README.md                          # This file
```

---

## 🚀 Quick Start

### 1️⃣ Install Python

Make sure you have **Python 3.8+** installed:
```bash
python --version
```

### 2️⃣ Create Project Folders

```bash
# Create main project directory
mkdir stock_portfolio_analyzer
cd stock_portfolio_analyzer

# Create subdirectories
mkdir -p src/utils src/data_processing src/analysis src/visualization
mkdir -p tests data outputs

# Create __init__.py files for Python packages
touch src/__init__.py
touch src/utils/__init__.py
touch src/data_processing/__init__.py
touch src/analysis/__init__.py
touch src/visualization/__init__.py
```

### 3️⃣ Add Project Files

Copy all the provided Python files into their respective directories according to the project structure above.

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `numpy` - Numerical computations
- `pandas` - Data manipulation
- `matplotlib` - Charting and visualization
- `yfinance` - Fetch real stock data from Yahoo Finance
- `pytest` - Unit testing
- `pytest-cov` - Test coverage reporting

### 5️⃣ Create main.py

Create `main.py` in the root directory:

```python
from src.analysis.portfolio_analysis import (
    analyze_portfolio, compare_with_benchmark,
    generate_analysis_report, get_portfolio_summary
)
from src.visualization.charts import create_all_charts


def main():
    print("=" * 60)
    print("STOCK PORTFOLIO ANALYZER")
    print("=" * 60)
    
    # Define your portfolio
    portfolio = {
        'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'},
        'GOOGL': {'shares': 5, 'purchase_date': '2023-01-01'},
        'MSFT': {'shares': 8, 'purchase_date': '2023-01-01'}
    }
    
    # Analysis settings
    start_date = '2023-01-01'
    end_date = '2023-12-31'
    use_mock = True  # Set False for real data
    
    # Run analysis
    print("\n📊 Analyzing portfolio...")
    results = analyze_portfolio(portfolio, start_date, end_date, use_mock)
    
    print("📈 Comparing with benchmark...")
    benchmark = compare_with_benchmark(results, start_date, end_date)
    
    print("📄 Generating report...\n")
    report = generate_analysis_report(results, benchmark)
    print(report)
    
    summary = get_portfolio_summary(portfolio, results)
    print("\n📋 Portfolio Holdings:")
    print(summary.to_string(index=False))
    
    print("\n🎨 Creating visualizations...")
    create_all_charts(results, benchmark, summary, 'outputs')
    
    print("\n✅ Analysis complete! Check 'outputs/' folder for charts.\n")


if __name__ == '__main__':
    main()
```

### 6️⃣ Run the Analysis

```bash
python main.py
```

---

## 📊 Example Output

### Console Report

```
============================================================
PORTFOLIO PERFORMANCE ANALYSIS
============================================================

Portfolio Metrics:
------------------------------------------------------------
Total Return:             23.45%
Annualized Return:        24.12%
Volatility (Annual):      18.34%
Sharpe Ratio:              1.15
Maximum Drawdown:         -8.23%
Analysis Period:           252 days

Benchmark Comparison (S&P 500 Proxy):
------------------------------------------------------------
Benchmark Total Return:        18.76%
Benchmark Annualized Return:   19.23%
Benchmark Volatility:          12.45%
Benchmark Sharpe Ratio:         1.35
Benchmark Max Drawdown:        -6.12%

Portfolio Outperformance:       4.69%

============================================================
```

### Generated Charts

Five professional charts are saved to `outputs/`:

1. **portfolio_performance.png** - Portfolio value vs benchmark over time
2. **cumulative_returns.png** - Cumulative returns comparison
3. **drawdown.png** - Portfolio drawdown visualization
4. **returns_distribution.png** - Daily returns histogram
5. **portfolio_allocation.png** - Portfolio allocation pie chart

---

## 🎓 How to Use

### Analyze Your Own Portfolio

Edit `main.py` and change the portfolio dictionary:

```python
portfolio = {
    'AAPL': {'shares': 15, 'purchase_date': '2022-06-01'},
    'TSLA': {'shares': 5, 'purchase_date': '2022-08-15'},
    'NVDA': {'shares': 10, 'purchase_date': '2022-09-01'},
    'AMZN': {'shares': 7, 'purchase_date': '2022-07-10'},
}

start_date = '2022-06-01'
end_date = '2024-02-10'
use_mock = False  # Use real Yahoo Finance data
```

### Use Real Stock Data

Simply set `use_mock = False` in `main.py`. The application will fetch real historical prices from Yahoo Finance.

### Use Mock Data for Testing

Set `use_mock = True`. The application generates realistic simulated stock prices using random walk models.

---

## 🧮 Financial Metrics Explained

| Metric | What It Means | Good Range |
|--------|---------------|------------|
| **Total Return** | Overall gain/loss from start to end | > 0% |
| **Annualized Return** | Average yearly return | 7-15% |
| **Volatility** | Risk level (standard deviation) | 10-20% |
| **Sharpe Ratio** | Risk-adjusted return | > 1.0 |
| **Maximum Drawdown** | Worst peak-to-trough decline | > -20% |

### Sharpe Ratio Interpretation
- **< 1.0** - Poor risk-adjusted returns
- **1.0 - 2.0** - Good risk-adjusted returns
- **> 2.0** - Excellent risk-adjusted returns

### Volatility Interpretation
- **< 15%** - Low risk
- **15% - 25%** - Moderate risk
- **> 25%** - High risk

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/test_core.py -v

# Run with coverage report
pytest tests/test_core.py -v --cov=src --cov-report=term-missing

# Run specific test
pytest tests/test_core.py::test_analyze_portfolio -v
```

**Expected Coverage:** ~70% or higher

---

## 🛠️ Troubleshooting

### Problem: "Module not found" error

**Solution:**
```bash
# Make sure you're in the project root
cd stock_portfolio_analyzer

# Run with module flag
python -m main
```

### Problem: yfinance can't fetch data

**Solution:**
```python
# Use mock data instead
use_mock = True
```

### Problem: Import errors

**Solution:**
```bash
# Add to Python path (Linux/Mac)
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Windows
set PYTHONPATH=%PYTHONPATH%;%CD%
```

### Problem: No charts appearing

**Solution:** Charts are automatically saved to `outputs/` folder, not displayed on screen.

---

## 📚 Code Examples

### Basic Usage

```python
from src.analysis.portfolio_analysis import analyze_portfolio

portfolio = {
    'AAPL': {'shares': 10, 'purchase_date': '2023-01-01'}
}

results = analyze_portfolio(
    portfolio,
    start_date='2023-01-01',
    end_date='2023-12-31',
    use_mock=True
)

print(f"Total Return: {results['metrics']['total_return']:.2%}")
print(f"Sharpe Ratio: {results['metrics']['sharpe_ratio']:.2f}")
```

### Custom Analysis

```python
from src.data_processing.portfolio_metrics import (
    calculate_daily_returns,
    calculate_sharpe_ratio
)
import pandas as pd

# Your price data
prices = pd.Series([100, 102, 101, 105, 107])

# Calculate metrics
returns = calculate_daily_returns(prices)
sharpe = calculate_sharpe_ratio(returns)

print(f"Sharpe Ratio: {sharpe:.2f}")
```

### Create Single Chart

```python
from src.visualization.charts import plot_portfolio_performance

plot_portfolio_performance(
    portfolio_value=results['portfolio_value'],
    benchmark_value=benchmark['benchmark_value'],
    save_path='outputs/my_chart.png'
)
```

---

## 🎯 Project Features

### ✨ Functional Programming
- Pure functions without side effects
- Immutable data structures
- Function composition and piping
- No classes, clean functional style

### 📊 Comprehensive Metrics
- Daily and cumulative returns
- Annualized performance
- Risk-adjusted returns (Sharpe ratio)
- Volatility analysis
- Maximum drawdown calculation

### 📈 Professional Visualizations
- Time series charts
- Drawdown plots
- Return distributions
- Portfolio allocation
- Benchmark comparisons

### 🧪 Well-Tested
- 70%+ test coverage
- Unit tests for all core functions
- Edge case handling
- Pytest framework

### 🎨 Clean Code
- Type hints on all functions
- Comprehensive docstrings
- Clear variable names
- Step-by-step comments

---

## 📖 Key Concepts

### What is a Portfolio?

A collection of stocks you own:
```python
{
    'TICKER': {
        'shares': 10,              # Number of shares owned
        'purchase_date': '2023-01-01'  # When you bought them
    }
}
```

### What is the Sharpe Ratio?

A measure of risk-adjusted return. It tells you if your returns are due to smart investing or just taking big risks.

**Formula:** (Portfolio Return - Risk-Free Rate) / Portfolio Volatility

### What is Maximum Drawdown?

The largest drop from a peak to a trough in your portfolio value. Shows the worst loss you would have experienced.

---

## 🤝 Contributing

This is an educational project following functional programming principles:

**Code Style Guidelines:**
- ❌ No classes
- ✅ Pure functions only
- ✅ Type hints required
- ✅ Comprehensive docstrings
- ✅ Simple and beginner-friendly

---

## 📄 License

This project is open-source and available for educational purposes.

---

## 📞 Support

If you encounter issues:

1. Check the Troubleshooting section above
2. Verify all files are in correct directories
3. Ensure all dependencies are installed
4. Try using mock data first (`use_mock=True`)

---

## 🎓 Learning Resources

**To understand the code better:**
- Python functional programming
- Pandas for data analysis
- Financial metrics and ratios
- Portfolio theory basics

**Recommended reading:**
- Yahoo Finance for stock data
- Investopedia for financial terms
- Python documentation for pandas and numpy

---

## ✅ Quick Checklist

Before running:
- [ ] Python 3.8+ installed
- [ ] All folders created
- [ ] All Python files in place
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `main.py` created in root directory
- [ ] Portfolio defined in `main.py`

To run:
```bash
python main.py
```

Check results:
- [ ] Console shows analysis report
- [ ] `outputs/` folder contains 5 PNG charts
- [ ] No error messages

---

## 🎉 You're Ready!

Start analyzing your stock portfolio and making data-driven investment decisions!

**Happy Investing! 📈💰**