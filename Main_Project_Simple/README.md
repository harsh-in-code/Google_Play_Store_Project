# Simple Main Project

This folder contains a short, step-by-step Jupyter workflow for analyzing the Play Store app and review data. It uses four notebooks and displays charts inside Jupyter; it does not generate HTML dashboards.

## Folder structure

```text
Main_Project_Simple/
|-- notebooks/
|   |-- 01_data_exploration.ipynb
|   |-- 02_data_cleaning.ipynb
|   |-- 03_combine_datasets.ipynb
|   `-- 04_visualizations.ipynb
|-- data/
|   |-- raw/
|   |   |-- Play Store Data.csv
|   |   `-- User Reviews.csv
|   `-- processed/       created by the cleaning notebooks
|-- requirements.txt
`-- README.md
```

## Run the notebooks in order

Use Python 3.10 or newer. From a terminal opened in `Main_Project_Simple`, run:

```powershell
py -m pip install -r requirements.txt
py -m jupyter notebook
```

Open the `notebooks` folder, then run each notebook from top to bottom:

1. `01_data_exploration.ipynb` — inspect both source datasets, missing values, and duplicates.
2. `02_data_cleaning.ipynb` — clean app and review data separately. The original CSVs remain unchanged. Cleaned CSVs are saved to `data/processed/`.
3. `03_combine_datasets.ipynb` — join the cleaned reviews to app information and save `Play_Store_Reviews_Combined.csv`.
4. `04_visualizations.ipynb` — create seven inline charts using the cleaned and combined data.

The notebooks also work when opened in VS Code. Select a Python kernel with the packages in `requirements.txt`.

## Charts

The visualization notebook covers app categories, ratings, install ranges, free versus paid apps, update years, review sentiment, and average rating by category.
