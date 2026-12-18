# Mutual Fund Data Ingestion and Analytics

## Project Overview

This project focuses on collecting, inspecting, and validating mutual fund datasets using Python. It also fetches live Net Asset Value (NAV) information from the MFAPI API.

## Objectives

- Load and inspect mutual fund CSV datasets using Pandas.
- Fetch live NAV data for selected mutual fund schemes.
- Explore fund houses, categories, sub-categories, and risk grades.
- Validate AMFI scheme codes between fund master and NAV history.
- Generate data quality reports.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Requests
- SQLAlchemy
- SciPy
- Jupyter Notebook
- Git and GitHub

## Project Structure

```text
mutual-fund-data-ingestion/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── sql/
├── dashboard/
├── reports/
├── src/
│   └── fund_master_analysis.py
├── data_ingestion.py
├── live_nav_fetch.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup Instructions

Clone the repository:

```bash
git clone https://github.com/pawarpranali2806-spec/mutual-fund-data-ingestion.git
cd mutual-fund-data-ingestion
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Scripts

Inspect the available CSV datasets:

```bash
python data_ingestion.py
```

Fetch live NAV data:

```bash
python live_nav_fetch.py
```

Analyze fund master data and validate AMFI codes:

```bash
python src/fund_master_analysis.py
```

## Data Source

Live NAV data is retrieved from [MFAPI](https://www.mfapi.in/).

The project uses mutual fund datasets provided for the Bluestock Mutual Fund Analytics capstone project.

## Reports Generated

- `reports/dataset_inspection_summary.csv`
- `reports/amfi_code_validation.csv`
- `reports/data_quality_summary.txt`
- `data/raw/nav_fetch_summary.csv`

## Data Quality Note

The API response for scheme code `125497` identifies the scheme as SBI Small Cap Fund – Direct Plan – Growth, whereas the assignment labels this code as HDFC Top 100 Direct. This discrepancy is recorded for verification rather than treating the API result as HDFC data.

## Project Status

**Day 1 – Data Ingestion:** Completed

- Dataset inspection
- Live NAV fetching
- Fund master exploration
- AMFI scheme code validation
- Data quality reporting

---

Developed as part of the Bluestock Fintech internship project.
