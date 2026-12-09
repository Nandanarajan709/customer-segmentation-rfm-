import pandas as pd
df = pd.read_csv("data/cleaned_data.csv",parse_dates=["InvoiceDate"])
print(df.shape)
snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)
print("Snapshot date:", snapshot_date)
rfm = df.groupby("Customer ID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "Invoice": "nunique",
    "TotalPrice": "sum"
})
rfm.columns = ["Recency", "Frequency", "Monetary"]
rfm = rfm.reset_index()
print(rfm.head())
print(rfm.shape)
print(rfm.describe())

rfm.to_csv("data/rfm.csv", index=False)