import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def forecast_rates(df, steps=5):
    model = ARIMA(df, order=(1,1,1))
    fitted = model.fit()
    forecast = fitted.forecast(steps=steps)
    return forecast
