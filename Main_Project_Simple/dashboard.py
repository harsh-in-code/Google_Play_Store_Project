from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.io as pio


PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_FILE = PROJECT_DIR / "dashboard.html"


def load_data():
    """Load the two cleaned datasets used by the dashboard."""
    apps_file = DATA_DIR / "Play_Store_Data_Cleaned.csv"
    reviews_file = DATA_DIR / "Play_Store_Sentiment_Analysis.csv"

    if not apps_file.exists() or not reviews_file.exists():
        raise FileNotFoundError(
            "Required CSV files are missing from the data folder."
        )

    apps = pd.read_csv(apps_file)
    reviews = pd.read_csv(reviews_file)

    required_app_columns = {
        "App", "Category", "Rating", "Installs", "Type", "Last Updated"
    }
    required_review_columns = {"Sentiment"}

    if missing := required_app_columns.difference(apps.columns):
        raise ValueError(f"App dataset is missing columns: {', '.join(sorted(missing))}")
    if missing := required_review_columns.difference(reviews.columns):
        raise ValueError(
            f"Review dataset is missing columns: {', '.join(sorted(missing))}"
        )

    return apps, reviews


def make_charts(apps, reviews):
    """Prepare the chart data and build the seven dashboard charts."""
    apps = apps.copy()
    apps["Rating"] = pd.to_numeric(apps["Rating"], errors="coerce")
    apps["Installs"] = pd.to_numeric(apps["Installs"], errors="coerce")
    apps["Last Updated"] = pd.to_datetime(apps["Last Updated"], errors="coerce")

    # Count the ten largest app categories.
    category_counts = apps["Category"].value_counts().head(10).sort_values()
    category_chart = px.bar(
        category_counts,
        orientation="h",
        title="Top App Categories",
        labels={"index": "Category", "value": "Number of Apps"},
        template="plotly_white",
    )
    category_chart.update_layout(showlegend=False)

    # Show the spread of app ratings, using only valid Play Store ratings.
    ratings = apps.loc[apps["Rating"].between(1, 5), "Rating"]
    rating_chart = px.histogram(
        ratings,
        x="Rating",
        nbins=20,
        title="App Rating Distribution",
        labels={"Rating": "Rating (out of 5)", "count": "Number of Apps"},
        template="plotly_white",
    )

    # Group installs into logarithmic ranges so small and large counts are visible.
    install_edges = [0, 1, 10, 100, 1_000, 10_000, 100_000,
                     1_000_000, 10_000_000, 100_000_000, 1_000_000_000,
                     float("inf")]
    install_labels = [
        "0", "1–9", "10–99", "100–999", "1K–9.9K", "10K–99.9K",
        "100K–999.9K", "1M–9.9M", "10M–99.9M", "100M–999.9M", "1B+",
    ]
    valid_installs = apps.loc[apps["Installs"].ge(0), "Installs"]
    install_groups = pd.cut(
        valid_installs,
        bins=install_edges,
        labels=install_labels,
        right=False,
        include_lowest=True,
    )
    install_counts = (
        install_groups.value_counts(sort=False)
        .rename_axis("Install Range")
        .reset_index(name="Number of Apps")
    )
    install_chart = px.bar(
        install_counts,
        x="Install Range",
        y="Number of Apps",
        text="Number of Apps",
        title="App Install Distribution",
        template="plotly_white",
    )
    install_chart.update_traces(textposition="outside", cliponaxis=False)
    install_chart.update_xaxes(tickangle=-35)

    # Compare app counts using the valid Free and Paid type labels.
    app_types = apps.loc[apps["Type"].isin(["Free", "Paid"]), "Type"]
    type_counts = app_types.value_counts().rename_axis("App Type").reset_index(
        name="Number of Apps"
    )
    type_chart = px.bar(
        type_counts,
        x="App Type",
        y="Number of Apps",
        title="Free and Paid Apps",
        template="plotly_white",
        color="App Type",
    )

    # Summarize the number of apps updated in each year.
    update_years = (
        apps.dropna(subset=["Last Updated"])
        .assign(Year=lambda data: data["Last Updated"].dt.year)
        .groupby("Year")
        .size()
        .rename("Number of Apps")
        .reset_index()
    )
    updates_chart = px.line(
        update_years,
        x="Year",
        y="Number of Apps",
        markers=True,
        title="Apps Updated by Year",
        template="plotly_white",
    )

    # Count sentiment labels in the prepared review dataset.
    sentiment_counts = (
        reviews["Sentiment"].dropna().value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Number of Reviews")
    )
    sentiment_chart = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Number of Reviews",
        color="Sentiment",
        title="User Review Sentiment",
        template="plotly_white",
    )

    # Compare average ratings by category and show each category's app count.
    rating_by_category = (
        apps.dropna(subset=["Category", "Rating"])
        .groupby("Category")
        .agg(
            Average_Rating=("Rating", "mean"),
            Number_of_Apps=("App", "count"),
        )
        .query("Number_of_Apps >= 20")
        .sort_values("Average_Rating")
        .tail(10)
        .reset_index()
    )
    category_rating_chart = px.bar(
        rating_by_category,
        x="Average_Rating",
        y="Category",
        orientation="h",
        hover_data={"Number_of_Apps": True, "Average_Rating": ":.2f"},
        title="Average Rating by Category (at least 20 apps)",
        labels={"Average_Rating": "Average Rating", "Category": "Category"},
        template="plotly_white",
    )
    category_rating_chart.update_xaxes(range=[0, 5])

    return [
        category_chart,
        rating_chart,
        install_chart,
        type_chart,
        updates_chart,
        sentiment_chart,
        category_rating_chart,
    ]


def save_dashboard(charts):
    """Write all charts to one shareable HTML page."""
    sections = []
    for number, chart in enumerate(charts):
        # Load Plotly once; the remaining charts reuse the same library.
        plot = pio.to_html(
            chart,
            full_html=False,
            include_plotlyjs="cdn" if number == 0 else False,
            config={"responsive": True},
        )
        sections.append(f"<section>{plot}</section>")

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Google Play Store - Simple Main Project</title>
  <style>
    body {{ margin: 0; background: #f3f6f9; color: #202b38; font: 16px Arial, sans-serif; }}
    header {{ padding: 28px 5%; background: #183b56; color: white; }}
    header a {{ color: white; }}
    main {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 18px; max-width: 1200px; margin: 24px auto; padding: 0 18px; }}
    section {{ min-width: 0; padding: 12px; background: white; border: 1px solid #dfe4e8;
      border-radius: 8px; }}
    @media (max-width: 480px) {{ main {{ grid-template-columns: 1fr; padding: 0 12px; }} }}
  </style>
</head>
<body>
  <header>
    <a href="https://hhdmotivation.github.io/Google_Play_Store_Project/">Back to project home</a>
    <h1>Google Play Store - Main Project</h1>
    <p>Seven charts covering app categories, ratings, installs, app types, updates, and review sentiment.</p>
    <p>Revenue is not estimated in this simplified dashboard. Install counts are grouped into ranges.</p>
  </header>
  <main>
    {''.join(sections)}
  </main>
</body>
</html>
"""
    OUTPUT_FILE.write_text(page, encoding="utf-8")
    print(f"Dashboard saved to: {OUTPUT_FILE}")


def main():
    apps, reviews = load_data()
    charts = make_charts(apps, reviews)
    save_dashboard(charts)


if __name__ == "__main__":
    main()
