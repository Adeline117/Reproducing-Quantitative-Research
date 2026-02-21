# Weekly Report (Week 1, 2026-01-10)

## Achieved

This week I started working on the paper replication project. I read the paper about forecasting Bitcoin returns using Google search data. They used a VAR model and some other methods I don't fully understand yet like copulas. The paper uses weekly data from 2013 to 2017, but I'm extending it to 2024 to get more data. I set up the project folders and wrote scripts to download Bitcoin data using yfinance and Google Trends data using pytrends. I also made some basic functions to load and merge the data. The main analysis notebook is set up with sections for loading data, statistics, correlations, plots, VAR model, and causality tests. The main finding from the paper is that when people search more for Bitcoin on Google, it leads to higher returns and more trading volume, and this effect lasts for at least a week.

## Challenges & Questions

Google Trends has rate limits so downloading might be annoying. The API only lets you get 5 years at a time so I need to split it up. Not sure if I'll need a proxy or not. The copulas method in the paper is confusing. They mention it but don't really explain how to do it. I'll probably skip that for now and just focus on the VAR model. For the VAR model, the paper doesn't say how many lags they used. I'll use AIC to pick the lag length. Also Bitcoin prices and volume are probably not stationary, so I'll need to difference the data first.

## Current Draft

I have the project structure set up with the notebook and scripts ready. I haven't downloaded any data or run any analysis yet, so no results. But everything is set up and ready to go.

## Next Week Plan

Next week I'll download all the data. Bitcoin prices and volume from 2013 to 2024, and Google Trends data for the same period. I need to make sure the dates align properly and check for missing values. Then I'll do some basic exploration. Summary statistics, plots, correlations. I'll test if the data is stationary and difference it if needed. After that I'll work on the VAR model. I'll use AIC to pick lags, fit the model, do Granger causality tests, and impulse response analysis. My goal is to get some preliminary results that match the paper's findings.
