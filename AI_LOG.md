# AI Usage Log — SI 507 Movie Explorer

This document summarizes how I used ChatGPT as a supporting tool while developing my Movie Explorer project. I used it mainly for understanding programming concepts, discussing implementation approaches, and troubleshooting errors. I ran the code locally and checked the results using the MovieLens dataset.

## Session 1 — December 6, 2026 
**Purpose:** I used ChatGPT to discuss the project structure and review how Python classes, dictionaries, and sets could be applied to movie data.

**What I kept or changed:** I adopted the Movie and MovieDatabase class structure and used a dictionary of sets for genre filtering. I tested the implementation using the MovieLens dataset and compared the indexed results with a linear-search approach.

## Session 2 — December 8, 2026 

**Purpose:** I requested coding guidance for rating aggregation, the command-line interface, and pytest testing.

**What I kept or changed:** I implemented the three main interaction features and tested them locally. I also corrected a test execution error by running pytest from the project directory. All 12 tests passed.

## Session 3 — December 10, 2026

**Purpose:** I used ChatGPT to discuss algorithm benchmarking and organize the required documentation.

**What I kept or changed:** I ran the benchmark myself and recorded the actual execution times. The inverted index completed the tested queries approximately 2.66 times faster than linear scanning. I also documented the limitations of this comparison, including the fact that index construction time was excluded.

## Reflection

AI assistance was useful for explaining programming concepts and identifying possible approaches. I verified the program's behavior by running it in VS Code, testing the three interaction modes, and comparing the algorithms using actual data. The final implementation and evaluation results were checked against the project requirements.