# Replication Study: Forecasting Cryptocurrency Returns Using Search Engines

**Course:** CFRM 422A
**Original Paper:** Nasir et al. (2019) - *Financial Innovation*

---

## Project Summary

This project replicates and extends the analysis from Nasir et al. (2019), which investigates whether Google search volume can predict Bitcoin returns. The original paper found significant predictive power during 2013-2017.

**Research Question:** Does Google Trends search data Granger-cause Bitcoin returns?

**Methods Used:**
- Vector Autoregression (VAR) model
- Granger causality tests
- Impulse response functions (IRF)
- Forecast error variance decomposition (FEVD)
- Sub-sample analysis (pre/post COVID)

**Key Findings:**

| Period | Search → Returns | Interpretation |
|--------|------------------|----------------|
| Pre-COVID (2014-2019) | Significant (p < 0.001) | Replicates original paper |
| Post-COVID (2020-2025) | NOT significant (p ≈ 0.94) | Relationship disappeared |

**Conclusion:** The original paper's findings were valid for their time period, but the relationship broke down after 2020. Market maturation (institutional investors, ETFs, algorithmic trading) has made Bitcoin less susceptible to retail attention effects.

---

## Project Structure

```
main_analysis.ipynb    <- Main analysis notebook (START HERE)
data/                  <- Bitcoin prices & Google Trends data
figures/               <- Output plots (IRF, FEVD, correlations)
code/                  <- Helper scripts for data download
references.bib         <- BibTeX citations with DOI links
requirements.txt       <- Python dependencies
```

---

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook main_analysis.ipynb
```

---

## Data Sources

| Variable | Source | Period | Frequency |
|----------|--------|--------|-----------|
| Bitcoin Price & Volume | Yahoo Finance (BTC-USD) | 2014-2025 | Weekly |
| Google Search Volume | Google Trends ("Bitcoin") | 2014-2025 | Weekly |

---

## References

1. **Nasir et al. (2019)** - Forecasting cryptocurrency returns and volume using search engines. *Financial Innovation*, 5(2), 1-13. [DOI: 10.1186/s40854-018-0119-8](https://doi.org/10.1186/s40854-018-0119-8)

2. **Da et al. (2011)** - In search of attention. *The Journal of Finance*, 66(5), 1461-1499. [DOI: 10.1111/j.1540-6261.2011.01679.x](https://doi.org/10.1111/j.1540-6261.2011.01679.x)

3. **Kristoufek (2013)** - BitCoin meets Google Trends and Wikipedia. *Scientific Reports*, 3, 3415. [DOI: 10.1038/srep03415](https://doi.org/10.1038/srep03415)

4. **Urquhart (2016)** - The inefficiency of Bitcoin. *Economics Letters*, 148, 80-82. [DOI: 10.1016/j.econlet.2016.09.019](https://doi.org/10.1016/j.econlet.2016.09.019)

5. **Granger (1969)** - Investigating causal relations by econometric models. *Econometrica*, 37(3), 424-438. [DOI: 10.2307/1912791](https://doi.org/10.2307/1912791)

6. **Sims (1980)** - Macroeconomics and reality. *Econometrica*, 48(1), 1-48. [DOI: 10.2307/1912017](https://doi.org/10.2307/1912017)
