
"""
Movie data model for the SI 507 Capstone Project.

This module defines a Movie class used to represent
individual movies in the MovieLens dataset.
"""


class Movie:
    """
    Represents a movie in the MovieLens dataset.

    Invariants:
        - movie_id is a non-negative integer.
        - title is a non-empty string.
        - genres is a set of lowercase strings.
    """

    def __init__(self, movie_id, title, genres):
        if not isinstance(movie_id, int) or movie_id < 0:
            raise ValueError("Movie ID must be a non-negative integer.")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Movie title cannot be empty.")

        self.movie_id = movie_id
        self.title = title.strip()

        if isinstance(genres, str):
            if genres == "(no genres listed)":
                genres = []
            else:
                genres = genres.split("|")

        self.genres = {
            genre.strip().lower()
            for genre in genres
            if genre.strip()
        }

    def has_genre(self, genre):
        """Return True if the movie belongs to the given genre."""
        return genre.strip().lower() in self.genres

    def __str__(self):
        """Return a readable description of the movie."""
        genres_text = ", ".join(sorted(self.genres))
        return f"{self.title} (Genres: {genres_text})"
