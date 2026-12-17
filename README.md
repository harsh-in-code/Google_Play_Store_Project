# Google Play Store Data Analytics Project

**Live project page:** [View the overview and both dashboards](https://harsh-in-code.github.io/Google_Play_Store_Project/)

**Project report:** [Read the full project report](./PROJECT_REPORT.md)

## Project Overview

This project analyzes Google Play Store app data to understand app ratings, size, category, app type, installs, updates, revenue, and user sentiment. It combines exploratory data analysis, data cleaning, NLP-based review analysis, and interactive visualizations.

The repository contains two parts:

- **Main Project**: cleaned datasets, analysis notebooks, NLP work, and dashboard outputs.
- **Internship Assignment**: a stakeholder-facing assignment notebook, six interactive chart deliverables, and a combined dashboard.

## Business Objectives

- Compare free and paid app characteristics.
- Identify high-performing categories and genres.
- Examine relationships between app size, rating, installs, and revenue.
- Analyze review sentiment and update trends.
- Present findings through interactive dashboards for nontechnical stakeholders.

## Project Structure

```text
Google_Play_Store_Project/
|-- README.md
|-- requirements.txt
|-- Main_Project/
|   |-- datasets/
|   |-- notebooks/
|   `-- outputs/
`-- Internship_Assignment/
    |-- README.md
    |-- Internship_Assignment.ipynb
    `-- html_outputs/
```

## Deliverables

| Deliverable | Location | Purpose |
|---|---|---|
| Main-project dataset exploration | `Main_Project/notebooks/01_Dataset_Exploration.ipynb` | Initial dataset profiling and exploration |
| Data-quality analysis | `Main_Project/notebooks/02_Data_Quality_Assignment.ipynb` | Identify missing values and data-quality issues |
| App-data cleaning | `Main_Project/notebooks/03_App_Data_Cleaning.ipynb` | Standardize and clean app data |
| Sentiment analysis | `Main_Project/notebooks/04_Review_Sentiment_NLP.ipynb` | Analyze sentiment in user reviews |
| Sentiment dashboard | `Main_Project/notebooks/05_Sentiment_Dashboard.ipynb` | Build dashboard views for review analysis |
| Internship dashboard | `Internship_Assignment/html_outputs/Internship_Dashboard.html` | Combined stakeholder view |

Open the dashboard HTML files directly in a web browser. The Plotly HTML outputs are interactive and do not require a running server.

## Data

The main datasets are stored in `Main_Project/datasets/`:

- Google Play Store app data
- Raw and cleaned app datasets
- Raw and cleaned user-review datasets
- Sentiment-analysis dataset

The internship notebook uses `Main_Project/datasets/Play_Store_Data_Cleaned.csv`. The original data is not modified by the notebook.

## Data Limitations

- Country information is not available in the cleaned app dataset.
- App-release dates are not available; update-date information is used for time-based analysis.
- Values are cleaned or excluded only from the temporary data used for each relevant chart.
- Interactive chart patterns based on unavailable source fields are adapted to fields that exist in the dataset.

## Setup

Python 3.10 or a newer supported Python 3 release is recommended.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install Jupyter if it is not already available:

```powershell
pip install jupyter
```

## Run the Assignment

1. Activate the virtual environment.
2. Open `Internship_Assignment/Internship_Assignment.ipynb` in VS Code or Jupyter.
3. Select the project Python environment as the notebook kernel.
4. Run every cell from top to bottom.
5. Open `Internship_Assignment/html_outputs/Internship_Dashboard.html` or any chart HTML file in a browser.

## Reproduce the Main Analysis

Run the notebooks in `Main_Project/notebooks/` in numbered order:

1. `01_Dataset_Exploration.ipynb`
2. `02_Data_Quality_Assignment.ipynb`
3. `03_App_Data_Cleaning.ipynb`
4. `04_Review_Sentiment_NLP.ipynb`
5. `05_Sentiment_Dashboard.ipynb`
