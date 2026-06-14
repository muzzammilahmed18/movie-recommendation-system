import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load ratings
ratings = pd.read_csv(
    'u.data',
    sep='\t',
    names=['userId', 'movieId', 'rating', 'timestamp']
)

# Load movies
movies = pd.read_csv(
    'u.item',
    sep='|',
    encoding='latin-1',
    usecols=[0, 1],
    names=['movieId', 'title']
)

# Create user-movie matrix
matrix = ratings.pivot_table(
    index='userId', 
    columns='movieId', 
    values='rating'
)

# Fill empty ratings with 0
matrix_filled = matrix.fillna(0)

# Calculate similarity between users
user_similarity = cosine_similarity(matrix_filled)
user_sim_df = pd.DataFrame(
    user_similarity,
    index=matrix.index,
    columns=matrix.index
)

def get_recommendations(user_id, top_n=10):
    # Get similar users
    similar_users = user_sim_df[user_id].sort_values(ascending=False)
    similar_users = similar_users.drop(user_id)  # remove self
    
    # Get top 10 similar users
    top_users = similar_users.head(10).index
    
    # Movies already watched by target user
    watched = matrix.loc[user_id].dropna().index
    
    # Get movies rated by similar users
    similar_ratings = matrix.loc[top_users]
    
    # Average rating per movie from similar users
    avg_ratings = similar_ratings.mean(axis=0)
    
    # Remove already watched movies
    recommendations = avg_ratings.drop(
        index=[m for m in watched if m in avg_ratings.index]
    )
    
    # Get top N movie IDs
    top_movies = recommendations.nlargest(top_n).index
    
    # Get movie titles
    result = movies[movies['movieId'].isin(top_movies)][['title']]
    return result