import pandas as pd

df = pd.read_excel("data/raw/online_retail_II.xlsx")

df = df.dropna(subset=['Customer ID'])

df = df[~df['Invoice'].astype(str).str.startswith('C')]
df = df[df['Quantity'] > 0]

df = df[df['Price'] > 0]
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

df['TotalPrice'] = df['Quantity'] * df['Price']

df.to_csv("data/processed/cleaned_retail.csv", index=False)

print(" Data cleaning completed")
print(df.head())