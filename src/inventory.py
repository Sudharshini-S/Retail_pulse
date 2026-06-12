import pandas as pd

forecast = pd.read_csv("data/processed/forecast.csv")

# Recommended stock
recommended_stock = forecast['yhat'].tail(30).sum()

print("Recommended stock for next 30 days:")
print(recommended_stock)