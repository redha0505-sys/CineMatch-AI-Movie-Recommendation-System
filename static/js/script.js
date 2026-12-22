// ========================================
// CINEMATCH
// ========================================

let movieNames = [];


// ========================================
// HTML ELEMENTS
// ========================================

const movieInput =
    document.getElementById("movieInput");

const suggestions =
    document.getElementById("suggestions");

const results =
    document.getElementById("results");

const recommendationTitle =
    document.getElementById(
        "recommendationTitle"
    );

const recommendButton =
    document.getElementById(
        "recommendButton"
    );

const surpriseButton =
    document.getElementById(
        "surpriseButton"
    );

const clearButton =
    document.getElementById(
        "clearButton"
    );


// ========================================
// LOAD MOVIES
// ========================================

async function loadMovieNames() {

    try {

        const response =
            await fetch("/movies");

        if (!response.ok) {

            throw new Error(
                "Unable to load movies"
            );

        }

        movieNames =
            await response.json();

        console.log(
            "Movies loaded:",
            movieNames.length
        );

    }

    catch (error) {

        console.error(
            "Movie loading error:",
            error
        );

    }

}


// ========================================
// SEARCH SUGGESTIONS
// ========================================

function showSuggestions() {

    const text =
        movieInput.value
            .trim()
            .toLowerCase();


    suggestions.innerHTML = "";


    if (!text) {

        suggestions.style.display =
            "none";

        return;

    }


    const startsWithMatches =
        movieNames.filter(
            function(movie) {

                return movie
                    .toLowerCase()
                    .startsWith(text);

            }
        );


    const containsMatches =
        movieNames.filter(
            function(movie) {

                return (
                    !movie
                        .toLowerCase()
                        .startsWith(text)

                    &&

                    movie
                        .toLowerCase()
                        .includes(text)
                );

            }
        );


    const matches = [
        ...startsWithMatches,
        ...containsMatches
    ].slice(0, 8);


    if (matches.length === 0) {

        suggestions.style.display =
            "none";

        return;

    }


    matches.forEach(
        function(movie) {

            const item =
                document.createElement(
                    "div"
                );


            item.className =
                "suggestion-item";


            item.textContent =
                movie;


            item.addEventListener(
                "click",
                function() {

                    movieInput.value =
                        movie;

                    suggestions.style.display =
                        "none";

                }
            );


            suggestions.appendChild(
                item
            );

        }
    );


    suggestions.style.display =
        "block";

}


// ========================================
// ESCAPE HTML
// ========================================

function escapeHTML(text) {

    const div =
        document.createElement(
            "div"
        );


    div.textContent =
        text;


    return div.innerHTML;

}


// ========================================
// CREATE POSTER IMAGE
// ========================================

function displayPoster(
    posterArea,
    posterURL,
    movieTitle
) {

    posterArea.innerHTML =
        "";


    const image =
        document.createElement(
            "img"
        );


    image.src =
        posterURL;


    image.alt =
        movieTitle
        +
        " movie poster";


    image.loading =
        "lazy";


    image.referrerPolicy =
        "no-referrer";


    image.onload =
        function() {

            console.log(
                "Poster displayed:",
                movieTitle
            );

        };


    image.onerror =
        function() {

            console.log(
                "Poster image failed:",
                movieTitle
            );


            createPosterFallback(
                posterArea,
                movieTitle
            );

        };


    posterArea.appendChild(
        image
    );


    setTimeout(
        function() {

            if (
                !image.complete
            ) {

                createPosterFallback(
                    posterArea,
                    movieTitle
                );

            }

        },
        8000
    );

}


// ========================================
// POSTER FALLBACK
// ========================================

function createPosterFallback(
    posterArea,
    movieTitle
) {

    posterArea.innerHTML = `

        <div class="poster-fallback">

            🎬

            <span>
                ${escapeHTML(movieTitle)}
            </span>

        </div>

    `;

}


// ========================================
// GET POSTER
// ========================================

async function getPoster(
    movieTitle
) {

    try {

        const response =
            await fetch(
                "/poster?title="
                +
                encodeURIComponent(
                    movieTitle
                )
            );


        if (!response.ok) {

            return "";

        }


        const data =
            await response.json();


        return data.poster || "";

    }

    catch (error) {

        console.error(
            "Poster error:",
            error
        );

        return "";

    }

}


// ========================================
// SHOW ERROR
// ========================================

function showError(message) {

    recommendationTitle.textContent =
        "Movie Recommendations";


    results.innerHTML = `

        <div class="empty-message">

            <div class="loading-icon">
                ⚠️
            </div>

            <h3>
                ${escapeHTML(message)}
            </h3>

        </div>

    `;

}


// ========================================
// GET RECOMMENDATIONS
// ========================================

async function getRecommendations() {

    const movieName =
        movieInput.value.trim();


    suggestions.style.display =
        "none";


    if (!movieName) {

        showError(
            "Please enter a movie name."
        );

        return;

    }


    // ====================================
    // LOADING
    // ====================================

    recommendationTitle.textContent =
        "Finding movies similar to "
        +
        movieName;


    results.innerHTML = `

        <div class="empty-message">

            <div class="loading-icon">
                🎬
            </div>

            <h3>
                Finding recommendations...
            </h3>

            <p>
                CineMatch is analyzing
                the movies.
            </p>

        </div>

    `;


    try {

        // =================================
        // FLASK RECOMMENDATION REQUEST
        // =================================

        const response =
            await fetch(
                "/recommend",
                {

                    method: "POST",

                    headers: {

                        "Content-Type":
                            "application/json"

                    },

                    body:
                        JSON.stringify({

                            movie:
                                movieName

                        })

                }
            );


        if (!response.ok) {

            throw new Error(
                "Server error"
            );

        }


        const data =
            await response.json();


        console.log(
            "Recommendation data:",
            data
        );


        // =================================
        // ERROR
        // =================================

        if (data.error) {

            showError(
                data.error
            );

            return;

        }


        if (
            !data.recommendations
            ||
            data.recommendations.length === 0
        ) {

            showError(
                "No recommendations found."
            );

            return;

        }


        // =================================
        // TITLE
        // =================================

        recommendationTitle.textContent =
            "Movies similar to "
            +
            data.movie.title;


        results.innerHTML =
            "";


        // =================================
        // CREATE ALL CARDS
        // =================================

        for (
            let index = 0;
            index <
            data.recommendations.length;
            index++
        ) {

            const movie =
                data.recommendations[index];


            // --------------------------------
            // CARD
            // --------------------------------

            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "movie-card";


            // --------------------------------
            // REASONS
            // --------------------------------

            let reasonsHTML =
                "";


            if (
                movie.reasons
                &&
                movie.reasons.length > 0
            ) {

                movie.reasons.forEach(
                    function(reason) {

                        reasonsHTML += `

                            <div class="reason">

                                ✓
                                ${escapeHTML(
                                    reason
                                )}

                            </div>

                        `;

                    }
                );

            }


            // --------------------------------
            // DIRECTOR
            // --------------------------------

            let directorHTML =
                "";


            if (
                movie.director
                &&
                String(
                    movie.director
                ).trim()
                &&
                String(
                    movie.director
                ).toLowerCase()
                !==
                "nan"
            ) {

                directorHTML = `

                    <p>

                        <strong>
                            Director:
                        </strong>

                        ${escapeHTML(
                            String(
                                movie.director
                            )
                        )}

                    </p>

                `;

            }


            // --------------------------------
            // CAST
            // --------------------------------

            let castHTML =
                "";


            if (
                movie.cast
                &&
                String(
                    movie.cast
                ).trim()
                &&
                String(
                    movie.cast
                ).toLowerCase()
                !==
                "nan"
            ) {

                castHTML = `

                    <p>

                        <strong>
                            Cast:
                        </strong>

                        ${escapeHTML(
                            String(
                                movie.cast
                            )
                        )}

                    </p>

                `;

            }


            // --------------------------------
            // CARD HTML
            // --------------------------------

            card.innerHTML = `

                <div class="movie-poster">

                    <div class="poster-loading">

                        🎬

                        <small>
                            FINDING POSTER...
                        </small>

                    </div>

                </div>


                <div class="movie-info">


                    <div class="movie-number">

                        #${index + 1}

                    </div>


                    <h3>

                        ${escapeHTML(
                            movie.title
                        )}

                    </h3>


                    <p>

                        <strong>
                            Language:
                        </strong>

                        ${escapeHTML(
                            String(
                                movie.language
                            )
                        )}

                    </p>


                    <p>

                        <strong>
                            Genre:
                        </strong>

                        ${escapeHTML(
                            String(
                                movie.genre
                                ||
                                "Not available"
                            )
                        )}

                    </p>


                    ${directorHTML}


                    ${castHTML}


                    <div class="similarity">

                        ${movie.similarity}%

                        <span>
                            Match
                        </span>

                    </div>


                    <div class="recommendation-reason">

                        <div class="reason-title">

                            💡 Why recommended?

                        </div>


                        ${reasonsHTML}

                    </div>


                </div>

            `;


            results.appendChild(
                card
            );


            // --------------------------------
            // GET POSTER
            // --------------------------------

            const posterURL =
                await getPoster(
                    movie.title
                );


            const posterArea =
                card.querySelector(
                    ".movie-poster"
                );


            if (posterURL) {

                displayPoster(
                    posterArea,
                    posterURL,
                    movie.title
                );

            }

            else {

                createPosterFallback(
                    posterArea,
                    movie.title
                );

            }

        }

    }

    catch (error) {

        console.error(
            "Recommendation error:",
            error
        );


        showError(
            "Unable to connect to the recommendation system."
        );

    }

}


// ========================================
// SURPRISE ME
// ========================================

function surpriseMe() {

    if (
        movieNames.length === 0
    ) {

        alert(
            "Movie data is still loading."
        );

        return;

    }


    const randomIndex =
        Math.floor(
            Math.random()
            *
            movieNames.length
        );


    movieInput.value =
        movieNames[randomIndex];


    suggestions.style.display =
        "none";


    getRecommendations();

}


// ========================================
// CLEAR
// ========================================

function clearSearch() {

    movieInput.value =
        "";


    suggestions.innerHTML =
        "";


    suggestions.style.display =
        "none";


    recommendationTitle.textContent =
        "Search for a movie to discover similar movies.";


    results.innerHTML = `

        <div class="empty-message">

            <div class="loading-icon">
                🎬
            </div>

            <h3>
                Your recommendations will appear here
            </h3>

            <p>
                Search for a movie above to get started.
            </p>

        </div>

    `;


    movieInput.focus();

}


// ========================================
// BUTTON EVENTS
// ========================================

if (recommendButton) {

    recommendButton.addEventListener(
        "click",
        getRecommendations
    );

}


if (surpriseButton) {

    surpriseButton.addEventListener(
        "click",
        surpriseMe
    );

}


if (clearButton) {

    clearButton.addEventListener(
        "click",
        clearSearch
    );

}


// ========================================
// INPUT EVENTS
// ========================================

if (movieInput) {

    movieInput.addEventListener(
        "input",
        showSuggestions
    );


    movieInput.addEventListener(
        "keydown",
        function(event) {

            if (
                event.key === "Enter"
            ) {

                event.preventDefault();

                getRecommendations();

            }


            if (
                event.key === "Escape"
            ) {

                suggestions.style.display =
                    "none";

            }

        }
    );

}


// ========================================
// CLICK OUTSIDE
// ========================================

document.addEventListener(
    "click",
    function(event) {

        const searchWrapper =
            document.querySelector(
                ".search-wrapper"
            );


        if (
            searchWrapper
            &&
            !searchWrapper.contains(
                event.target
            )
        ) {

            suggestions.style.display =
                "none";

        }

    }
);


// ========================================
// START APPLICATION
// ========================================

loadMovieNames();


console.log(
    "CineMatch loaded successfully!"
);