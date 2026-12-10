
"""
Movie database and genre-search algorithms.

This module reads MovieLens CSV data and builds
a dictionary-based inverted index for genre filtering.
"""

import csv
from movie import Movie


class MovieDatabase:
    """
    Stores Movie objects and supports movie searches.

    Invariants:
        - Each movie ID maps to exactly one Movie object.
        - Every ID in genre_index exists in movies.
        - Genre index membership agrees with Movie.genres.
    """

    def __init__(self):
        self.movies = {}
        self.genre_index = {}
        self.rating_stats = {}

    def load_movies(self, filename):
        """
        Load movies from a CSV file.

        Build a dictionary and an inverted index.
        """
        with open(filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            required = {"movieId", "title", "genres"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Missing required movie columns.")

            for row in reader:
                movie_id = int(row["movieId"])

                if movie_id in self.movies:
                    raise ValueError("Duplicate movie ID found.")

                movie = Movie(
                    movie_id,
                    row["title"],
                    row["genres"]
                )

                self.movies[movie_id] = movie

                for genre in movie.genres:
                    if genre not in self.genre_index:
                        self.genre_index[genre] = set()

                    self.genre_index[genre].add(movie_id)

        return len(self.movies)

    def get_movie(self, movie_id):
        """Find a movie by its unique ID."""
        return self.movies.get(movie_id)

    def search_by_title(self, keyword):
        """Search movie titles without case sensitivity."""
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        results = []

        for movie in self.movies.values():
            if keyword in movie.title.lower():
                results.append(movie)

        return sorted(results, key=lambda m: m.title.lower())

    def filter_by_genres(self, genres):
        """
        Find movies matching ALL requested genres.

        Chosen approach: inverted index using set intersection.
        """
        normalized = [
            genre.strip().lower()
            for genre in genres
            if genre.strip()
        ]

        if not normalized:
            return []

        genre_sets = []

        for genre in normalized:
            if genre not in self.genre_index:
                return []

            genre_sets.append(self.genre_index[genre])

        result_ids = set.intersection(*genre_sets)

        results = [
            self.movies[movie_id]
            for movie_id in result_ids
        ]

        return sorted(results, key=lambda m: m.title.lower())

    def filter_by_genres_linear(self, genres):
        """
        Alternative approach: scan every movie.

        Used to compare correctness and performance.
        """
        normalized = {
            genre.strip().lower()
            for genre in genres
            if genre.strip()
        }

        if not normalized:
            return []

        results = []

        for movie in self.movies.values():
            if normalized.issubset(movie.genres):
                results.append(movie)

        return sorted(results, key=lambda m: m.title.lower())
    
    def load_ratings(self, filename):
        """
        Load ratings and calculate total scores and counts.

        Ratings for unknown movies are skipped.
        """
        self.rating_stats = {}
        skipped = 0

        with open(filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            required = {"userId", "movieId", "rating", "timestamp"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Missing required rating columns.")

            for row in reader:
                movie_id = int(row["movieId"])
                rating = float(row["rating"])

                if movie_id not in self.movies:
                    skipped += 1
                    continue

                if not 0.5 <= rating <= 5.0:
                    raise ValueError("Invalid rating value.")

                if movie_id not in self.rating_stats:
                    self.rating_stats[movie_id] = {
                        "total": 0.0,
                        "count": 0
                    }

                self.rating_stats[movie_id]["total"] += rating
                self.rating_stats[movie_id]["count"] += 1

        return skipped

    def get_top_rated(self, min_count=20, limit=10):
        """
        Return top-rated movies with enough ratings.

        Results are sorted by average rating descending.
        """
        results = []

        for movie_id, stats in self.rating_stats.items():
            if stats["count"] < min_count:
                continue

            average = stats["total"] / stats["count"]
            movie = self.movies[movie_id]

            results.append((movie, average, stats["count"]))

        results.sort(
            key=lambda item: (
                -item[1],
                -item[2],
                item[0].title.lower(),
                item[0].movie_id
            )
        )

        return results[:limit]

