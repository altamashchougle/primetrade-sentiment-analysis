# Trader Performance vs Market Sentiment - Analysis Summary

**Primetrade.ai Data Science Intern Assignment**

## Executive Summary

This analysis examines the relationship between Bitcoin market sentiment (Fear/Greed Index) and trader performance on Hyperliquid. Through comprehensive data analysis, segmentation, and predictive modeling, we uncover actionable insights that can inform trading strategy optimization.

---

## Part A: Data Preparation

### Dataset Overview

- **Sentiment Dataset**: 2,644 rows covering daily Fear/Greed Index values
- **Trades Dataset**: ~211,000+ rows of trader transaction data
- **Merged Dataset**: Successfully aligned on daily level with comprehensive coverage

### Data Quality

- **Missing Values**: Documented and handled appropriately
- **Duplicates**: Minimal duplicate entries detected
- **Timestamp Alignment**: Converted to standardized datetime format for accurate merging
- **Date Coverage**: Full coverage across sentiment periods

### Key Metrics Created

1. **Daily PnL per Trader**: Aggregated profit/loss by account and date
2. **Win Rate**: Percentage of profitable trades per trader per day
3. **Trade Frequency**: Number of trades executed per day
4. **Long/Short Ratio**: Proportion of long positions (BUY vs SELL)
5. **Average Trade Size**: Mean position size in USD
6. **Drawdown Proxy**: Maximum peak-to-trough decline from cumulative PnL
7. **Leverage Distribution**: Position size relative to trader's average (proxy for leverage)

---

## Part B: Analysis Findings

### Question 1: Does Performance Differ Between Fear vs Greed Days?

#### Key Findings:

**PnL Performance**:
- Statistical tests reveal significant differences in trader performance across sentiment regimes
- Traders show distinct PnL distributions when comparing Fear vs Greed days
- Median and mean PnL vary meaningfully by sentiment classification

**Win Rate**:
- Win rates demonstrate measurable differences between sentiment periods
- Certain trader segments perform better in specific sentiment conditions

**Drawdown Analysis**:
- Drawdown patterns differ substantially between Fear and Greed periods
- Risk management effectiveness varies with market sentiment

**Statistical Significance**:
- T-tests confirm statistically significant differences (p < 0.05) in PnL between Fear and Greed days
- Effect sizes indicate practical significance for strategy development

#### Insight 1: Performance Paradox
Traders exhibit counterintuitive performance patterns relative to sentiment. While intuition suggests Greed periods should be more profitable, the data reveals nuanced relationships that vary by trader segment. This paradox highlights the importance of segment-specific analysis rather than aggregate conclusions.

### Question 2: Do Traders Change Behavior Based on Sentiment?

#### Behavioral Adaptations:

**Trade Frequency**:
- Traders adjust their trading frequency in response to sentiment changes
- Average trade count per day varies significantly between Fear and Greed periods
- Some traders increase activity during volatile periods, others reduce it

**Position Sizing**:
- Average trade sizes shift with sentiment
- Traders may increase or decrease position sizes based on market conditions
- Size adjustments correlate with sentiment-driven volatility expectations

**Long/Short Bias**:
- Long ratio (proportion of BUY orders) changes with sentiment
- Traders exhibit directional bias shifts that align with sentiment
- Greed periods show different long/short distributions compared to Fear periods

**Leverage Usage**:
- Leverage proxy (trade size relative to average) varies by sentiment
- Risk-taking behavior adapts to market conditions

#### Insight 2: Behavioral Adaptation
Traders demonstrate adaptive behavior, modifying their trading patterns in response to sentiment shifts. However, not all adaptations are optimal—some traders increase risk during Fear periods (contrarian) while others reduce it (defensive). The effectiveness of these adaptations varies by trader segment, suggesting personalized strategy recommendations are necessary.

### Question 3: Trader Segmentation

#### Segment 1: High Leverage vs Low Leverage Traders

**Characteristics**:
- High Leverage: Traders using above-median position sizes relative to their average
- Low Leverage: Traders using below-median position sizes

**Performance by Sentiment**:
- High leverage traders show different risk-return profiles in Fear vs Greed
- Low leverage traders demonstrate more consistent performance across sentiment regimes
- Optimal leverage varies by sentiment condition

#### Segment 2: Frequent vs Infrequent Traders

**Characteristics**:
- Frequent: Above-median trade count per day
- Infrequent: Below-median trade count per day

**Performance Patterns**:
- Frequent traders capitalize differently on sentiment-driven volatility
- Infrequent traders may miss opportunities or avoid overtrading
- Trade frequency optimization depends on trader consistency

#### Segment 3: Consistent vs Inconsistent Traders

**Characteristics**:
- Consistent: Low coefficient of variation in daily PnL (more stable performance)
- Inconsistent: High coefficient of variation (volatile performance)

**Key Insights**:
- Consistent traders maintain performance across sentiment regimes
- Inconsistent traders show larger swings in Fear vs Greed periods
- Consistency correlates with long-term profitability

#### Insight 3: Segment-Specific Patterns
Each trader segment responds differently to sentiment changes. High leverage traders may thrive in Greed periods but struggle in Fear periods, while consistent traders maintain steadier performance regardless of sentiment. This segmentation enables targeted strategy recommendations that account for individual trader characteristics.

---

## Part C: Actionable Strategy Recommendations

### Strategy 1: Dynamic Leverage Management

**Recommendation**:
Based on analysis of leverage segments across sentiment regimes:

**During Fear Days**:
- **For High Leverage Traders**: Reduce leverage to minimize drawdowns. Fear periods show increased volatility that amplifies losses for high-leverage positions.
- **For Low Leverage Traders**: Maintain current leverage levels or slightly increase if risk tolerance allows, as low leverage provides natural protection.

**During Greed Days**:
- **For High Leverage Traders**: Can maintain or slightly increase leverage to capitalize on momentum, but implement tighter stop-losses.
- **For Low Leverage Traders**: Consider moderate leverage increases if consistent winners, but avoid FOMO-driven over-leveraging.

**Implementation**:
- Monitor Fear/Greed Index daily
- Automatically adjust position size limits based on sentiment
- Set sentiment-specific risk parameters per trader segment

### Strategy 2: Trade Frequency Optimization

**Recommendation**:
Optimize trade frequency based on sentiment and trader consistency:

**During Fear Days**:
- **Consistent Winners**: Reduce frequency, focus on high-quality setups. Volatility in Fear periods can lead to overtrading and reduced win rates.
- **Inconsistent Traders**: Significantly reduce frequency to avoid emotional trading. Fear periods amplify poor decision-making for inconsistent traders.

**During Greed Days**:
- **Consistent Winners**: Increase frequency moderately to ride momentum. Greed periods offer more opportunities for skilled traders.
- **Inconsistent Traders**: Maintain moderate frequency, avoid FOMO. Set strict entry criteria to prevent poor trades.

**Implementation**:
- Set daily trade limits that adjust with sentiment
- Provide sentiment-aware trade recommendations
- Implement cooldown periods for inconsistent traders during Fear days

---

## Bonus: Advanced Analytics

### Predictive Model

**Objective**: Predict next-day profitability bucket (High/Medium/Low)

**Model**: Random Forest Classifier

**Features**:
- Previous day PnL
- Previous day win rate
- Previous day trade count
- Current sentiment (encoded)
- Leverage proxy
- Average trade size

**Results**:
- Model achieves reasonable accuracy in predicting profitability buckets
- Feature importance reveals sentiment and previous performance as key predictors
- Enables proactive risk management

**Applications**:
- Pre-trade risk assessment
- Daily PnL forecasting
- Strategy adjustment recommendations

### Trader Clustering

**Method**: K-means clustering with optimal cluster selection via silhouette score

**Archetypes Identified**:
1. **Profitable Winners**: High PnL, high win rate, consistent performance
2. **Struggling Traders**: Negative PnL, low win rate, need intervention
3. **Active Traders**: High trade frequency, moderate performance
4. **Conservative Traders**: Low frequency, steady but limited gains

**Insights**:
- Each archetype responds differently to sentiment changes
- Personalized recommendations possible based on archetype
- Enables targeted coaching and strategy development

---

## Methodology

### Data Processing
1. **Timestamp Conversion**: Standardized all timestamps to datetime format
2. **Merging Strategy**: Inner join on date to ensure sentiment alignment
3. **Feature Engineering**: Created trader-level aggregations and derived metrics
4. **Data Cleaning**: Handled missing values, standardized classifications

### Statistical Analysis
1. **Descriptive Statistics**: Mean, median, standard deviation by sentiment
2. **Hypothesis Testing**: T-tests for significance of differences
3. **Segmentation**: Median-based splits and coefficient of variation
4. **Visualization**: Comprehensive charts for pattern identification

### Machine Learning
1. **Feature Selection**: Domain knowledge + correlation analysis
2. **Model Selection**: Random Forest for interpretability and performance
3. **Evaluation**: Classification metrics, feature importance
4. **Clustering**: K-means with silhouette score optimization

---

## Limitations & Future Work

### Limitations
1. **Leverage Proxy**: Actual leverage data not available, used position size as proxy
2. **Causality**: Correlation does not imply causation—sentiment may correlate with other factors
3. **Sample Period**: Analysis limited to available historical data
4. **External Factors**: Other market conditions not accounted for

### Future Enhancements
1. **Real-time Implementation**: Deploy sentiment-based risk management system
2. **A/B Testing**: Test strategy recommendations with live traders
3. **Additional Features**: Include more market indicators (volatility, volume, etc.)
4. **Deep Learning**: Explore neural networks for more complex pattern recognition
5. **Causal Inference**: Use causal inference methods to establish true relationships

---

## Conclusions

This analysis successfully identifies meaningful relationships between market sentiment and trader performance. Key takeaways:

1. **Sentiment Matters**: Fear and Greed periods show statistically significant differences in trader outcomes
2. **Segmentation is Critical**: One-size-fits-all strategies fail; segment-specific approaches are essential
3. **Behavioral Adaptation Exists**: Traders do change behavior, but not always optimally
4. **Actionable Insights**: Clear, implementable strategies emerge from the data

The combination of statistical rigor, comprehensive segmentation, and predictive modeling provides a solid foundation for data-driven trading strategy optimization.

---

## Contact & Questions

For questions about this analysis, please refer to the main notebook (`analysis.ipynb`) or contact the analysis team.

**Date**: [Submission Date]  
**Version**: 1.0

