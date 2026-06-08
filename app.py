import streamlit as st
import pickle
import os

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 Content-Based Movie Recommendation System")

if not os.path.exists('similarity.pkl'):
    st.error(
        "**similarity.pkl not found.**\n\n"
        "Run `Movie Recommendation System with Machine Learning.ipynb` first (all cells) "
        "to generate the similarity matrix, then restart the app."
    )
    st.stop()

@st.cache_resource
def load_data():
    movies = pickle.load(open('movies.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity

movies, similarity = load_data()

def recommend(movie_title):
    idx = movies[movies['title'].str.lower() == movie_title.lower()].index[0]
    distances = list(enumerate(similarity[idx]))
    top_movies = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]
    return [movies.iloc[i[0]].title for i in top_movies]

selected_movie = st.selectbox("Choose a movie:", movies['title'].values)

if st.button("Show Recommendations"):
    recommendations = recommend(selected_movie)
    st.subheader("You might also like:")
    for movie in recommendations:
        st.write("🎞️", movie)
