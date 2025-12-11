import sys
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style='darkgrid')

data_path = Path(__file__).resolve().parent.parent / 'data' / 'stock_dataset_1000.csv'
if not data_path.exists():
    print(f"ERROR: data file not found at {data_path}")
    sys.exit(1)

# Load dataset
data = pd.read_csv(data_path, parse_dates=['Date'])

# Since there is no Ticker column, add one
data['Ticker'] = 'SINGLE'

data.sort_values(by='Date', inplace=True)

# Moving averages
data['MA10'] = data['Close'].rolling(10).mean()
data['MA50'] = data['Close'].rolling(50).mean()

# Daily return
data['Daily_Return'] = data['Close'].pct_change()

# Volatility
data['Volatility'] = data['Daily_Return'].rolling(20).std()

# Use whole dataset as stock_df
stock_df = data
sample_ticker = "SINGLE_STOCK"

# Plot close & moving averages
plt.figure(figsize=(12, 6))
plt.plot(stock_df['Date'], stock_df['Close'], label='Close Price')
plt.plot(stock_df['Date'], stock_df['MA10'], label='MA10')
plt.plot(stock_df['Date'], stock_df['MA50'], label='MA50')
plt.title(f'{sample_ticker} Price & Moving Averages')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.show()

# SMA strategy
stock_df['Signal'] = 0
stock_df.loc[10:, 'Signal'] = np.where(stock_df['MA10'][10:] > stock_df['MA50'][10:], 1, -1)

plt.figure(figsize=(12, 6))
plt.plot(stock_df['Date'], stock_df['Close'], label='Close Price')
plt.plot(stock_df['Date'], stock_df['MA10'], label='MA10')
plt.plot(stock_df['Date'], stock_df['MA50'], label='MA50')
plt.scatter(stock_df['Date'][stock_df['Signal'] == 1], stock_df['Close'][stock_df['Signal'] == 1],
            label='Buy', marker='^')
plt.scatter(stock_df['Date'][stock_df['Signal'] == -1], stock_df['Close'][stock_df['Signal'] == -1],
            label='Sell', marker='v')
plt.title(f'{sample_ticker} SMA Strategy Signals')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.show()
