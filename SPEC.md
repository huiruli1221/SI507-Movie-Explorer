# Movie Explorer — System Specification

## 1. System Claims

Movie Explorer is a Python command-line application that allows users to explore the MovieLens Latest Small dataset. It provides three main interaction modes:

1. **Movie Title Search:** Users can enter a keyword to find movies whose titles contain that keyword. Search is case-insensitive, and results are sorted alphabetically.
2. **Genre Filtering:** Users can select one or more genres. The system returns movies that match all selected genres using a dictionary-based inverted index and set intersection.
3. **Top-Rated Movies:** Users can view movies ranked by average user rating. By default, a movie must have at least 20 ratings to appear in the ranking.

The system reads real-world CSV files and runs through a command-line interface. It does not require an API connection or web scraping.

The system does not guarantee that its movie ratings are current or representative of all viewers. It also does not provide personalized recommendations based on individual user preferences.

## 2. Data Contract

### Data Source

The project uses the MovieLens Latest Small dataset from GroupLens Research at the University of Minnesota.

Dataset URL: https://files.grouplens.org/datasets/movielens/ml-latest-small.zip

The dataset contains 9,742 movies and 100,836 user ratings.

### movies.csv

Required fields:

- `movieId`: Unique integer identifying each movie.
- `title`: Non-empty movie title.
- `genres`: Pipe-separated genre labels.

The system converts movie IDs to integers, removes surrounding whitespace from movie titles, and converts genre labels to lowercase. Genre labels are stored as Python sets to support membership checks and intersection operations.

Movies with the genre value `(no genres listed)` are represented using an empty set.

The system rejects duplicate movie IDs and raises an error when required columns are missing.

### ratings.csv

Required fields:

- `userId`
- `movieId`
- `rating`
- `timestamp`

The program uses `movieId` to connect ratings with movies. Ratings are converted to floating-point numbers and must be between 0.5 and 5.0.

Ratings associated with unknown movie IDs are skipped and counted.

The program stores each movie's total rating score and number of ratings in a dictionary. Average ratings are computed by dividing the total rating score by the rating count.

Movies without ratings are excluded from ranking results.

### Data Assumptions and Limitations

The program assumes that the CSV files use the expected MovieLens column structure and can be read using UTF-8 encoding.

The dataset is historical rather than updated in real time. Some movies have very few ratings, so the ranking system uses a minimum rating-count threshold to reduce the influence of movies with only a small number of reviews.

## 3. Data Structure and Algorithm Decision

### Chosen Approach: Dictionary and Set Inverted Index

The primary data structure is a dictionary mapping each movie ID to a Movie object.

A second dictionary, called `genre_index`, maps each genre to a set of movie IDs.

For example:

```python
genre_index = {
    "comedy": {1, 2, 3},
    "romance": {2, 3, 4}
}
```

When users request movies that belong to both Comedy and Romance, the system computes the intersection of the corresponding sets and returns the matching movie records.

This approach avoids scanning every movie for each repeated genre query.

### Alternative Approach: Linear Scanning

A straightforward alternative is to examine every movie in a list or dictionary and check whether the movie contains all requested genres.

For N movies and k requested genres, this approach requires approximately O(Nk) expected time when movie genres are represented as sets.

### Complexity Comparison

| Operation | Linear Scan | Inverted Index |
|---|---|---|
| Build genre index | Not required | O(G) |
| Single genre filtering | O(N) | O(s) plus output sorting |
| Multiple genre filtering | O(Nk) | Depends on the sizes of the selected genre sets |
| Movie lookup by ID | O(1) with a dictionary | O(1) average |
| Additional index memory | O(1) | O(G) |

Here, N is the number of movies, k is the number of requested genres, G is the total number of movie-genre memberships, and s is the number of movie IDs in the selected genre set.

Both filtering methods sort their returned movies by title, so their complete running times include sorting costs.

### Benchmark Evidence

I compared linear scanning and inverted-index filtering using the MovieLens dataset.

The experiment used 9,742 movies and five genre queries repeated 200 times, resulting in 1,000 queries per method.

| Method | Execution Time |
|---|---:|
| Linear Scan | 0.9901 seconds |
| Inverted Index | 0.3717 seconds |

The inverted-index approach was approximately **2.66 times faster** in this experiment.

Both approaches returned identical movie ID sets for the tested queries.

The benchmark measures query execution time after the index has already been constructed. It does not include the time or memory required to build the index. The results are based on one timed run, and performance may vary by machine and workload.

### Decision Rationale

The inverted index is suitable for this application because users may repeatedly filter movies by different genre combinations.

The additional memory and preprocessing cost can be worthwhile when the system performs many queries.

For a single query or a small dataset, linear scanning may be simpler and sufficient.

## 4. Falsification Line

**If the inverted-index genre filter returns a different set of movie IDs from a verified exhaustive linear scan for the same genre query, the genre-filtering contract is violated.**

This condition is evaluated using pytest tests that compare the indexed and linear filtering methods.

For example, if the program uses set union instead of intersection when searching for movies that match both Comedy and Romance, it would incorrectly include movies belonging to only one genre. The test suite is designed to detect this error.

## 5. Evaluation

The project uses pytest to verify its data structures, algorithms, and core functionality.

The current test suite contains 12 passing tests that cover:

- Movie object creation and validation.
- Rejection of invalid movie IDs and empty titles.
- Case-insensitive title searching.
- Genre filtering using intersection.
- Detection of an incorrect union-based implementation.
- Agreement between indexed and linear filtering.
- Unknown and empty genre queries.
- Rating-based ranking.
- Minimum rating-count filtering.
- Rejection of duplicate movie IDs.

All 12 tests passed during local execution.

Additional performance evaluation was conducted using the `benchmark.py` script.

The combination of correctness tests and runtime comparison provides evidence that the system behaves according to its stated specifications.