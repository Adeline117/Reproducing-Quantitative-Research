# Did Google searches ever predict Bitcoin? (A replication)

> A 2019 paper found that Google search volume could forecast Bitcoin returns. We reproduced it and found that the effect disappeared after 2020. Retail attention stopped moving the price.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)
![Method](https://img.shields.io/badge/method-VAR%20%2F%20Granger-6f42c1)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

Nasir et al. (2019, *Financial Innovation*) showed that spikes in Google searches for "Bitcoin" predicted its returns during 2013–2017. This repo replicates that result with a Vector Autoregression (VAR) pipeline and then extends it to more recent data. The main result is that the predictive link held for its era but no longer appears after 2020, which we attribute to market maturation (ETFs, institutions, algorithmic trading).

## Key finding

| Period | Search → Returns | Interpretation |
|---|---|---|
| Pre-COVID (2014–2019) | Significant (p < 0.001) | Replicates the original paper |
| Post-COVID (2020–2025) | Not significant (p ≈ 0.94) | The relationship vanished |

Bitcoin used to be driven by retail attention; after 2020 it stopped responding to search interest. This finding only shows up because we re-ran an old study on new data.

## Figures

<table>
<tr>
<td><img src="./figures/irf_with_ci.png" width="100%"/></td>
<td><img src="./figures/orth_irf_with_ci.png" width="100%"/></td>
</tr>
<tr>
<td align="center"><em>Impulse response (with CI)</em></td>
<td align="center"><em>Orthogonalized IRF</em></td>
</tr>
<tr>
<td><img src="./figures/fevd.png" width="100%"/></td>
<td><img src="./figures/time_series_plots.png" width="100%"/></td>
</tr>
<tr>
<td align="center"><em>Forecast error variance decomposition</em></td>
<td align="center"><em>Series overview</em></td>
</tr>
</table>

## Method

Vector Autoregression on weekly Bitcoin returns and Google Trends, with Granger-causality tests, impulse response functions, forecast error variance decomposition, and a pre/post-COVID sub-sample split.

## Reproduce

```bash
pip install -r requirements.txt
jupyter notebook main_analysis.ipynb      # start here
# optional: refresh the raw data
python code/download_bitcoin_data.py
python code/download_google_trends.py
```

## Data sources

| Variable | Source | Period | Frequency |
|---|---|---|---|
| Bitcoin price & volume | Yahoo Finance (BTC-USD) | 2014–2025 | Weekly |
| Google search volume | Google Trends ("Bitcoin") | 2014–2025 | Weekly |

Full citations (Nasir 2019, Da 2011, Kristoufek 2013, Granger 1969, Sims 1980) are in `references.bib`.

## License

MIT, see [LICENSE](./LICENSE).

---

*Replication study originally for UW CFRM 422A. Research and education only, not financial advice.*
