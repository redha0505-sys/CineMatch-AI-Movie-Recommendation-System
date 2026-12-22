import pandas as pd
import pickle
import math

from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------------
# LOAD MOVIE DATA
# -----------------------------------

movies = pd.read_csv(
    "dataset/movie_data.csv"
)


# -----------------------------------
# LOAD TF-IDF MATRIX
# -----------------------------------

with open(
    "model/tfidf_matrix.pkl",
    "rb"
) as file:

    tfidf_matrix = pickle.load(file)


# -----------------------------------
# GET GENRES
# -----------------------------------

def get_genres(genre_text):

    if pd.isna(genre_text):
        return set()

    text = str(genre_text).lower()

    text = text.replace("|", ",")
    text = text.replace("/", ",")
    text = text.replace("&", ",")

    return {
        genre.strip()
        for genre in text.split(",")
        if genre.strip()
    }


# -----------------------------------
# GET MAIN GENRE
# -----------------------------------

def get_main_genre(genres):

    if not genres:
        return None

    priority = [
        "romance",
        "love",
        "action",
        "thriller",
        "horror",
        "comedy",
        "drama",
        "crime",
        "mystery",
        "adventure",
        "fantasy",
        "sci-fi",
        "science fiction"
    ]

    for genre in priority:

        if genre in genres:
            return genre

    return next(iter(genres))


# -----------------------------------
# GET RATING
# -----------------------------------

def get_rating(index):

    try:

        rating = float(
            movies.loc[
                index,
                "Rating(10)"
            ]
        )

        rating = max(
            0,
            min(rating, 10)
        )

        return rating / 10

    except:

        return 0.5


# -----------------------------------
# GET POPULARITY
# -----------------------------------

def get_popularity(index):

    try:

        votes = float(
            movies.loc[
                index,
                "Votes"
            ]
        )

        votes = max(
            votes,
            0
        )

        return min(
            math.log10(votes + 1) / 6,
            1
        )

    except:

        return 0.5


# -----------------------------------
# RECOMMEND MOVIES
# -----------------------------------

def recommend_movies(
    movie_name,
    number=5
):

    movie_name = (
        movie_name
        .strip()
        .lower()
    )

    exact_matches = movies[
        movies["Movie Name"]
        .astype(str)
        .str.lower()
        .str.strip()
        ==
        movie_name
    ]

    if exact_matches.empty:

        matches = movies[
            movies["Movie Name"]
            .astype(str)
            .str.lower()
            .str.contains(
                movie_name,
                na=False
            )
        ]

    else:

        matches = exact_matches


    # Movie not found

    if matches.empty:

        return []


    movie_index = matches.index[0]


    # -----------------------------------
    # SELECTED MOVIE INFORMATION
    # -----------------------------------

    movie_language = str(
        movies.loc[
            movie_index,
            "Language"
        ]
    ).lower().strip()


    movie_cluster = movies.loc[
        movie_index,
        "cluster"
    ]


    movie_genres = get_genres(
        movies.loc[
            movie_index,
            "Genre"
        ]
    )


    main_genre = get_main_genre(
        movie_genres
    )


    # -----------------------------------
    # SAME LANGUAGE MOVIES
    # -----------------------------------

    language_movies = movies[
        movies["Language"]
        .astype(str)
        .str.lower()
        .str.strip()
        ==
        movie_language
    ]


    # -----------------------------------
    # SAME MAIN GENRE
    # -----------------------------------

    main_genre_movies = language_movies[
        language_movies["Genre"].apply(
            lambda x:

            main_genre is not None

            and

            main_genre
            in
            get_genres(x)
        )
    ]


    if len(
        main_genre_movies
    ) >= number + 1:

        candidate_movies = (
            main_genre_movies
        )

    else:

        candidate_movies = (
            language_movies
        )


    candidate_indices = (
        candidate_movies.index.tolist()
    )


    # -----------------------------------
    # COSINE SIMILARITY
    # -----------------------------------

    similarities = cosine_similarity(

        tfidf_matrix[movie_index],

        tfidf_matrix[candidate_indices]

    ).flatten()


    scored_movies = []


    # -----------------------------------
    # SCORE EACH MOVIE
    # -----------------------------------

    for position, index in enumerate(
        candidate_indices
    ):

        if index == movie_index:
            continue


        cosine_score = float(
            similarities[position]
        )


        candidate_genres = get_genres(
            movies.loc[
                index,
                "Genre"
            ]
        )


        common_genres = (
            movie_genres
            &
            candidate_genres
        )


        if len(movie_genres) > 0:

            genre_score = (
                len(common_genres)
                /
                len(movie_genres)
            )

        else:

            genre_score = 0


        # Main genre match

        if (
            main_genre
            and
            main_genre
            in
            candidate_genres
        ):

            main_genre_score = 1

        else:

            main_genre_score = 0


        # Same cluster

        if (
            movies.loc[
                index,
                "cluster"
            ]
            ==
            movie_cluster
        ):

            cluster_score = 1

        else:

            cluster_score = 0


        rating_score = get_rating(
            index
        )


        popularity_score = get_popularity(
            index
        )


        # -----------------------------------
        # FINAL SCORE
        # -----------------------------------

        final_score = (

            main_genre_score * 0.35

            +

            genre_score * 0.25

            +

            cosine_score * 0.25

            +

            cluster_score * 0.08

            +

            rating_score * 0.05

            +

            popularity_score * 0.02

        )


        # -----------------------------------
        # REASONS
        # -----------------------------------

        reasons = []


        if movie_language:

            reasons.append(
                "Same language: "
                +
                movie_language.title()
            )


        if (
            main_genre
            and
            main_genre
            in
            candidate_genres
        ):

            reasons.append(
                "Main genre: "
                +
                main_genre.title()
            )


        if len(common_genres) > 1:

            matching = ", ".join(
                sorted(common_genres)
            )

            reasons.append(
                "Matching genres: "
                +
                matching.title()
            )

        elif len(common_genres) == 1:

            matching = next(
                iter(common_genres)
            )

            if matching != main_genre:

                reasons.append(
                    "Matching genre: "
                    +
                    matching.title()
                )


        if cluster_score == 1:

            reasons.append(
                "Same movie cluster"
            )


        if cosine_score >= 0.20:

            reasons.append(
                "Similar movie content"
            )


        if rating_score >= 0.70:

            reasons.append(
                "Good rating"
            )


        if popularity_score >= 0.50:

            reasons.append(
                "Popular movie"
            )


        # -----------------------------------
        # STORE RESULT
        # -----------------------------------

        scored_movies.append({

            "index":
                index,

            "score":
                final_score,

            "reasons":
                reasons

        })


    # -----------------------------------
    # SORT RESULTS
    # -----------------------------------

    scored_movies.sort(
        key=lambda x:
        x["score"],
        reverse=True
    )


    # -----------------------------------
    # CREATE RECOMMENDATIONS
    # -----------------------------------

    recommendations = []


    for item in scored_movies:

        index = item["index"]


        # -----------------------------------
        # DIRECTOR
        # -----------------------------------

        director = str(
            movies.loc[
                index,
                "Director"
            ]
        )

        if (
            director.lower()
            == "nan"
        ):

            director = ""


        # -----------------------------------
        # CAST
        # -----------------------------------

        cast = str(
            movies.loc[
                index,
                "Cast"
            ]
        )

        if (
            cast.lower()
            == "nan"
        ):

            cast = ""


        # -----------------------------------
        # ADD MOVIE
        # -----------------------------------

        recommendations.append({

            "title":
                movies.loc[
                    index,
                    "Movie Name"
                ],

            "language":
                movies.loc[
                    index,
                    "Language"
                ],

            "genre":
                movies.loc[
                    index,
                    "Genre"
                ],

            "director":
                director,

            "cast":
                cast,

            "similarity":
                round(
                    item["score"] * 100,
                    2
                ),

            "reasons":
                item["reasons"]

        })


        if len(
            recommendations
        ) == number:

            break


    return recommendations


# -----------------------------------
# TEST
# -----------------------------------

if __name__ == "__main__":

    results = recommend_movies(
        "Remo",
        5
    )

    print(
        "\nRecommendations for Remo:\n"
    )

    for movie in results:

        print(
            movie["title"],
            "-",
            movie["similarity"],
            "%"
        )

        print(
            "Director:",
            movie["director"]
        )

        print(
            "Cast:",
            movie["cast"]
        )

        print(
            "Why:",
            ", ".join(
                movie["reasons"]
            )
        )

        print()