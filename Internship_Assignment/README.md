# Internship Assignment

## Purpose

This assignment converts the cleaned Google Play Store dataset into a set of interactive, stakeholder-friendly visualizations. The notebook also combines the charts into one dashboard that can be opened in a web browser.

## Deliverables

- `Internship_Assignment.ipynb`: complete reproducible implementation
- `html_outputs/Internship_Dashboard.html`: combined interactive dashboard
- Six interactive HTML chart outputs in `html_outputs/`

## Chart Guide

| Chart | Interactive HTML file | Business question |
|---|---|---|
| Hexbin | `Chart_1_Hexbin.html` | How do app size and rating relate to each other? |
| Sunburst | `Chart_2_Sunburst.html` | How are app categories distributed across type, rating, and installs? |
| Calendar heatmap | `Chart_3_Calendar_Heatmap.html` | On which dates were apps most frequently updated? |
| Streamgraph | `Chart_4_Streamgraph.html` | How did update activity change across top categories over time? |
| Clustered heatmap | `Chart_5_Clustered_Heatmap.html` | Which categories perform differently across standardized metrics? |
| Radar chart | `Chart_6_Radar.html` | How do Free and Paid apps compare across percentile-normalized metrics? |

The stakeholder can hover over chart elements for values and use Plotly controls to zoom or download plots where available.

## Data Source

The notebook reads `../Main_Project/datasets/Play_Store_Data_Cleaned.csv`. It does not overwrite the source dataset.

Invalid numeric values and missing chart fields are excluded only from the temporary subset used by each chart. This keeps unrelated visualizations unaffected by missing values.

## Adaptation for Available Data

The source dataset does not provide:

- A Country field
- A consistent app-release-date field

Where the chart specification normally uses those fields, this project uses:

- Existing category and app fields for category and app-type analysis
- `Last Updated` for calendar and update-trend analysis

## Run Instructions

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install jupyter
```

Open `Internship_Assignment.ipynb` in Jupyter or VS Code, select the project kernel, and run all cells from top to bottom.

The notebook displays charts inline and writes the HTML files to `html_outputs/`. Open `html_outputs/Internship_Dashboard.html` in a browser to view the complete dashboard.
