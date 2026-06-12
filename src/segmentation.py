import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_retail.csv")

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Snapshot date
snapshot_date = df['InvoiceDate'].max()

# RFM
rfm = df.groupby('Customer ID').agg({
    'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
    'Invoice': 'count',
    'TotalPrice': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

# Scaling
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)

# KMeans
kmeans = KMeans(n_clusters=4, random_state=42)

rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

# Save
rfm.to_csv("data/processed/customer_segments.csv")

print("Customer segmentation completed")
print(rfm.head())