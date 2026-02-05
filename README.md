# Trader Performance vs Market Sentiment Analysis

**Primetrade.ai Data Science Intern Assignment - Round 0**

## 📋 Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear/Greed Index) and trader behavior/performance on Hyperliquid. The analysis uncovers patterns that inform smarter trading strategies.

## 🎯 Objectives

- **Part A**: Data preparation and feature engineering
- **Part B**: Comprehensive analysis of sentiment impact on trader performance
- **Part C**: Actionable strategy recommendations
- **Bonus**: Predictive modeling, clustering, and interactive dashboard

## 📁 Project Structure

```
primetrade/
├── analysis.ipynb              # Main analysis notebook
├── dashboard.py                 # Streamlit dashboard (bonus)
├── README.md                    # This file
├── SUMMARY.md                   # Detailed write-up and findings
├── fear_greed_index.csv         # Bitcoin Fear/Greed Index data
├── historical_data.csv         # Hyperliquid trader transaction data
└── requirements.txt            # Python dependencies
```

## 🚀 Setup & Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation Steps

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   
   # On Windows:
   .venv\Scripts\activate
   
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn scipy streamlit
   ```

## 📊 Running the Analysis

### Main Analysis Notebook

1. **Open the notebook**:
   ```bash
   jupyter notebook analysis.ipynb
   ```
   Or use VS Code, JupyterLab, or any Jupyter-compatible IDE.

2. **Run all cells** sequentially:
   - The notebook is organized into sections (Part A, B, C, Bonus)
   - Each cell builds on previous results
   - Charts and visualizations are saved automatically

3. **Expected outputs**:
   - Console output with statistics and summaries
   - Saved PNG charts: `performance_by_sentiment.png`, `behavior_by_sentiment.png`, `segments_by_sentiment.png`, `clustering_analysis.png`

### Interactive Dashboard (Bonus)

Run the Streamlit dashboard:
```bash
streamlit run dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

## 📈 Key Metrics Created

- **Daily PnL per trader**: Aggregated profit/loss by account and date
- **Win rate**: Percentage of profitable trades
- **Trade frequency**: Number of trades per day
- **Long/short ratio**: Proportion of long positions
- **Average trade size**: Mean position size in USD
- **Drawdown proxy**: Maximum peak-to-trough decline
- **Leverage distribution**: Position size relative to average

## 🔍 Analysis Sections

### Part A: Data Preparation
- Data loading and validation
- Missing value and duplicate detection
- Timestamp conversion and alignment
- Feature engineering

### Part B: Analysis
1. **Performance Comparison**: Fear vs Greed days
2. **Behavioral Changes**: How traders adapt to sentiment
3. **Segmentation**: High/Low leverage, Frequent/Infrequent, Consistent/Inconsistent traders

### Part C: Actionable Strategies
1. **Dynamic Leverage Management**: Adjust leverage based on sentiment
2. **Trade Frequency Optimization**: Optimize trading frequency by segment

### Bonus Features
- **Predictive Model**: Next-day profitability prediction
- **Clustering**: Trader behavioral archetypes
- **Dashboard**: Interactive exploration tool

## 📝 Deliverables

✅ **Notebook** (`analysis.ipynb`): Complete analysis with all required sections  
✅ **README** (`README.md`): Setup and usage instructions  
✅ **Summary** (`SUMMARY.md`): Detailed findings and recommendations  
✅ **Charts**: High-quality visualizations saved as PNG files  
✅ **Dashboard** (`dashboard.py`): Interactive Streamlit app (bonus)

## 🛠️ Dependencies

- `pandas`: Data manipulation
- `numpy`: Numerical computations
- `matplotlib`: Plotting
- `seaborn`: Statistical visualizations
- `scikit-learn`: Machine learning models
- `scipy`: Statistical tests
- `streamlit`: Interactive dashboard (bonus)

## 📊 Data Sources

1. **Bitcoin Fear/Greed Index**: Daily sentiment classification
   - Columns: `timestamp`, `value`, `classification`, `date`
   
2. **Hyperliquid Historical Data**: Trader transaction records
   - Columns: `Account`, `Coin`, `Execution Price`, `Size Tokens`, `Size USD`, `Side`, `Timestamp`, `Closed PnL`, etc.

## 🔬 Methodology

1. **Data Merging**: Aligned datasets on daily level using date matching
2. **Feature Engineering**: Created trader-level metrics aggregated daily
3. **Statistical Analysis**: T-tests, descriptive statistics, segment comparisons
4. **Visualization**: Box plots, bar charts, scatter plots for pattern identification
5. **Machine Learning**: Random Forest classifier for profitability prediction
6. **Clustering**: K-means for trader archetype identification

## 📌 Key Findings

See `SUMMARY.md` for detailed insights and recommendations.

## 👤 Author

Data Science Intern Candidate - Primetrade.ai

## 📅 Submission Date

[Date of submission]

## 📄 License

This project is part of a technical assessment for Primetrade.ai.

