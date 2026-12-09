import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

rfm = pd.read_csv("data/rfm_clusters.csv")

segment_names = {
    2: "Champions",
    1: "Potential Loyalists",
    3: "At Risk",
    0: "Lost Customers"
}
rfm["Segment"] = rfm["Cluster"].map(segment_names)

summary = rfm.groupby("Segment").agg(
    Customers=("Customer ID", "count"),
    Avg_Recency=("Recency", "mean"),
    Avg_Frequency=("Frequency", "mean"),
    Avg_Monetary=("Monetary", "mean"),
    Total_Revenue=("Monetary", "sum")
).round(1)

summary["Customer_%"] = (summary["Customers"] / summary["Customers"].sum() * 100).round(1)
summary["Revenue_%"] = (summary["Total_Revenue"] / summary["Total_Revenue"].sum() * 100).round(1)

print(summary.sort_values("Total_Revenue", ascending=False))

rfm.to_csv("data/rfm_segments.csv", index=False)