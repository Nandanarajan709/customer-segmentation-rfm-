import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

rfm = pd.read_csv("data/rfm_segments.csv")

order = ["Champions", "At Risk", "Potential Loyalists", "Lost Customers"]

summary = rfm.groupby("Segment").agg(
    Customers=("Customer ID", "count"),
    Revenue=("Monetary", "sum")
).loc[order]

summary["Customer_%"] = summary["Customers"] / summary["Customers"].sum() * 100
summary["Revenue_%"] = summary["Revenue"] / summary["Revenue"].sum() * 100

# Chart 1: customers vs revenue
summary[["Customer_%", "Revenue_%"]].plot(kind="bar", figsize=(8, 5))
plt.title("Share of Customers vs Share of Revenue by Segment")
plt.ylabel("Percent (%)")
plt.xlabel("")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("images/segment_share.png")
plt.show()

# Chart 2: all customers coloured by segment
plt.figure(figsize=(8, 5))
for name in order:
    part = rfm[rfm["Segment"] == name]
    plt.scatter(np.log1p(part["Recency"]), np.log1p(part["Monetary"]), s=8, label=name, alpha=0.6)
plt.xlabel("Recency (log)")
plt.ylabel("Monetary (log)")
plt.title("Customer Segments")
plt.legend()
plt.tight_layout()
plt.savefig("images/segment_scatter.png")
plt.show()