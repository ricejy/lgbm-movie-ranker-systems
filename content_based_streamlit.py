import streamlit as st
import pickle
import requests

movies_clean = pickle.load(open('movies_clean.pkl', 'rb'))
sim_data = pickle.load(open('sim_data.pkl', 'rb'))

st.header('Movie Recommender System from TMDB')
selected_movie_name = st.selectbox('Select a movie', movies_clean['title'])

def recommender(movie_name):
    movie_index = movies_clean[movies_clean['title'] == movie_name].index[0]
    sorted_movies_list = sorted(list(enumerate(sim_data[movie_index])), key=lambda x: x[1], reverse=True)
    rec_movie_list = []
    rec_movie_ids = []
    for i in sorted_movies_list[1:6]:
        rec_movie_list.append(movies_clean.iloc[i[0]].title)
        rec_movie_ids.append(movies_clean.iloc[i[0]].id)
    return rec_movie_list, rec_movie_ids

def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=484f1e528b0330636ba7aed5cb486d6b&language=en-US'.format(movie_id))
    data = response.json()
    return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

if st.button('Show Recommendations'):
    recommendations, recommendations_ids = recommender(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.image(fetch_poster(recommendations_ids[0]))
        st.text(recommendations[0])
    with col2:
        st.image(fetch_poster(recommendations_ids[1]))
        st.text(recommendations[1])
    with col3:
        st.image(fetch_poster(recommendations_ids[2]))
        st.text(recommendations[2])
    with col4:
        st.image(fetch_poster(recommendations_ids[3]))
        st.text(recommendations[3])
    with col5:
        st.image(fetch_poster(recommendations_ids[4]))
        st.text(recommendations[4])