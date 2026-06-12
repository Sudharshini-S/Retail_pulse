import pandas as pd

# Load data
df = pd.read_csv("data/processed/cleaned_retail.csv")

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

snapshot_date = df['InvoiceDate'].max()

# Last purchase
last_purchase = df.groupby('Customer ID')['InvoiceDate'].max()

# Churn condition
churn = (snapshot_date - last_purchase).dt.days > 90

# Create dataframe
churn_df = churn.reset_index()

churn_df.columns = ['CustomerID', 'Churn']

# Save
churn_df.to_csv("data/processed/churn_data.csv", index=False)

print("Churn analysis completed")
print(churn_df.head())