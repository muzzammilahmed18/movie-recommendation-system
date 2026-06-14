import streamlit as st
from recommender import get_recommendations, ratings

st.title("🎬 Movie Recommendation System")
st.write("Get personalized movie recommendations!")

# User ID selector
user_id = st.number_input(
    "Enter User ID", 
    min_value=1, 
    max_value=int(ratings['userId'].max()),
    value=1
)

# Number of recommendations
top_n = st.slider("How many recommendations?", 5, 20, 10)

# Button to get recommendations
if st.button("Get Recommendations"):
    st.subheader(f"Top {top_n} Movies for User {user_id}:")
    
    results = get_recommendations(user_id, top_n)
    
    for i, row in results.iterrows():
       st.write(f"🎥 **{row['title']}**")