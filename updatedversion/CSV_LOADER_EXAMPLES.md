# CSV Loader Usage Examples

## Example 1: Loading NEPSE Format Data

```python
from csv_loader import CSVDataLoader
import pandas as pd

# Initialize loader
loader = CSVDataLoader()

# Load NEPSE format file
df = loader.load_nepse_format('NEPSE131.csv')

# View data structure
print(df.head())
print(f"Loaded {len(df)} records")
print(f"Available symbols: {loader.metadata['symbols']}")
```

## Example 2: Filtering by Symbol

```python
# Get data for specific company
nabil_data = loader.filter_by_symbol('NABIL')

# Display summary statistics
print(nabil_data.describe())

# Plot closing prices
import plotly.graph_objects as go

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=nabil_data.index,
    y=nabil_data['Close'],
    mode='lines',
    name='NABIL Close Price'
))
fig.show()
```

## Example 3: Date Range Filtering

```python
# Filter by date range
start_date = pd.Timestamp('2012-01-01')
end_date = pd.Timestamp('2012-12-31')

filtered_data = loader.filter_by_date_range(start_date, end_date)

print(f"Records in 2012: {len(filtered_data)}")
```

## Example 4: Loading Standard OHLCV Format

```python
# Load standard format CSV
# Assumes columns: Date, Open, High, Low, Close, Volume

loader2 = CSVDataLoader()
df2 = loader2.load_standard_ohlcv('stock_data.csv')

# Calculate daily returns
df2['Returns'] = df2['Close'].pct_change() * 100

# Plot returns distribution
import plotly.express as px

fig = px.histogram(
    df2, 
    x='Returns',
    nbins=50,
    title='Daily Returns Distribution'
)
fig.show()
```

## Example 5: Technical Analysis on CSV Data

```python
# Calculate moving averages
df['SMA_20'] = df['Close'].rolling(window=20).mean()
df['SMA_50'] = df['Close'].rolling(window=50).mean()

# Calculate RSI
def calculate_rsi(data, period=14):
    delta = data.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df['RSI'] = calculate_rsi(df['Close'])

# Plot with indicators
from plotly.subplots import make_subplots

fig = make_subplots(
    rows=2, cols=1,
    subplot_titles=('Price with Moving Averages', 'RSI'),
    row_heights=[0.7, 0.3],
    vertical_spacing=0.1
)

# Price and MAs
fig.add_trace(
    go.Scatter(x=df.index, y=df['Close'], name='Close'),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(x=df.index, y=df['SMA_20'], name='SMA 20'),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(x=df.index, y=df['SMA_50'], name='SMA 50'),
    row=1, col=1
)

# RSI
fig.add_trace(
    go.Scatter(x=df.index, y=df['RSI'], name='RSI'),
    row=2, col=1
)
fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)

fig.show()
```

## Example 6: Backtesting Strategy

```python
# Simple moving average crossover strategy
df['Position'] = 0
df.loc[df['SMA_20'] > df['SMA_50'], 'Position'] = 1
df.loc[df['SMA_20'] < df['SMA_50'], 'Position'] = -1

# Calculate returns
df['Strategy_Returns'] = df['Position'].shift(1) * df['Returns']
df['Cumulative_Returns'] = (1 + df['Strategy_Returns']/100).cumprod()

# Plot cumulative returns
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=df.index,
    y=df['Cumulative_Returns'],
    name='Strategy Performance'
))
fig.update_layout(
    title='Backtest Results: MA Crossover Strategy',
    yaxis_title='Cumulative Returns',
    xaxis_title='Date'
)
fig.show()

# Calculate metrics
total_return = (df['Cumulative_Returns'].iloc[-1] - 1) * 100
sharpe_ratio = df['Strategy_Returns'].mean() / df['Strategy_Returns'].std() * (252**0.5)

print(f"Total Return: {total_return:.2f}%")
print(f"Sharpe Ratio: {sharpe_ratio:.2f}")
```

## Example 7: Comparing Multiple Symbols

```python
# Get all available symbols
symbols = loader.get_available_symbols()

# Calculate returns for each
returns_data = {}
for symbol in symbols[:5]:  # First 5 symbols
    symbol_df = loader.filter_by_symbol(symbol)
    returns_data[symbol] = symbol_df['Close'].pct_change()

# Create returns dataframe
returns_df = pd.DataFrame(returns_data)

# Calculate correlation matrix
correlation = returns_df.corr()

# Plot heatmap
import plotly.figure_factory as ff

fig = ff.create_annotated_heatmap(
    z=correlation.values,
    x=correlation.columns.tolist(),
    y=correlation.index.tolist(),
    colorscale='RdBu',
    zmid=0
)
fig.update_layout(title='Stock Correlation Matrix')
fig.show()
```

## Example 8: Volatility Analysis

```python
# Calculate volatility (30-day rolling)
df['Volatility'] = df['Returns'].rolling(window=30).std()

# Plot volatility over time
fig = make_subplots(
    rows=2, cols=1,
    subplot_titles=('Stock Price', 'Volatility (30-day)'),
    row_heights=[0.6, 0.4]
)

fig.add_trace(
    go.Scatter(x=df.index, y=df['Close'], name='Price'),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(x=df.index, y=df['Volatility'], name='Volatility', 
               fill='tozeroy'),
    row=2, col=1
)

fig.update_layout(height=600, showlegend=True)
fig.show()
```

## Example 9: Export Processed Data

```python
# After processing, export to CSV
processed_df = loader.filter_by_symbol('NABIL')
processed_df = processed_df.loc['2012-01-01':'2012-12-31']

# Add technical indicators
processed_df['SMA_20'] = processed_df['Close'].rolling(20).mean()
processed_df['RSI'] = calculate_rsi(processed_df['Close'])

# Export
output_file = 'NABIL_2012_processed.csv'
processed_df.to_csv(output_file)
print(f"Exported to {output_file}")
```

## Example 10: Creating Custom Visualizations

```python
# Create candlestick chart with volume
fig = make_subplots(
    rows=2, cols=1,
    subplot_titles=('OHLC', 'Volume'),
    row_heights=[0.7, 0.3],
    vertical_spacing=0.05,
    shared_xaxes=True
)

# Candlestick
fig.add_trace(
    go.Candlestick(
        x=df.index,
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close'],
        name='OHLC'
    ),
    row=1, col=1
)

# Volume
fig.add_trace(
    go.Bar(x=df.index, y=df['Volume'], name='Volume'),
    row=2, col=1
)

fig.update_layout(
    title='Stock Analysis with Volume',
    xaxis_rangeslider_visible=False,
    height=700
)

fig.show()
```

## Notes

- NEPSE format requires transaction-level data conversion
- Standard OHLCV format is plug-and-play
- Always validate date formats before processing
- Consider memory usage for large datasets
- Use date filtering for focused analysis
- Export processed data for reproducibility

## Integration with Streamlit App

The CSV loader is already integrated in the main app at:
- Navigation: "📊 CSV Data Loader"
- Features: Upload, visualize, analyze
- Export: Download processed data

For programmatic use, import the module:
```python
from csv_loader import CSVDataLoader, display_csv_loader
```
