# Netflix Movies and TV Shows Analysis using Python

## 1. Project overview
This beginner-friendly exploratory data analysis (EDA) project studies a Netflix titles dataset. It compares movies and TV shows, explores release and Netflix-addition trends, identifies frequently listed genres and countries, and examines content ratings and duration.

**Tools:** Python, Pandas, NumPy, Matplotlib  
**Level:** Beginner to intermediate  
**Project type:** Data Analytics / Exploratory Data Analysis

## 2. Business problem
A streaming platform's catalogue contains titles from many countries, release years, genres and formats. The goal is to turn this raw catalogue data into understandable trends that could support content research and catalogue planning.

## 3. Objectives
1. Compare the number of movies and TV shows.
2. Analyse titles by original release year.
3. Analyse when titles were added to Netflix.
4. Find the most common genres.
5. Identify countries with the most listed titles.
6. Explore content maturity ratings.
7. Examine movie runtime and TV-show season counts.
8. Present findings using clear charts and summary tables.

## 4. Dataset
Use the public **Netflix Movies and TV Shows** dataset commonly distributed as `netflix_titles.csv` (originally collected from Flixable and shared on Kaggle).

Dataset page: https://www.kaggle.com/datasets/shivamb/netflix-shows

Download `netflix_titles.csv` and place it here:
`data/netflix_titles.csv`

Typical columns include:
- `show_id`: unique catalogue identifier
- `type`: Movie or TV Show
- `title`: title name
- `director`, `cast`: people associated with the title
- `country`: country or countries associated with the title
- `date_added`: date listed as added to Netflix
- `release_year`: original release year
- `rating`: maturity/content rating
- `duration`: movie runtime or number of seasons
- `listed_in`: genre/category labels
- `description`: short synopsis

Dataset versions can differ in row count and may contain missing values. The project calculates results from the downloaded file rather than assuming fixed totals.

## 5. Folder structure
```text
netflix_movies_tv_analysis/
├── analysis.py
├── requirements.txt
├── README.md
├── data/
│   └── netflix_titles.csv       # add downloaded dataset here
└── outputs/
    ├── summary.txt              # generated after running
    ├── cleaned_netflix_titles.csv
    ├── genre_counts.csv
    ├── country_counts.csv
    ├── content_type_counts.csv
    ├── titles_by_release_year.csv
    ├── titles_by_year_added.csv
    ├── rating_counts.csv
    └── charts/
        ├── 01_content_type.png
        ├── 02_top_genres.png
        ├── 03_top_countries.png
        ├── 04_release_year_trend.png
        ├── 05_year_added_trend.png
        ├── 06_content_ratings.png
        ├── 07_movie_runtime.png
        └── 08_tv_seasons.png
```

## 6. Setup and execution

### Windows (PowerShell / Command Prompt)
1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Extract this project ZIP.
3. Open the project folder in VS Code.
4. Open Terminal → New Terminal.
5. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
6. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
7. Download the dataset and put `netflix_titles.csv` inside `data/`.
8. Run:
   ```bash
   python analysis.py
   ```
9. Open the `outputs` folder to view charts, CSV tables and `summary.txt`.

### Anaconda users
```bash
conda create -n netflix-analysis python=3.11
conda activate netflix-analysis
pip install -r requirements.txt
python analysis.py
```

## 7. Analysis methodology
1. **Load:** Read the CSV with `pandas.read_csv()`.
2. **Inspect:** Check columns, data types, missing values and duplicates.
3. **Clean:** Remove duplicate `show_id` values; standardise text; convert `release_year` to numeric; parse `date_added`; extract numeric duration and duration unit.
4. **Transform:** Split and explode comma-separated genre and country fields so each label is counted individually.
5. **Analyse:** Use `value_counts()`, `groupby()`, `unstack()` and descriptive statistics.
6. **Visualise:** Create bar charts, line charts and histograms with Matplotlib.
7. **Export:** Save cleaned data, summary tables and charts for reporting.

## 8. Questions answered
- Is the catalogue made up of more movies or TV shows?
- Which genres appear most frequently?
- Which countries are most represented?
- How has the mix of releases changed over time?
- In which years were the most titles added to Netflix?
- Which content ratings are most common?
- What is the distribution of movie runtimes?
- How many seasons do TV shows typically have?

## 9. Important interpretation notes
- `release_year` is the year the title was originally released; it is not the year Netflix added it.
- `date_added` is used to derive `year_added`.
- A title can list several countries and genres. Exploding these fields means one title may contribute to multiple category counts. Therefore, country/genre counts can add up to more than the number of titles.
- The country field describes the dataset's listed country credits; it should not automatically be interpreted as the filming location or production funding source.
- Movie runtime (minutes) and TV-show duration (seasons) are different measures and are analysed separately.
- This dataset is a snapshot and does not guarantee that every listed title is currently available in every region.

## 10. Possible findings to discuss
Run the script first, then use the generated `summary.txt` and CSV files to report the actual results from your dataset version. Common patterns worth checking—not results to assume—include whether movies outnumber TV shows, which genres dominate, which countries have the largest catalogue representation, and whether additions peak in particular years.

## 11. Limitations
- The dataset may be incomplete or outdated compared with Netflix's live catalogue.
- Some country, director, cast and date fields may be missing.
- Genre labels are catalogue categories and may overlap.
- Counts show representation, not audience popularity, views, ratings or profitability.
- The dataset does not provide streaming hours or user engagement.

## 12. Future scope
- Build an interactive dashboard using Power BI, Tableau or Plotly.
- Add filters for country, genre, release year and content type.
- Analyse descriptions using NLP to identify themes.
- Compare Netflix catalogue snapshots over time.
- Combine with a reliable viewership dataset to study popularity (do not treat catalogue counts as popularity).

## 13. Resume description
**Netflix Movies and TV Shows Analysis | Python, Pandas, NumPy, Matplotlib**
- Performed exploratory data analysis on a Netflix catalogue dataset to compare movies and TV shows and identify genre, country and release-year patterns.
- Cleaned missing and duplicate records, transformed multi-value genre/country fields, and analysed catalogue trends using Pandas and NumPy.
- Developed visualisations for content mix, top genres, country representation, release trends, ratings and duration using Matplotlib.

## 14. Interview explanation
"I completed an exploratory data analysis project on a Netflix movies and TV shows dataset using Python. I first cleaned the data by handling missing values, removing duplicate IDs and converting date and numeric columns. Then I analysed content type, release-year trends, genres, countries, ratings and duration. I used Pandas and NumPy for data preparation and analysis, and Matplotlib to create visualisations. One important point I handled was splitting multi-valued genre and country columns before counting them, so each category could be analysed correctly. The project helped me practise the complete data-analysis workflow, from raw data cleaning to communicating insights."

## 15. What to show in your portfolio
Include the README, Python script, dataset source link, generated charts, and a short findings section based on your actual run. Do not invent numerical findings; quote the values produced by your dataset.
