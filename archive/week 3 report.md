# Weekly Report (Week 3, 2026-01-24)

## Achieved

Completed the full analysis pipeline this week:

1. **Data Download**: Bitcoin weekly price data (2014-09 to 2025-01, 538 observations) and Google Trends "Bitcoin" search volume (2013-01 to 2025-01, 627 observations) downloaded successfully.

2. **Data Merge**: Inner join on Date produced 537 observations (2014-09-26 to 2025-01-03). No missing values in key variables. Saved to `data/processed/merged_data.csv`.

3. **Descriptive Statistics**:
   - Mean weekly return: 1.47% (std: 9.60%)
   - Returns are slightly positively skewed (0.38) with excess kurtosis (2.76), indicating fat tails
   - Search Volume and trading Volume are highly correlated (r = 0.77)
   - Returns have weak correlation with both Volume (-0.005) and Search Volume (0.03)

4. **Stationarity Tests (ADF)**:
   - Returns: stationary (p < 0.001)
   - Search_Volume: stationary (p = 0.039)
   - Volume: non-stationary (p = 0.072) -> first-differenced

5. **VAR(3) Model**: Optimal lag = 3 selected by AIC. Key finding: L1.Search_Volume is a significant predictor of Returns (coeff = 0.002, p = 0.007).

6. **Granger Causality Results**:
   | Direction | F-stat | p-value | Significant |
   |-----------|--------|---------|-------------|
   | Search_Volume -> Returns | 2.95 | 0.032 | Yes |
   | Search_Volume -> Volume | 2.86 | 0.036 | Yes |
   | Returns -> Search_Volume | 10.50 | <0.001 | Yes |
   | Volume -> Search_Volume | 3.38 | 0.018 | Yes |
   | Returns -> Volume | 11.40 | <0.001 | Yes |
   | Volume -> Returns | 2.28 | 0.078 | No |

7. **Impulse Response**: Generated IRF plots showing dynamic responses over 10 weeks.

## Key Findings

- **Search Volume Granger-causes both Returns and Volume** (p < 0.05), consistent with Nasir et al. (2019).
- There is also **bidirectional causality** between Returns and Search Volume - returns also drive future search interest (p < 0.001).
- Volume does NOT Granger-cause Returns (p = 0.078), but Returns strongly Granger-causes Volume.
- The first lag of Search Volume has a positive and significant effect on returns in the VAR equation.

## Output Files

- `data/processed/merged_data.csv` - merged dataset
- `outputs/time_series_plots.png` - price, returns, volume, search volume
- `outputs/correlation_matrix.png` - correlation heatmap
- `outputs/impulse_response.png` - IRF (3x3 grid)

## Code Changes This Week

- Fixed `scripts/download_bitcoin_data.py`: Updated for yfinance MultiIndex column format, removed 'Adj Close' dependency

## Next Steps

- Add confidence intervals to impulse response plots
- Perform forecast error variance decomposition (FEVD)
- Consider robustness checks (different sample periods, additional search terms)
- Write final report summarizing replication results vs. original paper
