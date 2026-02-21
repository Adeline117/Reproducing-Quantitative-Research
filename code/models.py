import pandas as pd
import numpy as np
from statsmodels.tsa.vector_ar.var_model import VAR
from statsmodels.tsa.stattools import adfuller, grangercausalitytests


def is_stationary(series, alpha=0.05):
    """Test if a time series is stationary using ADF test"""
    result = adfuller(series.dropna())
    return result[1] < alpha


def check_stationarity(data, columns=None):
    """Check stationarity for multiple columns"""
    if columns is None:
        columns = data.columns if isinstance(data, pd.DataFrame) else [data.name]
    
    results = {}
    for col in columns:
        if isinstance(data, pd.DataFrame):
            series = data[col]
        else:
            series = data
        results[col] = is_stationary(series)
    return results


def fit_var(data, maxlags=10, ic='aic'):
    """Fit VAR model with automatic lag selection"""
    model = VAR(data)
    var_model = model.fit(maxlags=maxlags, ic=ic)
    return var_model


def granger_causality(var_model, variables, maxlag=None):
    """Perform Granger causality tests"""
    if maxlag is None:
        maxlag = var_model.k_ar
    
    results = {}
    for var in variables:
        result = grangercausalitytests(var_model.endog, maxlag=maxlag, verbose=False)
        results[var] = result
    return results
