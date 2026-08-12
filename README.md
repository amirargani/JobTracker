# Job Application Dashboard

[![License](https://img.shields.io/badge/License-Apache_2.0-D22128?style=for-the-badge&logo=apache)](LICENSE.txt)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.34%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

🇩🇪 [Deutsche Version](docs/DE.md)

An interactive, premium dashboard built with **Streamlit** to track, analyze, and visualize job applications. The application dynamically fetches live data from Google Sheets, groups roles into categories, and calculates response statistics.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Installation & Setup](#installation--setup)
- [Run](#run)
- [Project Structure](#project-structure)
- [Data Pipeline & Categorization](#data-pipeline--categorization)
- [UI Components](#ui-components)
- [Changelog](#changelog)

---

## Project Overview

This application acts as a real-time dashboard tracking the progress of active and historical job applications. It connects to a Google Sheets document, processes dates and categories, and provides visual analytics on response times, categories, and timelines.

| | |
|---|---|
| **Data Source** | Google Sheets Excel Export (`YOUR_SHEET_ID_HERE`) |
| **Caching** | `st.cache_data` with a 60-second TTL (Time To Live) |
| **Design Theme** | Dark Mode (configurable in `.streamlit/config.toml`) |
| **Main Framework** | Streamlit + Plotly Express |

---

## Installation & Setup

1. Install the required Python packages on your system:

```bash
pip3 install streamlit plotly pandas openpyxl python-dotenv
```

2. Set up your environment variables:
   Copy the example environment file to `.env` and fill in your actual Google Sheet export URL:
```bash
cp .env.example .env
```

---

## Run

To start the Streamlit application locally, execute the following command in the project root:

```bash
streamlit run app.py
```

If `streamlit` is not directly in your system's `PATH`, use Python to start it:

```bash
python3 -m streamlit run app.py
```

By default, the application will launch and be accessible at `http://localhost:8501`.

### Running Tests

To execute the automated unit tests, run:

```bash
python3 -m pytest tests/
```

---

## Project Structure

```text
Bewerbung/
├── .streamlit/
│   └── config.toml                         # Theme configuration (Dark Mode)
├── .agents/
│   ├── AGENTS.md                           # Workspace-scoped guidelines and rules
│   └── skills/
│       └── developing-with-streamlit       # Symlink to Streamlit development skill
├── docs/
│   └── DE.md                               # Project documentation (German)
├── src/
│   ├── data/
│   │   ├── __init__.py
│   │   └── data_loader.py                  # Live Google Sheets fetcher & job classifier
│   └── ui/
│       ├── __init__.py
│       ├── charts.py                       # Pivot tables, distributions, and bar charts
│       ├── details_table.py                # Main interactive data table
│       ├── filters.py                      # Multi-select filters (Status, Category, Year)
│       ├── kpis.py                         # Metrics (Applications, Companies, Rejections)
│       ├── sidebar.py                      # Control panel with reload & cache clearing
│       └── translations.py                 # English/German UI dictionary
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py                 # Tests for position category classification
│   ├── test_load_data.py                   # Mock tests for live Excel data loader
│   └── test_translations.py                # Verification tests for bilingual key symmetry
├── .env.example                            # Template for environment variables
├── .gitattributes                          # Git line-endings standardization
├── .gitignore                              # Git ignore specifications (ignores .env)
├── app.py                                  # Entry point of the Streamlit application
├── README.md                               # Project documentation (English)
├── requirements.txt                        # Project dependencies list
└── setup.py                                # Packaging and dependency configuration
```


---

## Data Pipeline & Categorization

### Google Sheets / Excel Schema
The input spreadsheet (Google Sheet or Excel file) must contain the following columns:
- **`Date`**: The application date (e.g. `DD.MM.YYYY`).
- **`Company Name`** (or `Company`): Name of the company.
- **`Position`**: The job title (used for automated role categorization).
- **`Response`** (or `Status`): The status of the application (e.g. `"Open"`, `"Rejection"`, `"Offer"`; empty values default to `"Open"`).
- **`Rejection Date`**: The date of rejection (used to calculate response duration).
- **`Invitation Date`**: The date of interview invitation.
- **`Link`**: URL of the job advertisement.
- **`Link.1`**: Additional notes or secondary links.

### Processing Steps
1. **Google Sheets Download**: The `load_data` utility fetches the dynamic Excel export from Google Sheets via an SSL-unverified context (optimized for macOS compatibility).
2. **Data Cleaning**: Empty fields in the **Response** column are filled with `"Open"`. Year fields are extracted from application dates.
3. **Application Duration**: Calculates the elapsed time (in days) between the application date (`Date`) and the rejection date (`Rejection Date`).
4. **Role Classification**: Applications are grouped into specific domains using regex patterns:
    - **AI Engineer**
    - **Data Scientist**
    - **Data Engineer**
    - **Data Analyst**
    - **Software Developer**
    - **Fullstack Developer**
    - **Backend Developer**
    - **Developer Business Central**
    - **Integration Engineer**
    - **Automation Manager**
    - **Sonstige**

---

## UI Components

- **Language Selector**: A toggle (via `st.segmented_control`) in the sidebar to switch the entire dashboard interface, labels, and chart annotations between English and German.
- **Control Sidebar**: Shows the last data refresh timestamp and offers a manual cache refresh button (`st.cache_data.clear()`).
- **Filter Row**: Horizontal multi-select filter widgets allowing quick filtering by response status, category, and calendar year.
- **KPI Metrics**: Real-time summary displaying counts for total applications, unique companies, unique categories, rejections, and open applications.
- **Pivot Table & Pie Chart**: A comparative pivot table displaying responses across roles, paired with a category distribution pie chart.
- **Rejection Details**: Bar charts showing rejections by category and year, and response duration analysis (Average, Median, Min, Max days to respond).
- **Trends & Timelines**: A monthly application count trend line chart, and monthly average rejection response time timeline.
- **Interactive Details Table**: An interactive data viewer with hidden internal columns for raw rows inspection.

---

## Changelog

### v1.0
- **Flexible Column Mapping**: Integrated dynamic column mapping to support both German (`Datum`, `Firmenname`, etc.) and English (`Date`, `Company Name`, etc.) column headers in the source spreadsheet, including automatic standardization of English status values (`"Open"`, `"Rejection"`, `"Offer"`).
- **Automated Testing Suite**: Added a local `pytest` unit test suite to validate role categorization (covering all major categories including `Integration Engineer`, `Automation Manager`, and `Backend Developer`), translation key symmetry between English and German, and mocked dynamic Excel data loader workflows.
- **Git & Environment Configuration**: Added `.gitignore` to prevent tracking of local virtual environments, Python caches, and `.env` secrets. Created `.gitattributes` to enforce standardized LF line endings, and `.env.example` as a setup template.
- **Bilingual Interface**: Implemented a full German and English localization toggle (via `st.segmented_control`) that translates UI controls, KPI metrics, pivot tables, chart axes/legends, and DataFrame values dynamically. Defaults to English (EN) and is persisted in the browser's `localStorage` across refreshes.
- **Live Google Sheets Sync**: Configured dynamic spreadsheet downloading and auto-refresh caching.
- **Interactive Visualizations**: Created Plotly line, bar, and pie charts integrated with Streamlit filters.
- **Duration Metrics**: Implemented average/median tracking for application response times.
- **Custom MutationObserver**: Added a custom HTML/JS component (`st.components.v2`) to rename English `"Select all"` text inside widgets to `"Alle"`.
- **Skill Symlink Resolution**: Resolved local agent environment load errors by fixing the `.agents/skills` relative symlink.
- **Role Correction**: Added support for `"BI Engineer"` positions under the **Data Analyst** category mapping rules.
