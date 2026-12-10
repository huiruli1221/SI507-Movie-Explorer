
"""
Command-line interface for the Movie Explorer project.

Users can search movies, filter by genre, and
explore top-rated movies using MovieLens data.
"""

from movie_database import MovieDatabase


def main():
    """Load the data and start the interactive menu."""

    db = MovieDatabase()

    print("Loading MovieLens data...")

    movie_count = db.load_movies("data/movies.csv")
    db.load_ratings("data/ratings.csv")

    print(f"Successfully loaded {movie_count} movies.")

    while True:
        print("\n========== MOVIE EXPLORER ==========")
        print("1. Search movies by title")
        print("2. Filter movies by genre")
        print("3. View top-rated movies")
        print("4. Exit")
        print("====================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            keyword = input("Enter movie title: ")

            results = db.search_by_title(keyword)

            if not results:
                print("No matching movies found.")
            else:
                print(f"\nFound {len(results)} movies:")
                for movie in results[:20]:
                    print(movie)

        elif choice == "2":
            print("Enter genres separated by commas.")
            print("Example: Comedy, Romance")

            user_input = input("Genres: ")
            genres = user_input.split(",")

            results = db.filter_by_genres(genres)

            if not results:
                print("No movies match these genres.")
            else:
                print(f"\nFound {len(results)} movies:")
                for movie in results[:20]:
                    print(movie)

        elif choice == "3":
            print("\nTop 10 Rated Movies")
            print("(Minimum 20 ratings required)\n")

            results = db.get_top_rated(
                min_count=20,
                limit=10
            )

            for index, (movie, average, count) in enumerate(
                results, start=1
            ):
                print(
                    f"{index}. {movie.title} "
                    f"- Average: {average:.2f} "
                    f"({count} ratings)"
                )

        elif choice == "4":
            print("Thank you for using Movie Explorer!")
            break

        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
