import ast

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =========================================================
# 1. LOAD DATA
# =========================================================

movies = pd.read_csv(
    "movies_metadata.csv",
    low_memory=False
)

ratings = pd.read_csv(
    "ratings_small.csv"
)

links = pd.read_csv(
    "links_small.csv"
)


# =========================================================
# 2. CLEAN MOVIE DATA
# =========================================================

movies["id"] = pd.to_numeric(
    movies["id"],
    errors="coerce"
)

movies = movies.dropna(
    subset=["id"]
).copy()

movies["id"] = movies["id"].astype(int)


links["tmdbId"] = pd.to_numeric(
    links["tmdbId"],
    errors="coerce"
)

links = links.dropna(
    subset=["tmdbId"]
).copy()

links["tmdbId"] = links["tmdbId"].astype(int)


# =========================================================
# 3. CONNECT MOVIELENS IDs TO TMDB IDs
# =========================================================

movie_data = links.merge(
    movies[
        [
            "id",
            "title"
        ]
    ],
    left_on="tmdbId",
    right_on="id",
    how="inner"
)


# =========================================================
# 4. COLLABORATIVE FILTERING
# =========================================================

user_movie = ratings.pivot_table(
    index="userId",
    columns="movieId",
    values="rating",
    fill_value=0
)

print(
    "User-movie matrix:",
    user_movie.shape
)


movie_similarity = cosine_similarity(
    user_movie.T
)

movie_ids = user_movie.columns.tolist()

movie_index = {
    movie_id: index
    for index, movie_id
    in enumerate(movie_ids)
}


# =========================================================
# 5. CONTENT-BASED FILTERING
# =========================================================

movies["genres"] = movies[
    "genres"
].fillna("")


tfidf = TfidfVectorizer(
    stop_words="english"
)


genre_matrix = tfidf.fit_transform(
    movies["genres"]
)


content_similarity = cosine_similarity(
    genre_matrix
)


# =========================================================
# 6. MOVIE TITLES FOR DROPDOWN
# =========================================================

def get_movie_titles():

    return sorted(
        movie_data["title"]
        .dropna()
        .unique()
        .tolist()
    )


# =========================================================
# 7. GET MOVIE METADATA
# =========================================================

def get_movie_metadata(movie_id):

    result = movie_data[
        movie_data["movieId"] == movie_id
    ]

    if result.empty:
        return None

    row = result.iloc[0]

    metadata = movies[
        movies["id"] == int(row["id"])
    ]

    if metadata.empty:
        return None

    return metadata.iloc[0]


# =========================================================
# 8. GET GENRES
# =========================================================

def get_genres(value):

    if pd.isna(value):
        return "Unknown"

    try:

        genre_list = ast.literal_eval(
            value
        )

        genres = [
            genre["name"]
            for genre in genre_list
            if "name" in genre
        ]

        if genres:
            return ", ".join(genres)

    except:
        pass

    return "Unknown"


# =========================================================
# 9. CONTENT-BASED RECOMMENDATIONS
# =========================================================

def content_recommend(
    movie_title,
    number=5
):

    matches = movies[
        movies["title"]
        .fillna("")
        .str.lower()
        == movie_title.lower()
    ]

    if matches.empty:
        return []

    index = matches.index[0]

    scores = list(
        enumerate(
            content_similarity[index]
        )
    )

    scores.sort(
        key=lambda x: x[1],
        reverse=True
    )

    results = []

    for i, score in scores[1:]:

        row = movies.iloc[i]

        title = row["title"]

        if pd.isna(title):
            continue

        results.append({
            "title": title,
            "similarity": float(score)
        })

        if len(results) >= number:
            break

    return results


# =========================================================
# 10. MAIN RECOMMENDER
# =========================================================

def recommend(
    movie_title,
    number=5
):

    # -----------------------------------------------------
    # Find selected movie
    # -----------------------------------------------------

    matches = movie_data[
        movie_data["title"]
        .fillna("")
        .str.lower()
        == movie_title.lower()
    ]

    if matches.empty:
        return []

    selected = matches.iloc[0]

    movie_id = selected["movieId"]

    # -----------------------------------------------------
    # Check collaborative filtering
    # -----------------------------------------------------

    collaborative_results = {}

    if movie_id in movie_index:

        index = movie_index[movie_id]

        scores = list(
            enumerate(
                movie_similarity[index]
            )
        )

        scores.sort(
            key=lambda x: x[1],
            reverse=True
        )

        for i, score in scores[1:]:

            recommended_id = movie_ids[i]

            collaborative_results[
                recommended_id
            ] = float(score)


    # -----------------------------------------------------
    # Content similarity
    # -----------------------------------------------------

    content_results = {}

    content_matches = movies[
        movies["id"] == int(selected["id"])
    ]

    if not content_matches.empty:

        content_index = content_matches.index[0]

        scores = list(
            enumerate(
                content_similarity[
                    content_index
                ]
            )
        )

        scores.sort(
            key=lambda x: x[1],
            reverse=True
        )

        for i, score in scores[1:]:

            row = movies.iloc[i]

            tmdb_id = row["id"]

            link_match = links[
                links["tmdbId"] == int(tmdb_id)
            ]

            if link_match.empty:
                continue

            recommended_id = (
                link_match.iloc[0]["movieId"]
            )

            content_results[
                recommended_id
            ] = float(score)


    # -----------------------------------------------------
    # Combine scores
    # -----------------------------------------------------

    all_movie_ids = set(
        collaborative_results.keys()
    ) | set(
        content_results.keys()
    )

    combined = []

    for recommended_id in all_movie_ids:

        collaborative_score = (
            collaborative_results
            .get(recommended_id, 0)
        )

        content_score = (
            content_results
            .get(recommended_id, 0)
        )

        # 70% collaborative
        # 30% content
        final_score = (
            0.7 * collaborative_score
            +
            0.3 * content_score
        )

        combined.append(
            (
                recommended_id,
                final_score
            )
        )


    # Highest score first
    combined.sort(
        key=lambda x: x[1],
        reverse=True
    )


    # -----------------------------------------------------
    # Build final results
    # -----------------------------------------------------

    recommendations = []

    for recommended_id, final_score in combined:

        metadata = get_movie_metadata(
            recommended_id
        )

        if metadata is None:
            continue

        title = metadata["title"]

        if pd.isna(title):
            continue

        # Genres
        genres = get_genres(
            metadata["genres"]
        )

        # Rating
        rating = metadata["vote_average"]

        if pd.isna(rating):
            rating = 0

        # Poster
        poster_path = metadata[
            "poster_path"
        ]

        if pd.isna(poster_path):

            poster = None

        else:

            poster = (
                "https://image.tmdb.org/t/p/w500"
                + str(poster_path)
            )

        recommendations.append({

            "title": title,

            "genres": genres,

            "rating": float(rating),

            "poster": poster,

            "similarity": float(
                final_score
            )
        })


        if len(recommendations) >= number:
            break


    return recommendations