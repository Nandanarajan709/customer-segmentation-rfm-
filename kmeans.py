import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

rfm = pd.read_csv("data/rfm.csv")
rfm_log = pd.read_csv("data/rfm_log.csv")

features = rfm_log[["Recency", "Frequency", "Monetary"]]
print(features.shape)
print(features.head())

scaler = StandardScaler()
X = scaler.fit_transform(features)

print(X[:5])
print("Average:", X.mean(axis=0).round(2))
print("Spread:", X.std(axis=0).round(2))

inertia = []
k_range = range(2, 11)

for k in k_range:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X)
    inertia.append(model.inertia_)

plt.figure(figsize=(7, 4))
plt.plot(k_range, inertia, marker="o")
plt.xlabel("Number of groups (K)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.savefig("images/elbow.png")
plt.show()

sil_scores = []

for k in k_range:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = model.fit_predict(X)
    sil_scores.append(silhouette_score(X, labels))

plt.figure(figsize=(7, 4))
plt.plot(k_range, sil_scores, marker="o")
plt.xlabel("Number of groups (K)")
plt.ylabel("Silhouette score")
plt.title("Silhouette Score")
plt.savefig("images/silhouette.png")
plt.show()

for k, s in zip(k_range, sil_scores):
    print("K =", k, "Silhouette =", round(s, 3))

k = 4

kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
rfm["Cluster"] = kmeans.fit_predict(X)

print(rfm["Cluster"].value_counts().sort_index())
print(rfm.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean().round(1))

rfm.to_csv("data/rfm_clusters.csv", index=False)