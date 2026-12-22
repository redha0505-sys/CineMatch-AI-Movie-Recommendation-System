import pandas as pd
import ast


# ==========================================
# 1. Load datasets
# ==========================================

indian = pd.read_csv("dataset/indian_clean.csv")

tmdb_movies = pd.read_csv("dataset/tmdb_5000_movies.csv")

tmdb_credits = pd.read_csv("dataset/tmdb_5000_credits.csv")


# ==========================================
# 2. Merge TMDB movies and credits
# ==========================================

tmdb = tmdb_movies.merge(
    tmdb_credits,
    left_on="id",
    right_on="movie_id",
    how="left",
    suffixes=("_movie", "_credit")
)


# ==========================================
# 3. Create matching title
# ==========================================

indian["match_title"] = (
    indian["Movie Name"]
    .astype(str)
    .str.lower()
    .str.strip()
)

tmdb["match_title"] = (
    tmdb["title_movie"]
    .astype(str)
    .str.lower()
    .str.strip()
)


# ==========================================
# 4. Select useful TMDB information
# ==========================================

tmdb_small = tmdb[
    [
        "match_title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew"
    ]
].copy()


# Remove duplicate titles
tmdb_small = tmdb_small.drop_duplicates(
    subset="match_title"
)


# ==========================================
# 5. Add TMDB information to Indian movies
# ==========================================

movies = indian.merge(
    tmdb_small,
    on="match_title",
    how="left"
)


# ==========================================
# 6. Fill missing values
# ==========================================

columns = [
    "overview",
    "genres",
    "keywords",
    "cast",
    "crew"
]

for column in columns:
    movies[column] = movies[column].fillna("")


# ==========================================
# 7. Extract names from genres/keywords
# ==========================================

def get_names(text):

    try:

        data = ast.literal_eval(text)

        return " ".join(
            item.get("name", "")
            for item in data
        )

    except:

        return ""


movies["tmdb_genres"] = movies["genres"].apply(
    get_names
)

movies["tmdb_keywords"] = movies["keywords"].apply(
    get_names
)


# ==========================================
# 8. Extract top 5 cast members
# ==========================================

def get_cast(text):

    try:

        data = ast.literal_eval(text)

        return " ".join(
            item.get("name", "")
            for item in data[:5]
        )

    except:

        return ""


movies["cast_names"] = movies["cast"].apply(
    get_cast
)


# ==========================================
# 9. Extract director
# ==========================================

def get_director(text):

    try:

        data = ast.literal_eval(text)

        for person in data:

            if person.get("job") == "Director":

                return person.get("name", "")

        return ""

    except:

        return ""


movies["director"] = movies["crew"].apply(
    get_director
)


# ==========================================
# 10. Create final ML features
# ==========================================

movies["features"] = (
    movies["Movie Name"].astype(str)
    + " "
    + movies["Genre"].astype(str)
    + " "
    + movies["Language"].astype(str)
    + " "
    + movies["overview"].astype(str)
    + " "
    + movies["tmdb_genres"].astype(str)
    + " "
    + movies["tmdb_keywords"].astype(str)
    + " "
    + movies["cast_names"].astype(str)
    + " "
    + movies["director"].astype(str)
)


# ==========================================
# 11. Save enriched dataset
# ==========================================

movies.to_csv(
    "dataset/movie_data.csv",
    index=False
)


# ==========================================
# 12. Display results
# ==========================================

matched = movies["overview"].ne("").sum()

print("----------------------------------")
print("Enrichment completed!")
print("Total movies:", len(movies))
print("Movies with TMDB information:", matched)
print("Final dataset saved successfully!")
print("----------------------------------")