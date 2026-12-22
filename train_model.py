import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans


# ========================================
# LOAD DATA
# ========================================

movies = pd.read_csv(
    "dataset/movie_data.csv"
)

print("Movies:", len(movies))


# ========================================
# TF-IDF
# ========================================

tfidf = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    min_df=2,
    max_features=50000
)


tfidf_matrix = tfidf.fit_transform(
    movies["features"].fillna("")
)


print(
    "TF-IDF shape:",
    tfidf_matrix.shape
)


# ========================================
# SAVE TF-IDF
# ========================================

with open(
    "model/tfidf.pkl",
    "wb"
) as file:

    pickle.dump(
        tfidf,
        file
    )


with open(
    "model/tfidf_matrix.pkl",
    "wb"
) as file:

    pickle.dump(
        tfidf_matrix,
        file
    )


print(
    "TF-IDF model saved successfully!"
)


# ========================================
# K-MEANS
# ========================================

kmeans = KMeans(
    n_clusters=10,
    random_state=42,
    n_init=10
)


clusters = kmeans.fit_predict(
    tfidf_matrix
)


movies["cluster"] = clusters


# ========================================
# SAVE K-MEANS
# ========================================

with open(
    "model/kmeans.pkl",
    "wb"
) as file:

    pickle.dump(
        kmeans,
        file
    )


# ========================================
# SAVE DATASET
# ========================================

movies.to_csv(
    "dataset/movie_data.csv",
    index=False
)


print(
    "K-Means clustering completed!"
)

print(
    "Number of clusters:",
    10
)

print(
    "All models saved successfully!"
)