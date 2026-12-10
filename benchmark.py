
"""
Benchmark linear scanning against the genre inverted index.

Run from the project folder:
    python benchmark.py
"""

import timeit

from movie_database import MovieDatabase


def main():
    """Measure genre-filtering performance on MovieLens data."""
    db = MovieDatabase()
    db.load_movies("data/movies.csv")

    queries = [
        ["Comedy", "Romance"],
        ["Action", "Adventure"],
        ["Drama", "Thriller"],
        ["Animation", "Children"],
        ["Sci-Fi", "Fantasy"]
    ]

    repetitions = 200

    # Check correctness before benchmarking
    for genres in queries:
        indexed = {
            movie.movie_id
            for movie in db.filter_by_genres(genres)
        }
        linear = {
            movie.movie_id
            for movie in db.filter_by_genres_linear(genres)
        }
        assert indexed == linear

    def linear_queries():
        for genres in queries:
            db.filter_by_genres_linear(genres)

    def indexed_queries():
        for genres in queries:
            db.filter_by_genres(genres)

    linear_time = timeit.timeit(
        linear_queries,
        number=repetitions
    )

    indexed_time = timeit.timeit(
        indexed_queries,
        number=repetitions
    )

    print("===== GENRE FILTERING BENCHMARK =====")
    print(f"Movies: {len(db.movies)}")
    print(f"Queries per repetition: {len(queries)}")
    print(f"Repetitions: {repetitions}")
    print(f"Total queries per method: {len(queries) * repetitions}")

    print(f"\nLinear Scan: {linear_time:.4f} seconds")
    print(f"Inverted Index: {indexed_time:.4f} seconds")

    if indexed_time > 0:
        print(f"Speedup: {linear_time / indexed_time:.2f}x")

    print("\nCorrectness: Both methods returned identical results.")


if __name__ == "__main__":
    main()
