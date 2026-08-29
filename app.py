import streamlit as st

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬"
)

st.title("🎬 Movie Recommendation System")

st.success("Streamlit app is running successfully!")

st.write("Testing recommender import...")

try:
    from recommender import recommend
    st.success("✅ recommender.py imported successfully!")
except Exception as e:
    st.error("❌ recommender.py failed to import")
    st.exception(e)