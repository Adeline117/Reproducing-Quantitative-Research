# Weekly Report (Week 4, 2026-01-31)

## Achieved

This week I finished the remaining analysis from last week's to-do list. I added 95% confidence intervals to the impulse response plots so you can actually see which responses are statistically significant. I also ran forecast error variance decomposition (FEVD) to see how much each variable explains the others over time.

The biggest thing I did this week was a robustness check. I split the data into two sub-samples - pre-COVID (2014-2019) and post-COVID (2020-2025) - and re-ran the full VAR and Granger causality analysis on each. The results were pretty interesting and different from the full sample.

## FEVD Results

The FEVD shows that at a 10-week horizon:
- Returns are mostly driven by their own past (98.1%), with Search Volume explaining about 1.5%
- Volume is also mostly its own thing (95.4%), with Returns explaining 4.2%
- Search Volume is more interesting - it's explained by its own history (57.5%), Volume (29.9%), and Returns (12.6%)

So while Google search interest does help predict returns a little, the bigger story is that returns and volume actually drive future search interest more than the other way around.

## Robustness Check Results

This is the most interesting finding this week. When I split the sample:

**Pre-COVID (2014-2019):** Search Volume strongly Granger-causes Returns (p = 0.0005). This matches the original paper's findings really well, which makes sense since their data was from a similar period.

**Post-COVID (2020-2025):** Search Volume does NOT Granger-cause Returns at all (p = 0.94). The predictive relationship completely disappeared.

This probably happened because Bitcoin became way more mainstream after 2020 - institutional investors, ETFs, and more sophisticated traders entered the market. Google search trends from retail investors just don't move the needle anymore. The only relationship that held up in the post-COVID period was Returns causing Search Volume (p = 0.01), meaning people search for Bitcoin after prices move, not before.

## Output Files

- `outputs/irf_with_ci.png` - IRF with 95% confidence intervals
- `outputs/orth_irf_with_ci.png` - orthogonalized IRF with CI
- `outputs/fevd.png` - forecast error variance decomposition plot
- Updated `notebooks/main_analysis.ipynb` with new cells for IRF+CI, FEVD, and robustness checks

## Next Steps

- Write the final report comparing our replication results to the original Nasir et al. (2019) paper
- Discuss why the relationship broke down in the post-COVID period
- Clean up the notebook and code for final submission
