# Internship Assignment

This folder contains the beginner-friendly notebook with all six chart implementations:

- `Internship_Assignment.ipynb`

Run notebook cells from top to bottom. It displays each chart inline, saves six interactive Plotly charts, and builds `Internship_Dashboard.html` in `html_outputs/`.

## Chart Summary

1. Hexagonal-bin chart of app size and rating.
2. Sunburst chart using category, app type, rating band, and install group.
3. Calendar heatmap adapted to app update dates.
4. Streamgraph adapted to category app-update trends.
5. Z-score clustered heatmap for category performance metrics.
6. Percentile-normalized radar chart comparing Free and Paid apps.

## Data Preparation

The notebook uses `Main_Project/datasets/Play_Store_Data_Cleaned.csv`. Invalid numeric values and missing chart fields are excluded only from the relevant temporary chart data. The original CSV is not changed.

The dataset does not contain app-release dates or a Country field. Charts requiring unavailable time or country data use `Last Updated` and the existing category/app fields instead.
