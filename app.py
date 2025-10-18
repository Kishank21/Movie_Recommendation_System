from flask import Flask, request, jsonify, render_template
import pickle
import pandas as pd

app = Flask(__name__)

#Load pre-trained model
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

#Recommend function
def recommend(movie):
    movie = movie.lower().strip()
    matches = movies[movies['title'].str.lower() == movie]
    if matches.empty:
        return []
    index = matches.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in distances:
        title = movies.iloc[i[0]].title
        recommended_movies.append({'title': title})
    return recommended_movies

#Flask routes
@app.route('/')
def home():
    movie_titles = movies['title'].values
    return render_template('index.html', movie_titles=movie_titles)

@app.route('/recommend', methods=['POST'])
def recommend_api():
    data = request.json
    movie = data['movie']
    results = recommend(movie)
    return jsonify(results)

#Run the Flask App
if __name__ == '__main__':
    app.run(debug=True)
