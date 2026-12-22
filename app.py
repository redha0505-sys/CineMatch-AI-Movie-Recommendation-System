from flask import Flask, render_template, request, jsonify
from recommend import recommend_movies

import pandas as pd
import requests
from urllib.parse import quote


# ========================================
# FLASK APP
# ========================================

app = Flask(__name__)


# ========================================
# LOAD MOVIE DATA
# ========================================

movies = pd.read_csv(
    "dataset/movie_data.csv"
)


# ========================================
# MOVIE NAMES
# ========================================

movie_names = (
    movies["Movie Name"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


# ========================================
# HOME PAGE
# ========================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ========================================
# MOVIE LIST
# ========================================

@app.route("/movies")
def get_movies():

    return jsonify(
        movie_names
    )


# ========================================
# GET MOVIE POSTER
# ========================================

@app.route("/poster")
def get_poster():

    movie_title = request.args.get(
        "title",
        ""
    ).strip()


    # ------------------------------------
    # Check empty title
    # ------------------------------------

    if not movie_title:

        return jsonify({
            "poster": ""
        })


    try:

        # --------------------------------
        # IMDb suggestion API
        # --------------------------------

        imdb_url = (
            "https://v3.sg.media-imdb.com/"
            "suggestion/titles/x/"
            + quote(movie_title)
            + ".json"
        )


        # --------------------------------
        # Request IMDb
        # --------------------------------

        response = requests.get(

            imdb_url,

            timeout=10,

            headers={
                "User-Agent":
                    "Mozilla/5.0"
            }

        )


        print(
            "IMDb status:",
            response.status_code,
            movie_title
        )


        # --------------------------------
        # Check response
        # --------------------------------

        if response.status_code != 200:

            return jsonify({
                "poster": ""
            })


        data = response.json()


        movie_results = data.get(
            "d",
            []
        )


        if not movie_results:

            return jsonify({
                "poster": ""
            })


        # --------------------------------
        # Search exact title
        # --------------------------------

        wanted_title = (
            movie_title
            .lower()
            .strip()
        )


        # =================================
        # EXACT TITLE + POSTER
        # =================================

        for item in movie_results:

            title = str(
                item.get(
                    "l",
                    ""
                )
            ).lower().strip()


            image_data = item.get(
                "i",
                {}
            )


            image_url = image_data.get(
                "imageUrl",
                ""
            )


            qid = str(
                item.get(
                    "qid",
                    ""
                )
            ).lower()


            # Exact title and movie

            if (
                title == wanted_title
                and image_url
                and qid == "movie"
            ):

                print(
                    "Poster found:",
                    movie_title
                )


                return jsonify({
                    "poster":
                        image_url
                })


        # =================================
        # EXACT TITLE + ANY MOVIE TYPE
        # =================================

        for item in movie_results:

            title = str(
                item.get(
                    "l",
                    ""
                )
            ).lower().strip()


            image_data = item.get(
                "i",
                {}
            )


            image_url = image_data.get(
                "imageUrl",
                ""
            )


            if (
                title == wanted_title
                and image_url
            ):

                print(
                    "Poster found:",
                    movie_title
                )


                return jsonify({
                    "poster":
                        image_url
                })


        # =================================
        # CLOSE TITLE MATCH
        # =================================

        for item in movie_results:

            title = str(
                item.get(
                    "l",
                    ""
                )
            ).lower().strip()


            image_data = item.get(
                "i",
                {}
            )


            image_url = image_data.get(
                "imageUrl",
                ""
            )


            qid = str(
                item.get(
                    "qid",
                    ""
                )
            ).lower()


            if (
                image_url
                and qid == "movie"
                and (
                    wanted_title in title
                    or
                    title in wanted_title
                )
            ):

                print(
                    "Close poster found:",
                    movie_title
                )


                return jsonify({
                    "poster":
                        image_url
                })


        # =================================
        # NO POSTER
        # =================================

        print(
            "No poster found:",
            movie_title
        )


        return jsonify({
            "poster": ""
        })


    except Exception as error:

        print(
            "Poster error:",
            movie_title,
            error
        )


        return jsonify({
            "poster": ""
        })


# ========================================
# RECOMMEND MOVIES
# ========================================

@app.route(
    "/recommend",
    methods=["POST"]
)
def recommend():

    # ------------------------------------
    # Get request data
    # ------------------------------------

    data = request.get_json()


    if not data:

        return jsonify({
            "error":
                "Invalid request."
        })


    movie_name = data.get(
        "movie",
        ""
    ).strip()


    # ------------------------------------
    # Empty movie
    # ------------------------------------

    if not movie_name:

        return jsonify({
            "error":
                "Please enter a movie name."
        })


    # ------------------------------------
    # Exact movie search
    # ------------------------------------

    exact_matches = movies[

        movies["Movie Name"]
        .astype(str)
        .str.lower()
        .str.strip()
        ==
        movie_name.lower()

    ]


    # ------------------------------------
    # Partial search
    # ------------------------------------

    if exact_matches.empty:

        matches = movies[

            movies["Movie Name"]
            .astype(str)
            .str.lower()
            .str.contains(
                movie_name.lower(),
                na=False
            )

        ]

    else:

        matches = exact_matches


    # ------------------------------------
    # Movie not found
    # ------------------------------------

    if matches.empty:

        return jsonify({
            "error":
                "Movie not found."
        })


    # ------------------------------------
    # Selected movie
    # ------------------------------------

    movie = matches.iloc[0]


    selected_movie = {

        "title":
            movie["Movie Name"],

        "language":
            movie["Language"],

        "genre":
            movie["Genre"]

    }


    # ------------------------------------
    # Generate recommendations
    # ------------------------------------

    results = recommend_movies(

        movie_name,

        5

    )


    # ------------------------------------
    # No recommendations
    # ------------------------------------

    if not results:

        return jsonify({
            "error":
                "No recommendations found."
        })


    # ------------------------------------
    # Send results
    # ------------------------------------

    return jsonify({

        "movie":
            selected_movie,

        "recommendations":
            results

    })


# ========================================
# START SERVER
# ========================================

if __name__ == "__main__":

    print(
        "======================================"
    )

    print(
        "       CINEMATCH AI STARTED"
    )

    print(
        "======================================"
    )

    print(
        "Movies loaded:",
        len(movie_names)
    )

    print(
        "Server:"
    )

    print(
        "http://127.0.0.1:5000"
    )

    print(
        "======================================"
    )


    app.run(
        debug=True
    )