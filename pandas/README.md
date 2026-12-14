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

1. Create a Virtual Environment
 python -m venv .venv

2. Activate the Environment
 .venv\Scripts\activate

3. Install Dependencies
 pip install -r requirements.txt

4. Download the Dataset
 Download:

 netflix_titles.csv
 from:

 https://www.kaggle.com/datasets/shivamb/netflix-shows

 Place it in:

 pandas/

5. Run the Entire Analysis
 python pandas/reproduce.py

 This automatically:

 - Validates the raw dataset
 - Cleans the data
 - Checks the cleaned dataset
 - Executes the notebook from top to bottom
 - Generates an HTML report
 - Output:

 pandas/netflix_report.html

6. Optional: Load into PostgreSQL
 python pandas/reproduce.py --with-db

 Before running this option:

 1.Copy:

 .env.example

 to:

 .env

 2.Set your PostgreSQL credentials.

 The script will then:

 - Clean the data
 - Validate the cleaned dataset
 - Load the cleaned data into PostgreSQL
 - Execute the notebook
 - Generate the HTML report

----------------------------------------------------------------------

PROJECT STRUCTURE

pandas/
│
├── netflix_main_analysis.ipynb
├── reproduce.py
├── netflix_titles.csv
├── netflix_clean.csv
├── netflix_report.html
├── clean_netflix.py
├── clean_eda.py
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

