import pandas as pd

sheets = pd.read_excel("data/online_retail_II.xlsx", sheet_name=None)
df = pd.concat(sheets.values(), ignore_index=True)
print("Start:", df.shape)
print(df.isnull().sum())
df = df.dropna(subset=["Customer ID"])
print("After removing missing Customer ID:", df.shape)
df["Invoice"] = df["Invoice"].astype(str)
df = df[~df["Invoice"].str.startswith("C")]
print("After removing cancelled orders:", df.shape)
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]
print("After removing bad quantity/price:", df.shape)
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)
df["TotalPrice"] = df["Quantity"] * df["Price"]
df["Customer ID"] = df["Customer ID"].astype(int)
print(df.head())
print("Final:", df.shape)

df.to_csv("data/cleaned_data.csv", index=False)
