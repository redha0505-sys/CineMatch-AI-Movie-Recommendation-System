# Local dataset

The original college project included third-party movie datasets. They are intentionally excluded from this public source-code package because redistribution permission and attribution have not been verified and several files exceed GitHub's browser upload size limit.

For original results, copy the dataset contents from your original private project archive into this directory. At minimum, the application and training script need movie_data.csv; it must contain the columns used by the original code, including Movie Name, Language, Genre, Rating(10), Votes, Director, Cast, features and (after training) cluster.

The optional enrichment scripts also require indian_clean.csv and either the TMDB movie/credits tables or the Wikipedia plots table. They overwrite movie_data.csv, so back it up first. Do not run both enrichment scripts as one mandatory pipeline: each produces a different enriched version.

Alternatively, run python prepare_demo.py at repository root to create a small, completely fictional sample catalog for testing. It will not overwrite an existing movie_data.csv. The sample is not the original dataset and is not evidence of model accuracy.
