"""
Netflix Movies & TV Shows Analysis
Run: python analysis.py
Input: data/netflix_titles.csv
Outputs: outputs/summary.txt, outputs/*.csv, outputs/charts/*.png
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "netflix_titles.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"figure.figsize": (10, 6), "axes.titlesize": 15,
                     "axes.labelsize": 11, "xtick.labelsize": 9,
                     "ytick.labelsize": 9})

def save_chart(filename):
    plt.tight_layout()
    plt.savefig(CHARTS / filename, dpi=160, bbox_inches="tight")
    plt.close()

def main():
    if not DATA.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA}\n"
            "Download netflix_titles.csv (see README.md) and place it in the data folder."
        )

    df = pd.read_csv(DATA)
    required = {"show_id", "type", "title", "country", "date_added",
                "release_year", "rating", "duration", "listed_in"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {sorted(missing)}")

    # Data cleaning
    df = df.drop_duplicates(subset=["show_id"]).copy()
    for col in ["type", "title", "country", "rating", "duration", "listed_in",
                "director", "cast", "description"]:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["date_added"] = pd.to_datetime(df["date_added"].astype(str).str.strip(),
                                      errors="coerce")
    df["year_added"] = df["date_added"].dt.year
    df["month_added"] = df["date_added"].dt.month
    df["duration_value"] = pd.to_numeric(
        df["duration"].str.extract(r"(\\d+)")[0], errors="coerce"
    )
    df["duration_unit"] = np.where(df["duration"].str.contains("Season", case=False),
                                   "Seasons",
                                   np.where(df["duration"].str.contains("min", case=False),
                                            "Minutes", "Unknown"))

    # Split multi-value columns into one value per row for fair counting.
    genres = (df[["show_id", "listed_in"]]
              .assign(listed_in=lambda x: x["listed_in"].str.split(","))
              .explode("listed_in"))
    genres["listed_in"] = genres["listed_in"].str.strip()
    genre_counts = genres.loc[genres["listed_in"] != "Unknown",
                              "listed_in"].value_counts().rename_axis("genre").reset_index(name="titles")
    genre_counts.to_csv(OUT / "genre_counts.csv", index=False)

    countries = (df[["show_id", "country"]]
                 .assign(country=lambda x: x["country"].str.split(","))
                 .explode("country"))
    countries["country"] = countries["country"].str.strip()
    country_counts = countries.loc[countries["country"] != "Unknown",
                                   "country"].value_counts().rename_axis("country").reset_index(name="titles")
    country_counts.to_csv(OUT / "country_counts.csv", index=False)

    type_counts = df["type"].value_counts().rename_axis("content_type").reset_index(name="titles")
    type_counts.to_csv(OUT / "content_type_counts.csv", index=False)

    release_trend = (df.dropna(subset=["release_year"])
                     .groupby(["release_year", "type"]).size()
                     .unstack(fill_value=0).sort_index())
    release_trend.to_csv(OUT / "titles_by_release_year.csv")

    added_trend = (df.dropna(subset=["year_added"])
                   .groupby(["year_added", "type"]).size()
                   .unstack(fill_value=0).sort_index())
    added_trend.to_csv(OUT / "titles_by_year_added.csv")

    rating_counts = df["rating"].value_counts().rename_axis("rating").reset_index(name="titles")
    rating_counts.to_csv(OUT / "rating_counts.csv", index=False)

    # Charts
    type_counts.set_index("content_type")["titles"].plot(kind="bar")
    plt.title("Netflix Catalog: Movies vs TV Shows")
    plt.xlabel("Content type"); plt.ylabel("Number of titles")
    plt.xticks(rotation=0); save_chart("01_content_type.png")

    genre_counts.head(12).sort_values("titles").plot(
        x="genre", y="titles", kind="barh", legend=False)
    plt.title("Top 12 Genres on Netflix")
    plt.xlabel("Number of titles"); plt.ylabel("Genre")
    save_chart("02_top_genres.png")

    country_counts.head(10).sort_values("titles").plot(
        x="country", y="titles", kind="barh", legend=False)
    plt.title("Top 10 Content-Producing Countries")
    plt.xlabel("Number of titles"); plt.ylabel("Country")
    save_chart("03_top_countries.png")

    if not release_trend.empty:
        release_trend.plot(kind="line", marker="o")
        plt.title("Titles by Release Year and Content Type")
        plt.xlabel("Release year"); plt.ylabel("Number of titles")
        plt.legend(title="Content type"); save_chart("04_release_year_trend.png")

    if not added_trend.empty:
        added_trend.plot(kind="line", marker="o")
        plt.title("Titles Added to Netflix by Year")
        plt.xlabel("Year added"); plt.ylabel("Number of titles")
        plt.legend(title="Content type"); save_chart("05_year_added_trend.png")

    rating_counts.head(12).sort_values("titles").plot(
        x="rating", y="titles", kind="barh", legend=False)
    plt.title("Most Common Content Ratings")
    plt.xlabel("Number of titles"); plt.ylabel("Rating")
    save_chart("06_content_ratings.png")

    # Duration analysis, separated by unit because movie minutes and TV seasons
    # are not directly comparable.
    movie_duration = df.loc[(df["type"] == "Movie") &
                             (df["duration_unit"] == "Minutes"), "duration_value"].dropna()
    tv_duration = df.loc[(df["type"] == "TV Show") &
                         (df["duration_unit"] == "Seasons"), "duration_value"].dropna()
    if not movie_duration.empty:
        plt.hist(movie_duration, bins=25)
        plt.title("Distribution of Movie Runtime")
        plt.xlabel("Runtime (minutes)"); plt.ylabel("Number of movies")
        save_chart("07_movie_runtime.png")
    if not tv_duration.empty:
        plt.hist(tv_duration, bins=range(1, int(tv_duration.max()) + 2))
        plt.title("Distribution of TV Show Seasons")
        plt.xlabel("Number of seasons"); plt.ylabel("Number of TV shows")
        save_chart("08_tv_seasons.png")

    # Save cleaned data and descriptive statistics
    df.to_csv(OUT / "cleaned_netflix_titles.csv", index=False)
    summary = []
    summary.append("NETFLIX MOVIES AND TV SHOWS — ANALYSIS SUMMARY")
    summary.append("=" * 48)
    summary.append(f"Unique titles analysed: {len(df):,}")
    summary.append(f"Movies: {(df['type'] == 'Movie').sum():,}")
    summary.append(f"TV Shows: {(df['type'] == 'TV Show').sum():,}")
    summary.append(f"Missing release years after conversion: {df['release_year'].isna().sum():,}")
    summary.append(f"Missing date-added values: {df['date_added'].isna().sum():,}")
    if not genre_counts.empty:
        summary.append(f"Most listed genre: {genre_counts.iloc[0]['genre']} ({genre_counts.iloc[0]['titles']:,} titles)")
    if not country_counts.empty:
        summary.append(f"Top country by listed title credits: {country_counts.iloc[0]['country']} ({country_counts.iloc[0]['titles']:,})")
    if not type_counts.empty:
        summary.append(f"Largest content category: {type_counts.iloc[0]['content_type']}")
    if not df["release_year"].dropna().empty:
        summary.append(f"Release-year range: {int(df['release_year'].min())}–{int(df['release_year'].max())}")
    if not df["year_added"].dropna().empty:
        summary.append(f"Netflix addition-year range: {int(df['year_added'].min())}–{int(df['year_added'].max())}")
    summary += ["", "Interpretation note:",
                "- Release year means when a title was originally released.",
                "- Year added means when it was listed as added to Netflix.",
                "- Country and genre fields can contain multiple values; each is counted separately.",
                "- These counts describe this dataset snapshot, not current Netflix availability."]
    (OUT / "summary.txt").write_text("\\n".join(summary), encoding="utf-8")
    print("\\n".join(summary))
    print(f"\\nCharts and tables saved in: {OUT}")

if __name__ == "__main__":
    main()
