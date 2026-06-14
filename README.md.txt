MOVIE RECOMMENDATION SYSTEM
===========================

WHAT THIS PROJECT DOES
-----------------------
This project recommends movies to users based on what similar users have watched and rated.
It uses collaborative filtering with cosine similarity to find similar users and suggest movies.


TOOLS AND LIBRARIES USED
-------------------------
- Python 3.10+
- Pandas (data loading and manipulation)
- Scikit-learn (cosine similarity)
- NumPy (matrix calculations)
- Streamlit (web UI)


DATASET USED
------------
MovieLens 100K Dataset
Downloaded from: grouplens.org/datasets/movielens/
Files used: u.data, u.item


PROJECT FOLDER STRUCTURE
-------------------------
recommendation_system/
    venv/
    u.data
    u.item
    recommender.py
    app.py


HOW TO RUN
----------
1. Open terminal in project folder
2. Activate virtual environment:
   venv\Scripts\activate
3. Run the app:
   streamlit run app.py
4. Browser will open at localhost:8501


HOW TO USE THE APP
------------------
1. Enter a User ID (between 1 and 943)
2. Select how many recommendations you want using the slider
3. Click "Get Recommendations" button
4. App will show a list of recommended movies for that user


HOW IT WORKS
------------
1. Loads ratings and movie data from u.data and u.item files
2. Creates a user-movie matrix (users as rows, movies as columns)
3. Calculates cosine similarity between all users
4. Finds top 10 users similar to the selected user
5. Gets movies those similar users rated highly
6. Removes movies already watched by selected user
7. Returns top N movie recommendations


ERRORS AND FIXES
----------------
- ModuleNotFoundError: Make sure venv is activated and run pip install again
- FileNotFoundError: Make sure u.data and u.item are in project folder
- KeyError userId: Check column names inside u.data file
- Port already in use: Run streamlit run app.py --server.port 8502