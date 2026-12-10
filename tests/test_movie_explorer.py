
"""
Tests for the Movie Explorer application.

These tests verify movie data validation,
genre filtering, title searching, and rating ranking.
"""

import csv

import pytest

from movie import Movie
from movie_database import MovieDatabase


@pytest.fixture
def sample_db():
    """Create a small database with known results."""
    db = MovieDatabase()

    sample_movies = [
        Movie(1, "Movie A", "Comedy|Romance"),
        Movie(2, "Movie B", "Comedy|Action"),
        Movie(3, "Movie C", "Romance|Drama"),
        Movie(4, "Movie D", "Comedy|Romance|Drama"),
        Movie(5, "Movie E", "(no genres listed)")
    ]

    for movie in sample_movies:
        db.movies[movie.movie_id] = movie

        for genre in movie.genres:
            db.genre_index.setdefault(
                genre, set()
            ).add(movie.movie_id)

    return db


def test_movie_creation():
    """Movie genres should be normalized."""
    movie = Movie(1, "Example", "Comedy|Romance")

    assert movie.movie_id == 1
    assert movie.genres == {"comedy", "romance"}


def test_invalid_movie_title():
    """Empty movie titles should be rejected."""
    with pytest.raises(ValueError):
        Movie(1, "   ", "Comedy")


def test_invalid_movie_id():
    """Negative movie IDs should be rejected."""
    with pytest.raises(ValueError):
        Movie(-1, "Example", "Comedy")


def test_title_search(sample_db):
    """Title searching should ignore case."""
    results = sample_db.search_by_title("movie a")

    assert [movie.movie_id for movie in results] == [1]


def test_genre_intersection(sample_db):
    """Both requested genres must match."""
    results = sample_db.filter_by_genres(
        ["Comedy", "Romance"]
    )

    ids = {movie.movie_id for movie in results}

    assert ids == {1, 4}


def test_genre_not_union(sample_db):
    """A union implementation must fail this test."""
    results = sample_db.filter_by_genres(
        ["Comedy", "Romance"]
    )

    ids = {movie.movie_id for movie in results}

    assert 2 not in ids
    assert 3 not in ids
    assert ids == {1, 4}


def test_index_matches_linear_scan(sample_db):
    """Both filtering methods must agree."""
    queries = [
        ["Comedy"],
        ["Romance"],
        ["Comedy", "Romance"],
        ["Action", "Drama"],
        ["Unknown"],
        []
    ]

    for query in queries:
        indexed = sample_db.filter_by_genres(query)
        linear = sample_db.filter_by_genres_linear(query)

        indexed_ids = {m.movie_id for m in indexed}
        linear_ids = {m.movie_id for m in linear}

        assert indexed_ids == linear_ids


def test_unknown_genre(sample_db):
    """Unknown genres should return no movies."""
    assert sample_db.filter_by_genres(["Unknown"]) == []


def test_empty_genre_query(sample_db):
    """Empty queries should return no movies."""
    assert sample_db.filter_by_genres([]) == []


def test_rating_ranking(sample_db):
    """Movies should rank by average rating."""
    sample_db.rating_stats = {
        1: {"total": 9.0, "count": 2},
        2: {"total": 6.0, "count": 2},
        3: {"total": 8.0, "count": 2}
    }

    results = sample_db.get_top_rated(
        min_count=2,
        limit=3
    )

    ids = [movie.movie_id for movie, avg, count in results]

    assert ids == [1, 3, 2]


def test_minimum_rating_count(sample_db):
    """Movies with too few ratings are excluded."""
    sample_db.rating_stats = {
        1: {"total": 5.0, "count": 1},
        2: {"total": 8.0, "count": 2}
    }

    results = sample_db.get_top_rated(
        min_count=2,
        limit=10
    )

    assert [m.movie_id for m, avg, count in results] == [2]


def test_duplicate_movie_ids(tmp_path):
    """Duplicate movie IDs must be rejected."""
    file_path = tmp_path / "movies.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["movieId", "title", "genres"])
        writer.writerow([1, "Movie A", "Comedy"])
        writer.writerow([1, "Movie B", "Drama"])

    db = MovieDatabase()

    with pytest.raises(ValueError):
        db.load_movies(file_path)
