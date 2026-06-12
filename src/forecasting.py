import pandas as pd
from prophet import Prophet

# Load data
df = pd.read_csv("data/processed/cleaned_retail.csv")

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Daily sales
sales = df.groupby('InvoiceDate')['TotalPrice'].sum().reset_index()

sales.columns = ['ds', 'y']

# Prophet model
model = Prophet()

model.fit(sales)

# Future predictions
future = model.make_future_dataframe(periods=30)

forecast = model.predict(future)

# Save
forecast.to_csv("data/processed/forecast.csv", index=False)

print("Forecasting completed")
print(forecast[['ds', 'yhat']].tail())