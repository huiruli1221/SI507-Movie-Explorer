
import csv

# Load movie data
with open("data/movies.csv", encoding="utf-8") as file:
    movies = list(csv.DictReader(file))

# Load rating data
with open("data/ratings.csv", encoding="utf-8") as file:
    ratings = list(csv.DictReader(file))

# Print number of records
print("Movies loaded:", len(movies))
print("Ratings loaded:", len(ratings))
