import streamlit as st

from recommender import (
    recommend,
    get_movie_titles
)


st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬"
)


st.title("🎬 Movie Recommendation System")

st.write(
    "Enter a movie you like and discover similar movies."
)


# =========================================================
# MOVIE SELECTION
# =========================================================

movie_titles = get_movie_titles()


movie = st.selectbox(
    "🎥 Select a movie",
    movie_titles
)


# =========================================================
# RECOMMEND
# =========================================================

if st.button("🍿 Recommend Movies"):

    with st.spinner(
        "Finding similar movies..."
    ):

        results = recommend(
            movie,
            5
        )


    if results:

        st.subheader(
            "🍿 You might also like:"
        )

        for i, result in enumerate(
            results,
            1
        ):

            st.markdown(
                f"### {i}. {result['title']}"
            )

            col1, col2 = st.columns(
                [1, 3]
            )


            with col1:

                if result["poster"]:

                    st.image(
                        result["poster"],
                        width=130
                    )


            with col2:

                st.write(
                    f"**Genres:** "
                    f"{result['genres']}"
                )

                st.write(
                    f"⭐ **Rating:** "
                    f"{result['rating']:.1f}/10"
                )

                st.write(
                    f"🎯 **Similarity:** "
                    f"{result['similarity']:.2%}"
                )

            st.divider()

    else:

        st.error(
            "Movie not found."
        )