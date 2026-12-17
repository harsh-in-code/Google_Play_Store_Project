# Google Play Store Data Analytics Project Report

## Executive Summary

This project explores Google Play Store app listings and user reviews through two related but separate workstreams: the Main Project and the Internship Assignment. The work includes dataset exploration, data-quality checks, app-data cleaning, review sentiment analysis, and interactive visualizations.

The original app dataset contains 10,841 records and 13 columns. The review dataset contains 64,295 records and 5 columns. In the saved sentiment-analysis workflow, 37,427 review records had text, 29,692 remained after review deduplication, and the final corrected app-review merge contained 28,250 records. Of those merged records, 18,140 were labeled Positive, 4,053 Neutral, and 6,057 Negative.

The project is descriptive: the charts summarize patterns in the available data, but do not establish that one app characteristic causes another. The dashboards are intended to help stakeholders explore app performance and user feedback and identify areas for further investigation.

## 1. Project Background

Google Play Store listings provide information about app categories, ratings, installs, size, price, and update history. User reviews add qualitative feedback and sentiment. This project combines these sources to create a reproducible analysis workflow and interactive dashboards for both technical and nontechnical audiences.

The repository contains:

- **Main Project** — dataset exploration, quality checks, cleaning, NLP review analysis, and the original dashboard.
- **Internship Assignment** — six additional interactive charts and a separate combined dashboard, built from the cleaned app dataset.

## 2. Objectives

1. Explore app categories, ratings, size, install levels, app types, prices, and updates.
2. Identify missing, invalid, duplicate, or inconsistent data that could affect analysis.
3. Prepare cleaned app and review datasets for downstream analysis.
4. Summarize user-review sentiment.
5. Present the work through interactive visualizations and dashboards.

## 3. Data Sources

The project data is stored in `Main_Project/datasets/`.

| Dataset | Recorded size | Use |
|---|---:|---|
| Google Play Store app data | 10,841 rows × 13 columns | App attributes, including category, rating, size, installs, type, price, genre, and last-updated date |
| User reviews | 64,295 rows × 5 columns | Review text and associated sentiment information |
| Cleaned app data | 10,841 rows × 15 columns | Standardized app fields used for analysis and visualizations |
| Cleaned reviews | 29,692 rows × 5 columns | Text-bearing reviews after the notebook's deduplication step |
| Final corrected app-review sentiment merge | 28,250 rows × 9 columns | Joined records used for the reported sentiment totals |

The figures above are the saved notebook outputs. Counts differ between intermediate and final tables because the workflow includes cleaning, deduplication, and corrected joins; the final corrected merge is used for the sentiment totals in this report.

## 4. Methodology

### 4.1 Exploration and data quality

The first notebooks inspect dataset dimensions, fields, missing values, duplicates, data types, and value formats. Values such as app size, installs, and price require conversion before they can be used as numeric measures.

In the data-quality assignment, 7,729 of the 10,841 app records were considered valid for a particular chart-ready subset; 3,112 were excluded from that subset because required chart fields were missing or invalid. This was a chart-specific selection, not a deletion of those rows from the complete cleaned dataset.

For that chart-ready subset, the saved notebook reports:

- Mean rating: approximately **4.17 out of 5**
- Mean app size: approximately **22.96 MB**
- Mean installs: approximately **8.42 million**
- Rating range: **1.0 to 5.0**

The mean install count is especially sensitive to a small number of very popular apps and should not be interpreted as the typical app's install count.

### 4.2 App-data cleaning

The app-cleaning notebook creates a working copy, converts fields needed for analysis, and saves a cleaned dataset with 15 columns. Its saved output reports one invalid rating and one missing update date. Cleaning and chart preparation are kept separate from the raw source files.

### 4.3 Review preparation and sentiment

The review workflow identifies missing review text and sentiment values, keeps records with review text, removes duplicate reviews, and joins reviews to app information. The notebook reports 37,427 records with review text and 29,692 after deduplication. A corrected merge produced 28,250 matched records for the final sentiment counts.

### 4.4 Visualization

The project uses Python notebooks and interactive Plotly HTML outputs. The internship assignment uses temporary chart-specific data subsets, so missing values in one chart do not automatically remove records from every other chart.

## 5. Results

### 5.1 Sentiment distribution

The final corrected merged dataset reports:

| Sentiment label | Records | Share of merged records |
|---|---:|---:|
| Positive | 18,140 | 64.2% |
| Neutral | 4,053 | 14.3% |
| Negative | 6,057 | 21.4% |
| **Total** | **28,250** | **100%** |

Positive labels form the largest group in this dataset, while approximately one in five records is labeled Negative. These figures describe the available labeled review records; they do not necessarily represent all Play Store users or current reviews.

### 5.2 Main Project dashboard

The Main Project dashboard presents app and review measures, including:

- Review sentiment and sentiment mix
- Apps by category and app type
- Rating distribution
- Install distribution
- Apps updated by year and update date
- Estimated revenue by category
- Top app genres

Revenue is an estimate based on app price and install count, not actual publisher revenue.

### 5.3 Internship Assignment dashboard

The separate assignment contains six interactive visualizations:

1. **Hexbin chart** — app size and rating.
2. **Sunburst chart** — category, app type, rating band, and install group.
3. **Calendar heatmap** — app update activity by date.
4. **Streamgraph** — update trends across categories over time.
5. **Clustered heatmap** — category performance across standardized metrics.
6. **Radar chart** — Free and Paid app comparisons using percentile-normalized metrics.

The source dataset does not include app release dates or a Country field. The time-based assignment charts therefore use the available `Last Updated` field, and category/app fields are used instead of country breakdowns.

## 6. Key Interpretation

- Ratings, installs, prices, and review sentiment provide complementary views of app performance; no single measure is sufficient on its own.
- The positive sentiment group is the largest in the final merged review sample, but the negative group is substantial enough to warrant deeper review analysis.
- Install counts are highly skewed, so medians, install bands, and category-level comparisons are generally more representative than a simple overall mean.
- Time-based results describe app update activity, not app launch or release trends.
- Interactive charts are exploratory tools. Any strategic decision should be checked against current store data and business metrics.

## 7. Limitations

1. **Coverage and age of data:** the project uses the supplied dataset snapshot, which may not reflect current Play Store listings or reviews.
2. **Missing fields:** country and consistent app-release-date fields are unavailable.
3. **Missing or invalid values:** chart-ready subsets exclude records when required fields are unusable; the excluded count is specific to the data-quality chart subset.
4. **Duplicate handling and joins:** saved intermediate notebook outputs include different row counts at different workflow stages. The final sentiment totals use the notebook's corrected 28,250-row merge. Re-running the notebooks in order is recommended before publishing revised statistics.
5. **Sentiment representativeness:** labels apply to the available text-bearing review sample and may not reflect the full user population.
6. **Revenue estimate:** price multiplied by installs is a rough proxy, not actual revenue, and does not account for subscriptions, refunds, regional pricing, or paid-install conversion.
7. **Descriptive analysis:** the project does not establish causal relationships or predict future app success.

## 8. Recommendations

- Refresh the app and review data before using the findings for current business decisions.
- Re-run the complete notebook sequence and reconcile intermediate row counts after any data or code changes.
- Add reliable country and app-release-date fields if geographic or launch-trend analysis is required.
- Use medians, percentiles, and clearly defined install bands alongside averages to reduce the effect of extreme values.
- Validate sentiment labels against a manually reviewed sample and document the classification method.
- Replace estimated revenue with verified revenue or monetization data where available.
- Treat the dashboards as a starting point for stakeholder questions, then investigate notable categories and negative-review themes in more detail.

## 9. Reproducibility and Deliverables

Run the Main Project notebooks in numerical order from `Main_Project/notebooks/`. The internship notebook is `Internship_Assignment/Internship_Assignment.ipynb`; it reads `Main_Project/datasets/Play_Store_Data_Cleaned.csv` and writes its chart HTML files to `Internship_Assignment/html_outputs/`.

The live project page and dashboards are available here:

- [Project overview and dashboard links](https://harsh-in-code.github.io/Google_Play_Store_Project/)
- [Main Project dashboard](https://harsh-in-code.github.io/Google_Play_Store_Project/Main_Project/outputs/dashboard.html)
- [Internship Assignment dashboard](https://harsh-in-code.github.io/Google_Play_Store_Project/Internship_Assignment/html_outputs/Internship_Dashboard.html)
