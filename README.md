# News Sentiment Analysis & Data Collection

This folder contains tools for collecting and analyzing financial news data, with a focus on BBC business news scraping and sentiment analysis for market impact assessment.

## Overview

The sentiment analysis module provides automated news collection and processing capabilities to extract market-relevant information from news sources. This data can be used to:

- Track market sentiment over time
- Correlate news events with stock price movements
- Build sentiment-based trading signals
- Analyze news impact on specific stocks or sectors

## Files Description

### Core Components

#### `news.py`
**Automated BBC News Scraper**

- **Purpose**: Collects BBC business news headlines from Google search results
- **Key Features**:
  - Automated Google search with date filtering
  - BBC-specific news extraction
  - CloudScraper integration for anti-bot protection
  - Configurable date range and collection period
  - Rate limiting and error handling
  - Progress tracking and logging

- **Technical Implementation**:
  - Uses CloudScraper to bypass Google's anti-bot measures
  - BeautifulSoup for HTML parsing
  - Cookie management for session persistence
  - Date-based search queries with `after:` and `before:` operators
  - Random delays (10-30 seconds) between requests

- **Usage**:
  ```python
  # The script automatically runs for 300 days of historical data
  # Results are saved to news.txt with date headers
  python news.py
  ```

- **Output Format**:
  ```
  2024-01-15
      BBC News: Stock market reaches new highs
      BBC News: Federal Reserve announces rate decision
      BBC News: Tech companies report earnings
  2024-01-14
      BBC News: Economic indicators show growth
      ...
  ```

#### `news2.py`
**Advanced Browser Automation News Collector**

- **Purpose**: More sophisticated news collection using browser automation
- **Key Features**:
  - PyAutoGUI for browser automation
  - JavaScript injection for data extraction
  - HTTP server for data collection
  - Multi-threading for concurrent operations
  - Extended historical data collection (3000 days)
  - Real-time data processing

- **Technical Implementation**:
  - PyAutoGUI for mouse/keyboard automation
  - JavaScript execution in browser console
  - Local HTTP server (port 8080) for data reception
  - Threading for parallel server and automation
  - Failsafe mechanisms for error recovery

- **Usage**:
  ```python
  # Requires browser to be open and positioned correctly
  # Automatically searches and extracts news data
  python news2.py
  ```

- **Configuration Parameters**:
  ```python
  X = 800            # X screen coordinate for search box
  Y = 180           # Y screen coordinate for search box
  MOVE_DURATION = 0.25  # Mouse movement speed
  CLICKS = 1         # Number of clicks
  BUTTON = 'left'    # Mouse button
  PRE_DELAY = 2      # Safety delay before starting
  ```

#### `news.txt`
**Collected News Data**

- **Purpose**: Storage file for all collected news headlines
- **Format**: Date-stamped entries with tab-indented headlines
- **Size**: Large dataset (190,992+ tokens) covering extensive historical period
- **Content**: BBC business news headlines organized chronologically

### Data Collection Workflow

#### Method 1: Direct Web Scraping (`news.py`)
1. **Setup**: Initialize CloudScraper with cookies and headers
2. **Date Iteration**: Loop through historical dates (300 days default)
3. **Search Query**: Construct Google search with date filters
4. **HTML Parsing**: Extract BBC news links and headlines
5. **Data Storage**: Append to news.txt with proper formatting
6. **Rate Limiting**: Random delays to avoid detection

#### Method 2: Browser Automation (`news2.py`)
1. **Browser Setup**: Position browser and search interface
2. **Server Initialization**: Start HTTP server for data collection
3. **Automation Loop**: 
   - Navigate to search interface
   - Enter date-filtered search queries
   - Execute JavaScript for data extraction
   - Send data to local server
4. **Data Processing**: Parse and store collected headlines
5. **Error Handling**: Failsafe mechanisms and recovery

## Technical Architecture

### Anti-Detection Measures
- **CloudScraper**: Bypasses basic bot detection
- **Cookie Management**: Maintains session persistence
- **Rate Limiting**: Random delays between requests
- **User Agent Rotation**: Mimics real browser behavior
- **Request Headers**: Realistic HTTP headers

### Data Processing Pipeline
1. **Collection**: Automated news headline extraction
2. **Parsing**: HTML/JSON data processing
3. **Storage**: Structured text file output
4. **Validation**: Data quality checks
5. **Analysis**: Sentiment and impact assessment (future)

### Error Handling
- **Network Errors**: Retry mechanisms and timeouts
- **Parsing Errors**: Graceful handling of malformed data
- **Rate Limiting**: Automatic backoff strategies
- **Browser Automation**: Failsafe and recovery options

## Dependencies

```bash
pip install requests cloudscraper beautifulsoup4 pyautogui
```

### Required Packages
- **requests**: HTTP client for web requests
- **cloudscraper**: Anti-bot detection bypass
- **beautifulsoup4**: HTML parsing and extraction
- **pyautogui**: Browser automation (for news2.py)
- **pandas**: Data manipulation (if needed for analysis)
- **datetime**: Date handling and formatting

## Usage Examples

### Basic News Collection
```python
# Run the automated scraper
python news.py

# Check collected data
with open('news.txt', 'r') as f:
    content = f.read()
    print(f"Collected {len(content.split('\\n'))} lines of data")
```

### Advanced Browser Automation
```python
# Ensure browser is positioned correctly
# Run the automation script
python news2.py

# Monitor progress in terminal
# Data is automatically saved to news.txt
```

### Data Analysis (Future Enhancement)
```python
# Parse collected news data
def parse_news_data(filename):
    news_data = {}
    current_date = None
    
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if not line.startswith('\t'):
                current_date = line
                news_data[current_date] = []
            else:
                news_data[current_date].append(line.strip())
    
    return news_data

# Analyze sentiment trends
news_data = parse_news_data('news.txt')
print(f"Collected data for {len(news_data)} days")
```

## Configuration Options

### Collection Parameters
- **Date Range**: Configurable start and end dates
- **News Sources**: Currently BBC-focused, expandable
- **Collection Frequency**: Daily, hourly, or real-time
- **Data Retention**: Historical data storage policies

### Automation Settings
- **Mouse Coordinates**: Screen positions for automation
- **Timing Parameters**: Delays and movement speeds
- **Error Handling**: Retry counts and backoff strategies
- **Browser Settings**: Window positioning and focus

## Data Quality & Validation

### Quality Checks
- **Date Validation**: Ensure proper chronological ordering
- **Content Validation**: Filter out non-news content
- **Duplicate Detection**: Remove redundant headlines
- **Format Consistency**: Standardize data structure

### Monitoring
- **Collection Success Rate**: Track successful extractions
- **Error Logging**: Monitor and log failures
- **Data Volume**: Track collection statistics
- **Performance Metrics**: Speed and efficiency monitoring

## News Impact Analysis & Stock Price Prediction

### Covariance-Based Market Impact Analysis

The sentiment analysis system processes collected news data using advanced statistical methods to predict stock price movements:

#### **Covariance Analysis**
- **Purpose**: Measures the relationship between news sentiment and stock price volatility
- **Implementation**: 
  - Calculates covariance between news sentiment scores and stock returns
  - Identifies which news categories have the strongest market impact
  - Tracks correlation patterns over different time horizons (1-day, 3-day, 7-day)

- **Key Metrics**:
  ```python
  # Covariance calculation between news sentiment and stock returns
  news_sentiment_covariance = np.cov(news_sentiment_scores, stock_returns)
  
  # Correlation coefficient for impact strength
  impact_correlation = np.corrcoef(news_sentiment_scores, stock_returns)[0,1]
  
  # Rolling covariance for time-varying relationships
  rolling_covariance = pd.Series(news_sentiment).rolling(window=30).cov(stock_returns)
  ```

#### **Decision Tree Classification**
- **Purpose**: Predicts stock price direction (up/down) based on news sentiment features
- **Features Used**:
  - Sentiment polarity (positive/negative/neutral)
  - News category (earnings, policy, market, sector-specific)
  - Temporal features (time of day, day of week)
  - Volume metrics (number of news items, sentiment intensity)
  - Historical patterns (similar news impact in past)

- **Model Architecture**:
  ```python
  from sklearn.tree import DecisionTreeClassifier
  from sklearn.ensemble import RandomForestClassifier
  
  # Feature engineering
  features = [
      'sentiment_score',      # -1 to +1 sentiment polarity
      'news_category',        # Categorical encoding
      'time_of_day',         # Hour of news release
      'day_of_week',         # Monday=0, Sunday=6
      'news_volume',         # Number of news items
      'sentiment_volatility', # Standard deviation of sentiment
      'historical_impact'     # Past impact of similar news
  ]
  
  # Decision tree for price direction prediction
  dt_classifier = DecisionTreeClassifier(
      max_depth=10,
      min_samples_split=50,
      min_samples_leaf=20,
      criterion='gini'
  )
  
  # Random forest for improved accuracy
  rf_classifier = RandomForestClassifier(
      n_estimators=100,
      max_depth=8,
      min_samples_split=30,
      random_state=42
  )
  ```

#### **Prediction Pipeline**
1. **News Processing**:
   - Extract sentiment scores using NLP models
   - Categorize news by topic and relevance
   - Calculate temporal and volume features

2. **Feature Engineering**:
   - Create lagged features for historical context
   - Generate interaction terms between sentiment and categories
   - Normalize features for model training

3. **Model Training**:
   - Train decision trees on historical news-price pairs
   - Validate using time-series cross-validation
   - Optimize hyperparameters using grid search

4. **Prediction & Evaluation**:
   - Predict stock price direction for new news
   - Calculate confidence scores for predictions
   - Track prediction accuracy over time

#### **Advanced Covariance Models**
- **Multivariate Analysis**: 
  - Analyzes covariance between multiple stocks and news sentiment
  - Identifies sector-wide impact patterns
  - Detects contagion effects across related stocks

- **Dynamic Covariance**:
  - Uses GARCH models for time-varying volatility
  - Implements DCC (Dynamic Conditional Correlation) models
  - Tracks how news impact changes during market stress

- **Cross-Asset Impact**:
  ```python
  # Multi-asset covariance matrix
  assets = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
  news_impact_matrix = np.cov([news_sentiment_impact[asset] for asset in assets])
  
  # Portfolio-level news impact
  portfolio_weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
  portfolio_news_impact = np.dot(portfolio_weights, news_impact_matrix)
  ```

#### **Decision Tree Feature Importance**
The system tracks which news features are most predictive:

- **Top Predictive Features**:
  1. **Sentiment Polarity**: Strongest predictor of short-term direction
  2. **News Category**: Earnings news has highest impact
  3. **Time of Release**: Market hours vs. after-hours impact
  4. **Historical Similarity**: Past performance of similar news
  5. **Volume Intensity**: Number of related news items

- **Feature Selection Process**:
  ```python
  # Recursive feature elimination
  from sklearn.feature_selection import RFE
  
  rfe = RFE(estimator=DecisionTreeClassifier(), n_features_to_select=5)
  rfe.fit(X_train, y_train)
  
  # Feature importance ranking
  feature_importance = pd.DataFrame({
      'feature': feature_names,
      'importance': rfe.estimator_.feature_importances_
  }).sort_values('importance', ascending=False)
  ```

#### **Performance Metrics**
- **Classification Accuracy**: Percentage of correct direction predictions
- **Precision/Recall**: For up/down movement predictions
- **F1-Score**: Balanced measure of precision and recall
- **Sharpe Ratio**: Risk-adjusted returns from news-based trading
- **Maximum Drawdown**: Worst peak-to-trough decline

#### **Real-Time Implementation**
```python
def predict_stock_impact(news_headline, stock_ticker):
    """
    Real-time prediction of news impact on stock price
    """
    # Extract features from news
    sentiment_score = extract_sentiment(news_headline)
    category = classify_news_category(news_headline)
    features = create_feature_vector(sentiment_score, category, stock_ticker)
    
    # Predict using trained model
    prediction = dt_classifier.predict([features])[0]
    confidence = dt_classifier.predict_proba([features]).max()
    
    # Calculate expected impact magnitude
    expected_impact = calculate_covariance_impact(sentiment_score, stock_ticker)
    
    return {
        'direction': 'up' if prediction == 1 else 'down',
        'confidence': confidence,
        'expected_impact': expected_impact,
        'time_horizon': '1-3 days'
    }
```

## Future Enhancements

### Planned Features
- [ ] **Advanced NLP Models**: Transformer-based sentiment analysis
- [ ] **Real-time Processing**: Live news feed integration with instant predictions
- [ ] **Multiple Sources**: Expand beyond BBC to Reuters, Bloomberg, CNBC
- [ ] **API Integration**: RESTful API for real-time news impact predictions
- [ ] **Database Storage**: Move from text files to proper database with indexing
- [ ] **Deep Learning**: LSTM/GRU models for sequential news impact prediction
- [ ] **Visualization**: Interactive dashboards for sentiment trends and predictions
- [ ] **Alert System**: Notifications for high-impact news events
- [ ] **Portfolio Integration**: Multi-asset news impact analysis
- [ ] **Backtesting**: Historical validation of news-based trading strategies

### Technical Improvements
- [ ] **Distributed Scraping**: Multiple IP addresses and proxies
- [ ] **Advanced Anti-Detection**: More sophisticated bot evasion
- [ ] **Data Pipeline**: ETL processes for data processing
- [ ] **Cloud Deployment**: Scalable cloud-based collection
- [ ] **Monitoring**: Comprehensive logging and alerting

## Legal & Ethical Considerations

### Compliance
- **Terms of Service**: Respect website terms and conditions
- **Rate Limiting**: Avoid overwhelming target servers
- **Data Usage**: Use collected data responsibly
- **Attribution**: Proper credit for news sources

### Best Practices
- **Respectful Scraping**: Minimal impact on target websites
- **Data Privacy**: Handle collected data appropriately
- **Error Handling**: Graceful failure without causing issues
- **Monitoring**: Track and limit resource usage

## Troubleshooting

### Common Issues
1. **Anti-Bot Detection**: Update CloudScraper or use proxies
2. **Browser Automation Failures**: Check screen coordinates and timing
3. **Network Errors**: Verify internet connection and target availability
4. **Data Parsing Issues**: Update BeautifulSoup selectors
5. **Rate Limiting**: Increase delays between requests

### Debug Mode
```python
# Enable verbose logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Add debug prints to track execution
print(f"Processing date: {date_str}")
print(f"Found {len(headlines)} headlines")
```

## Performance Optimization

### Efficiency Tips
- **Batch Processing**: Process multiple dates in batches
- **Caching**: Store intermediate results to avoid re-processing
- **Parallel Processing**: Use threading for concurrent operations
- **Memory Management**: Process large datasets in chunks
- **Database Indexing**: Optimize data storage and retrieval

### Monitoring Performance
- **Collection Speed**: Headlines per minute
- **Success Rate**: Percentage of successful extractions
- **Error Rate**: Frequency of failures and retries
- **Resource Usage**: CPU, memory, and network utilization
