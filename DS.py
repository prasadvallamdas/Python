movies = {
    "Sinners": 4.4,
    "F1": 4.6,
    "Michael": 3.8
}
print("Movie Ratings")

for movie, rating in movies.items():
    print(movie, "-", rating)

# Finding highest rated movie
best_movie = max(movies, key=movies.get)

print("\nTop Rated Movie:", best_movie)


#Output:
"""  Movie Ratings
Sinners - 4.4
F1 - 4.6
Michael - 3.8

Top Rated Movie: F1  """