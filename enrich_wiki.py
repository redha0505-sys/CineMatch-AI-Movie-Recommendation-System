import pandas as pd

# Load Indian movie dataset
indian = pd.read_csv("dataset/indian_clean.csv")

# Load Wikipedia movie dataset
wiki = pd.read_csv("dataset/wiki_movie_plots_deduped.csv")

# Create common title
indian["match_title"] = (
    indian["Movie Name"].astype(str).str.lower().str.strip()
)

wiki["match_title"] = (
    wiki["Title"].astype(str).str.lower().str.strip()
)

# -----------------------------------
# WIKIPEDIA INFORMATION
# -----------------------------------

wiki_small = wiki[
    ["match_title", "Plot", "Director", "Cast", "Genre"]
].copy()

# Rename Wikipedia genre
wiki_small = wiki_small.rename(
    columns={"Genre": "wiki_genre"}
)

# Remove duplicate titles
wiki_small = wiki_small.drop_duplicates(
    subset="match_title"
)

# -----------------------------------
# MERGE DATASETS
# -----------------------------------

movies = indian.merge(
    wiki_small,
    on="match_title",
    how="left"
)

# -----------------------------------
# FILL MISSING VALUES
# -----------------------------------

for column in [
    "Plot",
    "Director",
    "Cast",
    "wiki_genre"
]:
    movies[column] = movies[column].fillna("")

# -----------------------------------
# CREATE ML FEATURES
# -----------------------------------

movies["features"] = (
    (movies["Genre"].astype(str) + " ") * 3
    + (movies["wiki_genre"].astype(str) + " ") * 2
    + (movies["Plot"].astype(str) + " ") * 3
    + (movies["Cast"].astype(str) + " ") * 2
    + (movies["Director"].astype(str) + " ") * 2
    + movies["Language"].astype(str) + " "
    + movies["Movie Name"].astype(str)
)

# -----------------------------------
# SAVE DATASET
# -----------------------------------

movies.to_csv(
    "dataset/movie_data.csv",
    index=False
)

# Count enriched movies
matched = movies["Plot"].ne("").sum()

print("----------------------------------")
print("Movie enrichment completed!")
print("Total movies:", len(movies))
print("Movies with Wikipedia information:", matched)
print("Improved dataset saved!")
print("----------------------------------")