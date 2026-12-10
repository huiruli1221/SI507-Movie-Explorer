# SI 507 Movie Explorer

## Project Overview

Movie Explorer is a Python command-line application developed for the SI 507 Capstone Project at the University of Michigan.

The application uses the MovieLens Latest Small dataset to help users explore movies through three main features:

1. Search movies by title.
2. Filter movies by one or more genres.
3. View top-rated movies based on average user ratings.

The project also compares two movie-filtering approaches: linear scanning and a dictionary-based inverted index using Python sets.

## Dataset

**Source:** MovieLens Latest Small, GroupLens Research, University of Minnesota.

Download: https://files.grouplens.org/datasets/movielens/ml-latest-small.zip

The dataset contains 9,742 movies and 100,836 ratings.

Download and extract the dataset. Place `movies.csv` and `ratings.csv` inside a folder named `data` in the project directory.

## Requirements

- Python 3.10 or later
- pytest for running the automated tests

## Installation

Open a terminal in the project directory and install pytest:

```bash
python -m pip install pytest
```

## Project Structure

```text
SI507-Movie-Explorer/
├── data/
│   ├── movies.csv
│   └── ratings.csv
├── tests/
│   └── test_movie_explorer.py
├── main.py
├── movie.py
├── movie_database.py
├── benchmark.py
├── SPEC.md
├── AI_LOG.md
└── README.md
```

## Running the Application

From the project directory, run:

```bash
python main.py
```

The application displays a menu with the following options:

1. Search movies by title.
2. Filter movies by genre.
3. View top-rated movies.
4. Exit.

## Running the Tests

Run the automated test suite:

```bash
python -m pytest -q
```

The project currently includes 12 pytest tests covering movie validation, title searching, genre filtering, algorithm correctness, and rating-based ranking.

All 12 tests passed during local testing.

## Algorithm Benchmark

To compare linear scanning and inverted-index filtering, run:

```bash
python benchmark.py
```

In one local benchmark using 1,000 genre queries over 9,742 movies, the results were:

| Algorithm | Execution Time |
|---|---:|
| Linear Scan | 0.9901 seconds |
| Inverted Index | 0.3717 seconds |

The inverted index was approximately 2.66 times faster for this workload.

These results measure query time after index construction and may vary across machines.

## Limitations

The application uses historical MovieLens data and does not provide real-time movie ratings.

The movie ranking feature uses average ratings with a minimum rating-count threshold. It does not predict individual user preferences.

The current interface is command-line based.
