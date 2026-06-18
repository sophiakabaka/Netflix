# Netflix Pandas Project

A data exploration and cleaning project built while learning pandas as part of my transition into data engineering. This project uses the [Netflix Movies and TV Shows dataset](https://www.kaggle.com/datasets/shivamb/netflix-shows) to practice real-world data cleaning, exploratory analysis, and the kinds of judgment calls data engineers make daily when working with messy data.

## About This Project

This was built as a hands-on exercise to move from pandas theory to practical application. Rather than following a fixed tutorial, I asked my own questions of the dataset and used pandas to answer them — including catching a couple of genuine data quality issues along the way.

## What This Script Does

- Loads the raw Netflix dataset (8,807 titles, 12 columns)
- Identifies and handles missing values across six columns (`director`, `cast`, `country`, `date_added`, `rating`, `duration`)
- Filters and investigates specific subsets of the data (e.g. titles associated with Kenya)
- Counts and ranks categorical values (most common content ratings)
- Splits and explodes multi-value columns to properly count genres
- Exports a cleaned version of the dataset for further analysis

## Key Findings

- **Missing data:** Director information was missing for ~30% of titles. Rather than dropping these rows and losing nearly a third of the dataset, missing values were filled with `"Unknown"` to preserve completeness.
- **Filtering bug caught:** An initial exact-match filter for Kenya-related titles returned only 3 results. Switching to a substring search (`str.contains`) revealed 6 titles — the difference being international co-productions where Kenya was listed alongside other countries (e.g. *Poacher*, *Gardeners of Eden*, *The Pirates of Somalia*).
- **Data quality issue discovered:** While counting content ratings, a small number of rows were found to contain duration values (e.g. `"74 min"`) instead of valid ratings — a clear data entry error in the original dataset.
- **Most common rating:** TV-MA, by a significant margin (3,207 titles).
- **Most common genre:** International Movies (2,752 titles), once multi-genre entries were split and counted individually.

## Tools Used

![Python](https://img.shields.io/badge/python-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

## Files

- `netflix_analysis.py` — main script: load, clean, explore, and export
- `netflix_titles.csv` — raw dataset (source: Kaggle)
- `netflix_clean.csv` — cleaned output with missing values handled

## What I Learned

This project was my first hands-on application of pandas after completing CS50's Python course. Key takeaways:

- Reading `.info()` output to identify missing data systematically rather than guessing
- Making deliberate decisions about how to handle missing values (fill vs. drop) rather than applying a default approach
- Validating filter logic by questioning whether it actually captures what it's meant to — exact matches can silently miss relevant data
- Working with multi-value string columns using `.str.split()` and `.explode()`
- The importance of actually looking at output rather than trusting it blindly — both data quality issues in this project were found by inspecting results rather than assuming correctness

## Part of a Larger Journey

This is one of several practice projects building toward a larger goal: a data pipeline examining livestock disease surveillance data across Africa, built in tribute to my father's work as a veterinary epidemiologist who contributed to the global eradication of rinderpest.


*Built as part of a self-directed transition from web development to data engineering, June 2026.*
