import ast
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =========================================================
# LOAD DATA
# =========================================================

movies = pd.read_csv(
    "movies_metadata.csv",
    low_memory=False
)

links = pd.read_csv(
    "links_small.csv"
)

ratings = pd.read_csv(
    "ratings_small.csv"
)


# =========================================================
# CLEAN IDs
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
# MOVIE DATA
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
# CONTENT-BASED MODEL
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


# =========================================================
# IMPORTANT:
# We DO NOT calculate the full cosine_similarity matrix.
# It can consume huge amounts of memory.
# =========================================================


# =========================================================
# MOVIE TITLES
# =========================================================

def get_movie_titles():

    return sorted(
        movie_data["title"]
        .dropna()
        .unique()
        .tolist()
    )


# =========================================================
# GET GENRES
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
            if isinstance(genre, dict)
            and "name" in genre
        ]

        if genres:
            return ", ".join(genres)

    except Exception:
        pass

    return "Unknown"


# =========================================================
# FIND MOVIE
# =========================================================

def find_movie(title):

    matches = movie_data[
        movie_data["title"]
        .fillna("")
        .str.lower()
        == title.lower()
    ]

    if matches.empty:
        return None

    return matches.iloc[0]


# =========================================================
# CONTENT RECOMMENDATIONS
# =========================================================

def content_recommend(
    movie_title,
    number=5
):

    selected = find_movie(
        movie_title
    )

    if selected is None:
        return []

    movie_index = movies[
        movies["id"] == int(
            selected["id"]
        )
    ].index

    if len(movie_index) == 0:
        return []

    index = movie_index[0]

    # Calculate similarity ONLY for the
    # selected movie instead of the entire matrix.

    similarities = cosine_similarity(
        genre_matrix[index],
        genre_matrix
    ).flatten()

    similar_indices = similarities.argsort()[
        ::-1
    ]

    results = []

    for i in similar_indices:

        if i == index:
            continue

        row = movies.iloc[i]

        title = row["title"]

        if pd.isna(title):
            continue

        # Find MovieLens ID
        link_match = links[
            links["tmdbId"]
            == int(row["id"])
        ]

        if link_match.empty:
            continue

        movie_id = link_match.iloc[0][
            "movieId"
        ]

        results.append({

            "movieId": int(movie_id),

            "title": title,

            "genres": get_genres(
                row["genres"]
            ),

            "rating": float(
                row["vote_average"]
            )
            if pd.notna(row["vote_average"])
            else 0,

            "poster": (
                "https://image.tmdb.org/t/p/w500"
                + str(row["poster_path"])
            )
            if pd.notna(row["poster_path"])
            else None,

            "similarity": float(
                similarities[i]
            )
        })

        if len(results) >= number:
            break

    return results


# =========================================================
# MAIN RECOMMENDER
# =========================================================

def recommend(
    movie_title,
    number=5
):

    return content_recommend(
        movie_title,
        number
    )