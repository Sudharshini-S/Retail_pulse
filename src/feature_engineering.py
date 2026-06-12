import pandas as pd

df = pd.read_csv("data/processed/cleaned_retail.csv")

# Convert date
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Daily sales
sales = df.groupby('InvoiceDate')['TotalPrice'].sum().reset_index()

# Lag feature
sales['lag_1'] = sales['TotalPrice'].shift(1)

# Rolling average
sales['rolling_mean_7'] = sales['TotalPrice'].rolling(7).mean()

# Save
sales.to_csv("data/processed/feature_engineered.csv", index=False)

print(" Feature engineering completed")
print(sales.head())