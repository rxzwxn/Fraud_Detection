import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("data/test_df.csv")

print(f"Loaded {len(df)} records")

# Basic cleaning
df.dropna(subset=["Summary"], inplace=True)
df["Summary"] = df["Summary"].astype(str)

# Convert text to numerical features using TF-IDF
vectorizer = TfidfVectorizer(stop_words="english", max_features=500)
X = vectorizer.fit_transform(df["Summary"])

# Cluster to find unusual patterns (unsupervised fraud-like detection)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(X)

# Display a sample from each cluster
for cluster in df["Cluster"].unique():
    print(f"\n🔹 Cluster {cluster} — {len(df[df['Cluster'] == cluster])} items")
    print(df[df["Cluster"] == cluster]["Summary"].head(2).to_string(index=False))

# Save results
df.to_csv("data/clustered_output.csv", index=False)
print("\n✅ Results saved to data/clustered_output.csv")
