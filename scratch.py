import yfinance as yf
from datetime import datetime, timedelta
end = datetime.now()
start = end - timedelta(days=5)
df = yf.download(tickers="AAPL MSFT", start=start, end=end, group_by="ticker")
print(df.columns)
print(df.head())
