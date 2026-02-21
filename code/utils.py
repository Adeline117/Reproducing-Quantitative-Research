import pandas as pd


def load_data(file_path):
    df = pd.read_csv(file_path, parse_dates=['Date'])
    return df


def merge_data(btc_df, trends_df):
    merged = pd.merge(btc_df, trends_df, on='Date', how='inner')
    return merged.sort_values('Date').reset_index(drop=True)


def prepare_data(file_btc, file_trends):
    """Load and merge Bitcoin and Google Trends data"""
    btc_df = load_data(file_btc)
    trends_df = load_data(file_trends)
    merged_df = merge_data(btc_df, trends_df)
    
    # Remove rows with missing values
    merged_df = merged_df.dropna()
    
    # Check for required columns
    required_cols = ['Date', 'Close', 'Volume', 'Returns', 'Search_Volume']
    missing_cols = [col for col in required_cols if col not in merged_df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    print(f"Merged data shape: {merged_df.shape}")
    print(f"Date range: {merged_df['Date'].min()} to {merged_df['Date'].max()}")
    print(f"Missing values: {merged_df.isnull().sum().sum()}")
    
    return merged_df
