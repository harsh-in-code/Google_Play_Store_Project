# Main Project

## Purpose

This section contains the original data-analysis workflow: exploratory analysis, data-quality checks, app-data cleaning, NLP review analysis, and interactive visualization.

## Folder Contents

### `datasets/`

- Raw Google Play Store app data
- Cleaned app data
- Raw user reviews
- Cleaned user reviews
- Sentiment-analysis output

### `notebooks/`

Run these notebooks in numbered order:

1. `01_Dataset_Exploration.ipynb` - profile and explore the source data
2. `02_Data_Quality_Assignment.ipynb` - identify missing, invalid, and inconsistent values
3. `03_App_Data_Cleaning.ipynb` - standardize app and review datasets
4. `04_Review_Sentiment_NLP.ipynb` - classify and summarize review sentiment
5. `05_Sentiment_Dashboard.ipynb` - build interactive sentiment views

### `outputs/`

Contains the original Plotly HTML charts, dashboard, and dashboard support files.

Open `outputs/dashboard.html` in a browser for the main interactive dashboard.

## Outputs

- App category, app-type, installs, rating, revenue, update, and sentiment visualizations
- Install distribution grouped into readable powers-of-ten ranges, including zero-install apps
- Interactive dashboard HTML
- Cleaned datasets used by downstream analysis
- NLP sentiment-analysis results

## Relationship to the Internship Assignment

The reproducible stakeholder assignment is maintained separately in `../Internship_Assignment/`. It uses the cleaned app dataset and creates a second set of six visualizations plus a combined dashboard.
