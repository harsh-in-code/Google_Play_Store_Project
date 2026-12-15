# Simple Main Project

This is a compact, separate version of the Google Play Store main project. It uses one Python script and two cleaned CSV files to create one interactive dashboard with seven charts.

## Folder contents

```text
Main_Project_Simple/
|-- dashboard.py
|-- README.md
|-- requirements.txt
|-- data/
|   |-- Play_Store_Data_Cleaned.csv
|   `-- Play_Store_Sentiment_Analysis.csv
`-- dashboard.html       created when the script runs
```

## Charts

1. Top app categories
2. App rating distribution
3. App install distribution, grouped into ranges
4. Free and Paid app counts
5. Apps updated by year
6. User review sentiment
7. Average rating by category, for categories with at least 20 apps

The dashboard uses the data included in `data/`. The source CSV files are not changed.

## Run it

Python 3.10 or newer is recommended.

1. Open a terminal in `Main_Project_Simple`.
2. Install the two required libraries:

```powershell
py -m pip install -r requirements.txt
```

3. Generate the dashboard:

```powershell
py dashboard.py
```

4. Open `dashboard.html` in a browser. An internet connection is needed to load Plotly's chart library.

## Data notes

- The install chart uses logarithmic ranges and includes apps with zero installs.
- Each chart excludes only rows that are missing values needed for that chart.
- The sentiment chart summarizes labels in the included sentiment dataset.
- These charts describe the available dataset; they do not prove cause and effect.
