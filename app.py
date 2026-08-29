import streamlit as st
from recommender import recommend, get_movie_titles


st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommender")
st.write("Choose a movie you like and discover similar movies.")


# Get movie titles
movie_titles = get_movie_titles()


# Movie dropdown
movie = st.selectbox(
    "🎥 Choose a movie",
    movie_titles
)


# Recommendation button
if st.button(
    "🍿 Get Recommendations",
    use_container_width=True
):

    with st.spinner("Finding similar movies..."):

        results = recommend(movie, 5)


    if results:

        st.subheader(
            f"🍿 Because you liked **{movie}**"
        )

        columns = st.columns(5)

        for i, result in enumerate(results):

            with columns[i]:

                # Poster
                if result["poster"]:

                    st.image(
                        result["poster"],
                        use_container_width=True
                    )

                else:

                    st.markdown("🎬")

                # Title
                st.markdown(
                    f"### {result['title']}"
                )

                # Rating
                st.write(
                    f"⭐ {result['rating']:.1f}/10"
                )

                # Genre
                st.write(
                    f"🎭 {result['genres']}"
                )

                # Similarity
                st.caption(
                    f"Similarity: {result['similarity']:.2f}"
                )

    else:

        st.error(
            "No recommendations found for this movie."
        )