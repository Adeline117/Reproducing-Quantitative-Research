# Weekly Report (Week 2, 2026-01-17)

## Achieved

This week I improved the data download scripts and utility functions. I added error handling to both Bitcoin and Google Trends download scripts. The Google Trends script now handles rate limiting better with longer wait times between requests and includes error recovery. I also added duplicate removal for Google Trends data since the 5-year chunks might overlap.

I enhanced the utils.py file to include data validation - it now checks for required columns and prints summary statistics about the merged dataset. The models.py file was expanded to include a check_stationarity function that can test multiple columns at once, and a granger_causality function for causality testing.

I started downloading the data. Bitcoin data downloaded successfully from 2013 to 2024. Google Trends data is taking longer due to rate limits - I'm downloading it in chunks with delays between requests. So far I have partial data from 2013-2018.

## Challenges & Questions

Google Trends rate limiting is still problematic. Even with 2-3 second delays between requests, I sometimes get blocked. I might need to add exponential backoff or use a proxy if this continues. The download process is slow - it takes about 10-15 minutes to get 5 years of data.

Also, I noticed that Google Trends data might have some zeros or very low values, which could affect the analysis. I'll need to check if this is normal or if there are data quality issues.

For the VAR model, I'm still not 100% sure about the exact variables to include. The paper mentions returns, volume, and search volume, but doesn't specify if they use log transformations. I'll experiment with both.

## Current Draft

The code improvements are complete. Bitcoin data is downloaded and ready (weekly data from 2013-2024, 581 observations). Google Trends data is partially downloaded (2013-2018 complete, working on 2019-2024). I haven't run any analysis yet since I'm still downloading the complete dataset. Once all data is downloaded, I'll merge it and start the exploratory analysis.

## Next Week Plan

Next week I'll complete the Google Trends data download. Then I'll merge the datasets and do thorough data quality checks - look for missing values, outliers, date alignment issues. I'll create summary statistics tables and visualizations (time series plots, correlation matrices, distributions).

After that, I'll test for stationarity using ADF tests on returns, volume, and search volume. I'll difference the data if needed. Then I'll fit the VAR model with AIC lag selection, run Granger causality tests, and create impulse response plots. My goal is to replicate the main findings from the paper - that search volume Granger causes returns and volume.

## Code Changes This Week

- Enhanced `scripts/download_google_trends.py`: Added error handling, duplicate removal, better rate limiting
- Enhanced `scripts/download_bitcoin_data.py`: Added error handling and date range output
- Enhanced `src/utils.py`: Added data validation and summary statistics
- Enhanced `src/models.py`: Added check_stationarity and granger_causality functions
