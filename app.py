import streamlit as st
import pandas as pd
import requests
import pickle

with open('movie_data.pkl','rb') as file:
    movies, cosine_sim = pickle.load(file)

def get_recommendations(title,cosine_sim=cosine_sim):
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]
    movie_indices = [i[0] for i in sim_scores]
    return movies[['title', 'movie_id']].iloc[movie_indices]

# def fetch_poster(movie_id):
#     token = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJjYTcxM2ZkYTFkZTE0MTY4YmQyNDNjNTY0MWRkOGIyMiIsIm5iZiI6MTc4MDAzMTM1NS41NjQsInN1YiI6IjZhMTkxZjdiYTlmMDUyOTFiZTc0NTAyOCIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.dw5FOUhdUQd_s8PYun5NuKATBrJp2UVDwED2Z0kwghQ"
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}"
#     headers = {
#         "accept": "application/json",
#         "Authorization": f"Bearer {token}"
#     }
#     response = requests.get(url, headers=headers)
#     data = response.json()
#     poster_path = data.get('poster_path')
#     full_path = f"https://image.tmdb.org/t/p/w500{poster_path}"
#     return full_path



def fetch_poster(movie_id):
    token = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJjYTcxM2ZkYTFkZTE0MTY4YmQyNDNjNTY0MWRkOGIyMiIsIm5iZiI6MTc4MDAzMTM1NS41NjQsInN1YiI6IjZhMTkxZjdiYTlmMDUyOTFiZTc0NTAyOCIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.dw5FOUhdUQd_s8PYun5NuKATBrJp2UVDwED2Z0kwghQ"
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {token}"
    }
    for attempt in range(3):  # retry up to 3 times
        try:
            import time
            time.sleep(4)
            response = requests.get(url, headers=headers, timeout=10)
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
        except:
            time.sleep(2)  # wait longer before retrying
    return "https://via.placeholder.com/500x750?text=No+Poster"

st.title('Movie Recommendation System')

selected_movie = st.selectbox('Select a movie', movies['title'].values)

if st.button('Recommend'):
    recommendations = get_recommendations(selected_movie)
    st.write('Top 10 Recommended Movies:')

    for i in range(0,10,5):
        cols = st.columns(5)
        for col,j in zip(cols,range(i,i+5)):
            if j < len(recommendations):
                movie_title = recommendations.iloc[j]['title']
                movie_id = recommendations.iloc[j]['movie_id']
                
                poster_url = fetch_poster(movie_id)
                with col:
                    st.image(poster_url,width=130)
                    st.write(movie_title)