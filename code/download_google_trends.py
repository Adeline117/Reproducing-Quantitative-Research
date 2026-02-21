import pandas as pd
from pytrends.request import TrendReq
from pathlib import Path
from datetime import datetime, timedelta
import time


def download_google_trends(keyword, start_date, end_date, output_path):
    pytrends = TrendReq(hl='en-US', tz=360)
    
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    
    all_data = []
    current_start = start
    
    while current_start < end:
        current_end = min(current_start + timedelta(days=5*365), end)
        timeframe = f"{current_start.strftime('%Y-%m-%d')} {current_end.strftime('%Y-%m-%d')}"
        
        try:
            pytrends.build_payload([keyword], cat=0, timeframe=timeframe, geo='', gprop='')
            df = pytrends.interest_over_time()
            
            if not df.empty:
                all_data.append(df)
            
            # Rate limiting - wait between requests
            time.sleep(2)
            current_start = current_end + timedelta(days=1)
        except Exception as e:
            print(f"Error downloading data for {timeframe}: {e}")
            time.sleep(5)  # Longer wait on error
            current_start = current_end + timedelta(days=1)
    
    if not all_data:
        print("No data retrieved")
        return
    
    # Combine and remove duplicates
    combined_df = pd.concat(all_data).sort_index()
    combined_df = combined_df[~combined_df.index.duplicated(keep='first')]
    
    combined_df = combined_df.reset_index()
    combined_df = combined_df.rename(columns={keyword: 'Search_Volume'})
    
    if 'isPartial' in combined_df.columns:
        combined_df = combined_df.drop('isPartial', axis=1)
    
    # Handle date column name (could be 'date' or 'Date')
    date_col = 'date' if 'date' in combined_df.columns else 'Date'
    combined_df['Date'] = pd.to_datetime(combined_df[date_col])
    if date_col != 'Date':
        combined_df = combined_df.drop(date_col, axis=1)
    
    combined_df = combined_df.set_index('Date')
    combined_df_weekly = combined_df.resample('W-FRI').mean().reset_index()
    
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    combined_df_weekly.to_csv(output_file, index=False)
    
    print(f"Data saved to {output_path}")
    print(f"Shape: {combined_df_weekly.shape}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--keyword', type=str, default='Bitcoin')
    parser.add_argument('--start', type=str, default='2013-01-01')
    parser.add_argument('--end', type=str, default='2024-12-31')
    parser.add_argument('--output', type=str, default='data/raw/google_trends_bitcoin.csv')
    args = parser.parse_args()
    
    download_google_trends(args.keyword, args.start, args.end, args.output)
