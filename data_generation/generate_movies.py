import pandas as pd
import random

# ---------------------------------------------------
# SAMPLE VALUES
# ---------------------------------------------------

genres = [

    "Action",
    "Comedy",
    "Drama",
    "Thriller",
    "Sci-Fi",
    "Horror",
    "Romance",
    "Documentary"

]

languages = [

    "English",
    "Hindi",
    "Tamil",
    "Telugu",
    "Spanish"

]

movie_titles = [

    "Dark Horizon",
    "Lost Empire",
    "Cyber City",
    "Silent Storm",
    "Final Mission",
    "Broken Dreams",
    "Mystic River",
    "Shadow Hunter",
    "Infinite Loop",
    "Last Kingdom"

]

# ---------------------------------------------------
# GENERATE MOVIES
# ---------------------------------------------------

movies = []

for i in range(1, 201):

    movie = {

        "movie_id":
            f"M{i}",

        "title":
            random.choice(movie_titles)
            + f" {i}",

        "genre":
            random.choice(genres),

        "language":
            random.choice(languages),

        "release_year":
            random.randint(2000, 2025),

        "duration_mins":
            random.randint(80, 180),

        "rating":
            round(random.uniform(1, 5), 1)

    }

    movies.append(movie)

# ---------------------------------------------------
# CREATE DATAFRAME
# ---------------------------------------------------

df = pd.DataFrame(movies)

# ---------------------------------------------------
# SAVE CSV
# ---------------------------------------------------

output_path = (

    "ai_ott_analytics_platform/"
    "datasets/raw/movies/movies.csv"

)

df.to_csv(

    output_path,

    index=False
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

print("\n✅ Movies dataset created successfully!\n")

print(df.head())

# python ai_ott_analytics_platform/data_generation/generate_movies.py