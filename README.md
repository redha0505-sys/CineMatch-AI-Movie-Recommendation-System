# CineMatch AI — Movie Recommendation System

A college machine learning mini-project that recommends movies through content similarity, genre matching, language filtering and K-Means clustering. The original Flask interface and recommendation algorithm are preserved in this source repository.

## Overview

CineMatch AI lets users search for a movie and discover up to five related titles. It combines text-based movie features with genre overlap, cluster membership, ratings and popularity to produce a weighted recommendation score and reasons for each result.

## Technologies

- Python, Flask, pandas
- scikit-learn: TF-IDF vectorization, cosine similarity and K-Means
- HTML, CSS and JavaScript
- Requests for optional movie poster lookup

## Methodology

1. **Data preparation:** Clean and enrich movie metadata (language, title, genres, cast, director, plot).
2. **Feature extraction:** Combine text features and vectorize using TF-IDF (unigrams and bigrams, up to 50,000 features).
3. **Clustering:** Train K-Means with 10 clusters and save trained artifacts.
4. **Candidate selection:** Prefer movies in the same language and main genre.
5. **Ranking:** Calculate a weighted score combining main genre (35%), genre overlap (25%), cosine similarity (25%), cluster match (8%), rating (5%) and popularity (2%).
6. **Display:** Return the top matches with explanations and optional poster lookup.

The displayed percentage is a ranking score, not measured predictive accuracy.

## Folder structure

```text
app.py                 Flask entry point and API routes
recommend.py           Original recommendation engine
train_model.py         TF-IDF and K-Means training
enrich_dataset.py      TMDB enrichment pipeline
enrich_wiki.py         Wikipedia plot enrichment pipeline
prepare_demo.py        Optional fictional dataset generator
requirements.txt       Python dependencies
templates/index.html   Original frontend template
static/css/style.css   Original interface styling
static/js/script.js    Original frontend behavior
dataset/README.md      Local dataset setup
model/README.md        Local model setup
```

## Run locally (Windows)

Open a terminal in this folder. Create a clean environment and install dependencies:

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Option A: Original college-project data

Copy the contents of the original private archive's dataset folder into this repository's dataset folder, without changing the CSV row order. Use the original final movie_data.csv rather than overwriting it with an enrichment script. Regenerate models in the current environment:

```powershell
.venv\Scripts\python.exe train_model.py
.venv\Scripts\python.exe -m flask --app app run
```

Visit http://127.0.0.1:5000 in your browser. Try searching for a known movie in the dataset, such as Remo.

### Option B: Fictional demo (no third-party dataset required)

In a clean project folder, generate 60 fictional movie entries, train and run:

```powershell
.venv\Scripts\python.exe prepare_demo.py
.venv\Scripts\python.exe train_model.py
.venv\Scripts\python.exe -m flask --app app run
```

Search for **DEMO: Harbor Signal - Dawn**. This catalog is synthetic and solely for checking the pipeline; titles, ratings, vote counts and people are invented. It does not reproduce the original project's movie results. Posters may be absent or irrelevant for fictional titles.

## Data and model notes

The original private archive contains Indian movie metadata, TMDB 5000 data and Wikipedia movie plots. The original data source URLs and redistribution permissions were not supplied; third-party CSVs and generated pickle artifacts are intentionally excluded from public distribution. Retain the original archive privately, verify permissions and provide appropriate attribution before redistributing data.

The original poster lookup uses an IMDb suggestion endpoint. Poster availability depends on the third-party service and an internet connection; no API key is included. The original scripts are preserved, including their local development entry point; use the Flask command above without debug mode and do not expose a development server publicly.

## Publishing

Upload these extracted source files and folders to a separate GitHub repository named **CineMatch-AI-Movie-Recommendation-System**. Do not upload your private dataset, generated models or virtual environment. GitHub Pages cannot run the Python backend; a live deployment would require a Python-capable host.

## Validation

The original archive passed an integrity check, and the original Python and JavaScript files passed syntax checks. The fictional dataset smoke test successfully trained 10 clusters on 60 fictional entries and returned five matching recommendations for the sample title. Full Flask/browser and external poster-service testing has not been performed. No claim of accuracy or full live deployment is made.

Academic project by Redha M S. Add any original team members and dataset credits before publishing.
