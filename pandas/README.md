Netflix Content Analysis

PROBLEM

Netflix contains thousands of Movies and TV Shows from different countries, years, and audience categories.

This project explores the Netflix catalog to answer several questions:

  1.Are there more Movies or TV Shows?

  2.How did Netflix's catalog grow over time?

  3.How do ratings differ between Movies and TV Shows?

  4.Which countries contribute the most content?

  5.When were most Netflix titles released?

  6.How long are Netflix movies?

  7.How long does it take a title to reach Netflix after release?

----------------------------------------------------------------------

DATA SOURCE

Dataset:

Netflix Titles Dataset

Source:

https://www.kaggle.com/datasets/shivamb/netflix-shows

The dataset includes:

- Title
- Type
- Country
- Rating
- Release Year
- Date Added
- Duration
- Genre
- Description

------------------------------------------------------------------------

METHODS

Data Cleaning

The raw dataset was cleaned using Python and Pandas.

Cleaning included:
- Handling missing values
- Parsing dates
- Fixing duration values
- Validating ratings
- Creating derived features

Examples:

year_added
years_to_netflix
duration_minutes


ETL Pipeline

The cleaned data was loaded into PostgreSQL using:
- SQLAlchemy
- Psycopg
- PostgreSQL
- Pipeline steps:

Extract
↓
Transform
↓
Load


Analysis Techniques

The project used:
- GroupBy Analysis
- Pivot Tables
- Correlation Analysis
- Conditional Probability
- Bayes' Theorem
- Descriptive Statistics
- Visualizations


Tools used:
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- PostgreSQL
- Jupyter Notebook

------------------------------------------------------------------------

FINDINGS

Movies vs TV Shows

Movies dominate the Netflix catalog.
- Movies: 6,131
- TV Shows: 2,676

Movies represent approximately 69.6% of all titles.


Ratings

TV-MA is the most common rating.
- TV-MA: 3,207 titles
- Approximately 36.4% of the catalog


Catalog Growth
Netflix content additions increased through 2019 before declining.

Example:
2017 → 1,164
2018 → 1,625
2019 → 1,999
2020 → 1,878


Countries
The United States and India contribute a large share of the catalog.


Movie Durations
Movie durations are centered around a typical feature-length range.

Mean   = 99.56 min
Median = 98 min
Std    = 28.29 min



Time to Netflix
The median title appeared on Netflix approximately one year after its release.

Median = 1 year
Mean   = 4.69 years

-----------------------------------------------------------------------

LIMITATIONS

1.The dataset contains title counts rather than popularity metrics.

2.Country information may contain multiple countries for one title.

3.Some source records required cleaning.

4.Correlation does not imply causation.

5.The final year may contain incomplete data.

------------------------------------------------------------------------

HOW TO REPRODUCE


Clone Repository
 git clone <your-repository-url>

Create Virtual Environment
 python -m venv .venv

Activate Environment
 .venv\Scripts\activate

Install Dependencies
 pip install -r requirements.txt

Run ETL Pipeline
 python pipeline/netflix_pipeline.py

Open Notebook
 jupyter notebook

 Open:

 pandas/netflix_main_analysis.ipynb

 Run all cells from top to bottom.

----------------------------------------------------------------------

PROJECT STRUCTURE
pandas/
│
├── netflix_main_analysis.ipynb
├── netflix_eda.ipynb
├── netflix_titles.csv
├── netflix_clean.csv
├── clean_eda.py
├── clean_netflix.py
└── README.md

-----------------------------------------------------------------------

FUTURE WORK

Possible extensions:
- Genre Analysis
- Cast Analysis
- Director Analysis
- Recommendation Systems
- Power BI Dashboard
- Tableau Dashboard
- Machine Learning Models

----------------------------------------------------------------------

AUTHOR

 Redd

 AI Engineer Journey

