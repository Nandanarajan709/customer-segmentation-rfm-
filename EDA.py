import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

rfm = pd.read_csv("data/rfm.csv")
print(rfm.shape)
fig, axes = plt.subplots(1,3, figsize=(15,4))

sns.histplot(rfm["Recency"], bins=30, ax=axes[0])
axes[0].set_title("Recency")

sns.histplot(rfm["Frequency"], bins=30, ax=axes[1])
axes[1].set_title("Frequency")

sns.histplot(rfm["Monetary"], bins=30, ax=axes[2])
axes[2].set_title("Monetary")

plt.tight_layout()
plt.savefig("images/rfm_distributions.png")
plt.show()
rfm_log = rfm.copy()
rfm_log["Recency"] = np.log1p(rfm["Recency"])
rfm_log["Frequency"] = np.log1p(rfm["Frequency"])
rfm_log["Monetary"] = np.log1p(rfm["Monetary"])
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

sns.histplot(rfm_log["Recency"], bins=30, ax=axes[0])
axes[0].set_title("Recency (log)")

sns.histplot(rfm_log["Frequency"], bins=30, ax=axes[1])
axes[1].set_title("Frequency (log)")

sns.histplot(rfm_log["Monetary"], bins=30, ax=axes[2])
axes[2].set_title("Monetary (log)")

plt.tight_layout()
plt.savefig("images/rfm_distributions_log.png")
plt.show()

plt.figure(figsize=(5, 4))
sns.heatmap(rfm[["Recency", "Frequency", "Monetary"]].corr(), annot=True, cmap="Blues")
plt.title("Correlation between R, F and M")
plt.savefig("images/rfm_correlation.png")
plt.show()

rfm_log.to_csv("data/rfm_log.csv", index=False)
