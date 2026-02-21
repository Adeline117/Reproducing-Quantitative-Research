import pandas as pd
import yfinance as yf
from pathlib import Path


def download_bitcoin_data(start_date, end_date, output_path):
    ticker = "BTC-USD"
    
    try:
        btc = yf.download(ticker, start=start_date, end=end_date, progress=False)
    except Exception as e:
        print(f"Error downloading data: {e}")
        return
    
    if btc.empty:
        print("No data retrieved")
        return
    
    # Flatten MultiIndex columns from yfinance
    btc.columns = [col[0] if isinstance(col, tuple) else col for col in btc.columns]

    btc = btc.reset_index()
    btc['Date'] = pd.to_datetime(btc['Date'])

    agg_dict = {
        'Open': 'first',
        'High': 'max',
        'Low': 'min',
        'Close': 'last',
        'Volume': 'sum'
    }

    btc_weekly = btc.set_index('Date').resample('W-FRI').agg(agg_dict).reset_index()
    
    btc_weekly['Returns'] = btc_weekly['Close'].pct_change()
    
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    btc_weekly.to_csv(output_file, index=False)
    
    print(f"Data saved to {output_path}")
    print(f"Shape: {btc_weekly.shape}")
    print(f"Date range: {btc_weekly['Date'].min()} to {btc_weekly['Date'].max()}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--start', type=str, default='2013-01-01')
    parser.add_argument('--end', type=str, default='2024-12-31')
    parser.add_argument('--output', type=str, default='data/raw/bitcoin_data.csv')
    args = parser.parse_args()
    
    download_bitcoin_data(args.start, args.end, args.output)
