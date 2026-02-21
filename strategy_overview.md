Strategy Overview

1.Fundamental Idea

My strategy is based on a simple behavioral finance concept. When more people Google "Bitcoin," it means retail investors are paying attention, and that attention often leads to buying. More buying pressure pushes prices up. If I can spot these attention spikes early, I might be able to predict where prices are headed.

The logic goes like this. Google search data is basically a real-time measure of what regular people are thinking about. Unlike institutional investors who have Bloomberg terminals and fancy data, retail traders just Google stuff. So if searches for "Bitcoin" suddenly jump, it probably means a wave of new buyers is coming.

This also ties into market efficiency. If a free, public signal like Google Trends can actually predict returns, then the market isn't fully efficient. That's the bet I'm making.

2.Hypotheses

H1: Search volume predicts returns**
When Google searches go up this week, returns should be higher next week. This is the main hypothesis. Attention drives prices.

H2: Search volume predicts trading volume**
More searches should also mean more trading activity. People who Google Bitcoin are probably going to trade it.

H3: Returns also drive searches (feedback loop)**
This one goes the other way. When prices spike, people notice and start Googling. So there's probably a two-way relationship here.

H4: The effects persist over time**
A shock to search volume shouldn't just disappear immediately. It should have some lasting impact on returns over the following weeks.

3.How I Test Them

For H1 through H3, I use Granger causality tests inside a VAR model. The idea is straightforward. Does knowing past search volume help me predict future returns better than just using past returns alone? If the F-test gives p < 0.05, then yes, there's predictive power.

For H4, I look at impulse response functions. I simulate a one standard deviation shock to search volume and trace out how returns respond over the next 10 weeks. If the 95% confidence interval stays away from zero, the effect is real.

I also run FEVD (forecast error variance decomposition) to see what percentage of return movements can be explained by search volume vs. other factors.

For robustness, I split the data into pre-2020 and post-2020 subsamples. Markets changed a lot after COVID with way more institutional money coming in, so I want to see if the relationship holds up in both periods.

4.Constraints

Data has to be stationary for VAR to work, so I run ADF tests and difference any series that has a unit root. I use weekly frequency which matches what works for Google Trends data. Lag length is chosen by AIC, capped at 10 weeks. The model has to be stable with all eigenvalues inside the unit circle.

5.Benchmarks

The relationship should be statistically significant (p < 0.05). Directional accuracy should beat 50%, otherwise it's no better than a coin flip. Residuals shouldn't have autocorrelation based on the Ljung-Box test. Results should be consistent across different time periods if the strategy is robust.

4.Objectives

First, figure out if Google search data actually has predictive power for Bitcoin returns. Second, quantify how much of the price movement can be explained by attention. Third, check if this still works in recent data or if the market has gotten too efficient. Fourth, understand the feedback dynamics. Does attention drive prices, or do prices drive attention, or both?
