import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading dataset...")
movies = pd.read_csv('tmdb_5000_movies.csv')

# Keep essential columns and clean data
movies = movies[['id', 'title', 'overview', 'genres']].dropna()
movies['tags'] = movies['overview'] + " " + movies['genres']

new_df = movies[['id', 'title', 'tags']]

# Convert text to vectors
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()

# Calculate cosine similarity
similarity = cosine_similarity(vectors)

# Recommend function
def recommend(movie):
    if movie not in new_df['title'].values:
        print(f"'{movie}' not found in dataset.")
        return
    movie_index = new_df[new_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    print(f"\n🎬 Top 5 movies similar to '{movie}':\n")
    for i in movies_list:
        print(f"- {new_df.iloc[i[0]].title}")

if __name__ == "__main__":
    print("\n===== Movie Recommendation System =====")
    movie_name = input("Enter a movie name: ")
    recommend(movie_name)
