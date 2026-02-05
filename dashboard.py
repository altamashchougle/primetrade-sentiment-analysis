"""
Streamlit Dashboard for Trader Performance vs Market Sentiment Analysis
Primetrade.ai Data Science Intern Assignment
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Trader Sentiment Analysis", layout="wide")

st.title("📊 Trader Performance vs Market Sentiment Dashboard")
st.markdown("**Primetrade.ai Data Science Intern Assignment**")

# Load and process data
@st.cache_data
def load_and_process_data():
    """Load and process the raw data files"""
    try:
        # Load datasets
        df_sentiment = pd.read_csv('fear_greed_index.csv')
        df_trades = pd.read_csv('historical_data.csv')
        
        # Convert timestamps
        df_sentiment['Date'] = pd.to_datetime(df_sentiment['date'])
        df_sentiment = df_sentiment.rename(columns={'classification': 'Classification'})
        
        if pd.api.types.is_numeric_dtype(df_trades['Timestamp']):
            df_trades['datetime'] = pd.to_datetime(df_trades['Timestamp'], unit='ms')
        else:
            df_trades['datetime'] = pd.to_datetime(df_trades['Timestamp'])
        
        df_trades['Date'] = df_trades['datetime'].dt.normalize()
        
        # Merge datasets
        df_merged = pd.merge(df_trades, df_sentiment[['Date', 'Classification', 'value']], 
                           on='Date', how='inner')
        
        # Convert numeric columns
        numeric_cols = ['Closed PnL', 'Execution Price', 'Size Tokens', 'Size USD', 'Start Position', 'Fee']
        for col in numeric_cols:
            if col in df_merged.columns:
                df_merged[col] = pd.to_numeric(df_merged[col], errors='coerce')
        
        # Clean data
        df_merged = df_merged.dropna(subset=['Closed PnL', 'Classification', 'Account', 'Date'])
        df_merged['Sentiment'] = df_merged['Classification'].replace({
            'Extreme Fear': 'Fear',
            'Extreme Greed': 'Greed'
        })
        
        # Create daily metrics
        df_merged['Side'] = df_merged['Side'].str.upper().str.strip()
        
        daily_stats = df_merged.groupby(['Date', 'Account', 'Sentiment']).agg({
            'Closed PnL': ['sum', 'mean', 'std', 'count'],
            'Size USD': 'mean',
            'Side': lambda x: (x == 'BUY').sum() / x.count() if x.count() > 0 else 0,
            'Execution Price': 'mean',
            'Fee': 'sum'
        }).reset_index()
        
        daily_stats.columns = ['Date', 'Account', 'Sentiment', 'daily_pnl', 'avg_pnl_per_trade', 
                              'pnl_std', 'trade_count', 'avg_trade_size_usd', 'long_ratio', 
                              'avg_price', 'total_fees']
        
        # Calculate win rate
        def calc_win_rate(group):
            wins = (group > 0).sum()
            total = group.count()
            return wins / total if total > 0 else 0
        
        win_rates = df_merged.groupby(['Date', 'Account'])['Closed PnL'].apply(calc_win_rate).reset_index()
        win_rates.columns = ['Date', 'Account', 'win_rate']
        
        daily_stats = pd.merge(daily_stats, win_rates, on=['Date', 'Account'], how='left')
        
        # Calculate drawdown
        daily_stats = daily_stats.sort_values(['Account', 'Date'])
        daily_stats['cumulative_pnl'] = daily_stats.groupby('Account')['daily_pnl'].cumsum()
        daily_stats['running_max'] = daily_stats.groupby('Account')['cumulative_pnl'].cummax()
        daily_stats['drawdown'] = daily_stats['cumulative_pnl'] - daily_stats['running_max']
        
        # Leverage proxy
        daily_stats['leverage_proxy'] = daily_stats['avg_trade_size_usd'] / daily_stats.groupby('Account')['avg_trade_size_usd'].transform('mean')
        
        # Create segments
        median_leverage = daily_stats['leverage_proxy'].median()
        daily_stats['leverage_segment'] = np.where(
            daily_stats['leverage_proxy'] > median_leverage, 
            'High Leverage', 
            'Low Leverage'
        )
        
        median_trades = daily_stats['trade_count'].median()
        daily_stats['frequency_segment'] = np.where(
            daily_stats['trade_count'] > median_trades,
            'Frequent',
            'Infrequent'
        )
        
        trader_consistency = daily_stats.groupby('Account').agg({
            'daily_pnl': ['mean', 'std']
        }).reset_index()
        trader_consistency.columns = ['Account', 'mean_pnl', 'std_pnl']
        trader_consistency['cv'] = trader_consistency['std_pnl'] / (trader_consistency['mean_pnl'].abs() + 1)
        trader_consistency['consistency_segment'] = np.where(
            trader_consistency['cv'] < trader_consistency['cv'].median(),
            'Consistent',
            'Inconsistent'
        )
        
        daily_stats = pd.merge(daily_stats, trader_consistency[['Account', 'consistency_segment']], 
                               on='Account', how='left')
        
        return daily_stats, df_merged
    
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return None, None

# Load data
daily_stats, df_merged = load_and_process_data()

if daily_stats is not None:
    # Sidebar filters
    st.sidebar.header("Filters")
    sentiment_filter = st.sidebar.multiselect(
        "Select Sentiment",
        options=sorted(daily_stats['Sentiment'].unique()),
        default=sorted(daily_stats['Sentiment'].unique())
    )
    
    segment_type = st.sidebar.selectbox(
        "Segment Type",
        options=["All", "Leverage", "Frequency", "Consistency"]
    )
    
    # Filter data
    filtered_data = daily_stats[daily_stats['Sentiment'].isin(sentiment_filter)]
    
    # Main content
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🎯 Performance", "👥 Segments", "📊 Charts"])
    
    with tab1:
        st.header("Data Overview")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Traders", f"{daily_stats['Account'].nunique():,}")
        with col2:
            st.metric("Total Trades", f"{daily_stats['trade_count'].sum():,.0f}")
        with col3:
            date_range = f"{daily_stats['Date'].min().strftime('%Y-%m-%d')} to {daily_stats['Date'].max().strftime('%Y-%m-%d')}"
            st.metric("Date Range", date_range)
        with col4:
            avg_pnl = daily_stats['daily_pnl'].mean()
            st.metric("Avg Daily PnL", f"${avg_pnl:,.2f}")
        
        st.subheader("Sentiment Distribution")
        sentiment_counts = daily_stats['Sentiment'].value_counts()
        st.bar_chart(sentiment_counts)
    
    with tab2:
        st.header("Performance Analysis")
        
        # Performance comparison table
        st.subheader("Performance Metrics by Sentiment")
        performance_summary = filtered_data.groupby('Sentiment').agg({
            'daily_pnl': ['mean', 'median', 'std', 'count'],
            'win_rate': ['mean', 'median'],
            'drawdown': ['mean', 'min'],
            'trade_count': 'mean'
        }).round(2)
        st.dataframe(performance_summary, use_container_width=True)
        
        # Visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("PnL Distribution by Sentiment")
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.boxplot(data=filtered_data, x='Sentiment', y='daily_pnl', ax=ax, showfliers=False)
            ax.set_title('Daily PnL Distribution by Sentiment', fontweight='bold')
            ax.set_ylabel('Daily PnL (USD)')
            ax.axhline(y=0, color='r', linestyle='--', alpha=0.5)
            st.pyplot(fig)
            plt.close()
        
        with col2:
            st.subheader("Win Rate by Sentiment")
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(data=filtered_data, x='Sentiment', y='win_rate', ax=ax, estimator=np.mean, ci=95)
            ax.set_title('Average Win Rate by Sentiment', fontweight='bold')
            ax.set_ylabel('Win Rate')
            ax.set_ylim([0, 1])
            st.pyplot(fig)
            plt.close()
        
        # Statistical test
        if len(sentiment_filter) >= 2:
            st.subheader("Statistical Test")
            fear_pnl = filtered_data[filtered_data['Sentiment'] == 'Fear']['daily_pnl'] if 'Fear' in sentiment_filter else pd.Series()
            greed_pnl = filtered_data[filtered_data['Sentiment'] == 'Greed']['daily_pnl'] if 'Greed' in sentiment_filter else pd.Series()
            
            if len(fear_pnl) > 0 and len(greed_pnl) > 0:
                t_stat, p_value = stats.ttest_ind(fear_pnl, greed_pnl)
                st.write(f"**T-test (Fear vs Greed):**")
                st.write(f"- T-statistic: {t_stat:.4f}")
                st.write(f"- P-value: {p_value:.4f}")
                st.write(f"- Significant difference: {'Yes' if p_value < 0.05 else 'No'} (α=0.05)")
    
    with tab3:
        st.header("Trader Segmentation")
        
        if segment_type != "All":
            segment_col = {
                "Leverage": "leverage_segment",
                "Frequency": "frequency_segment",
                "Consistency": "consistency_segment"
            }[segment_type]
            
            st.subheader(f"{segment_type} Segment Analysis")
            
            # Segment performance table
            segment_perf = filtered_data.groupby(['Sentiment', segment_col]).agg({
                'daily_pnl': 'mean',
                'win_rate': 'mean',
                'trade_count': 'mean'
            }).round(2)
            st.dataframe(segment_perf, use_container_width=True)
            
            # Visualizations
            col1, col2 = st.columns(2)
            
            with col1:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.barplot(data=filtered_data, x='Sentiment', y='daily_pnl', 
                           hue=segment_col, ax=ax, estimator=np.mean, ci=95)
                ax.set_title(f'PnL by Sentiment: {segment_type} Segments', fontweight='bold')
                ax.set_ylabel('Average Daily PnL')
                ax.axhline(y=0, color='r', linestyle='--', alpha=0.5)
                st.pyplot(fig)
                plt.close()
            
            with col2:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.barplot(data=filtered_data, x='Sentiment', y='win_rate', 
                           hue=segment_col, ax=ax, estimator=np.mean, ci=95)
                ax.set_title(f'Win Rate by Sentiment: {segment_type} Segments', fontweight='bold')
                ax.set_ylabel('Win Rate')
                st.pyplot(fig)
                plt.close()
        else:
            st.subheader("All Segments Overview")
            
            # Leverage segments
            st.write("**Leverage Segments**")
            lev_perf = filtered_data.groupby(['Sentiment', 'leverage_segment']).agg({
                'daily_pnl': 'mean',
                'win_rate': 'mean'
            }).round(2)
            st.dataframe(lev_perf, use_container_width=True)
            
            # Frequency segments
            st.write("**Frequency Segments**")
            freq_perf = filtered_data.groupby(['Sentiment', 'frequency_segment']).agg({
                'daily_pnl': 'mean',
                'win_rate': 'mean'
            }).round(2)
            st.dataframe(freq_perf, use_container_width=True)
            
            # Consistency segments
            st.write("**Consistency Segments**")
            cons_perf = filtered_data.groupby(['Sentiment', 'consistency_segment']).agg({
                'daily_pnl': 'mean',
                'win_rate': 'mean'
            }).round(2)
            st.dataframe(cons_perf, use_container_width=True)
    
    with tab4:
        st.header("Saved Charts")
        
        # Display saved PNG files if they exist
        chart_files = {
            'Performance by Sentiment': 'performance_by_sentiment.png',
            'Behavior by Sentiment': 'behavior_by_sentiment.png',
            'Segments by Sentiment': 'segments_by_sentiment.png',
            'Clustering Analysis': 'clustering_analysis.png'
        }
        
        for chart_name, filename in chart_files.items():
            try:
                st.subheader(chart_name)
                st.image(filename, use_container_width=True)
            except:
                st.info(f"Chart '{chart_name}' not found. Run the analysis notebook to generate it.")
        
        # Behavior analysis
        st.subheader("Behavioral Changes by Sentiment")
        col1, col2 = st.columns(2)
        
        with col1:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(data=filtered_data, x='Sentiment', y='trade_count', ax=ax, estimator=np.mean, ci=95)
            ax.set_title('Average Trade Frequency by Sentiment', fontweight='bold')
            ax.set_ylabel('Trades per Day')
            st.pyplot(fig)
            plt.close()
        
        with col2:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(data=filtered_data, x='Sentiment', y='long_ratio', ax=ax, estimator=np.mean, ci=95)
            ax.set_title('Long/Short Ratio by Sentiment', fontweight='bold')
            ax.set_ylabel('Long Ratio')
            ax.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label='Neutral')
            ax.legend()
            st.pyplot(fig)
            plt.close()

else:
    st.error("⚠️ Could not load data. Please ensure 'fear_greed_index.csv' and 'historical_data.csv' are in the same directory.")
    st.info("💡 Tip: Run the analysis notebook first to ensure data files are available.")

st.sidebar.markdown("---")
st.sidebar.markdown("### 📝 Notes")
st.sidebar.info("This dashboard provides interactive exploration of the analysis results. Use the filters to explore different sentiment conditions and trader segments.")
