# RetailScope — Global Retail Intelligence & Analytics

> **Turning Retail Data into Business Insights.**

## Project Overview

**RetailScope** is a structured, reproducible end-to-end retail analytics and machine learning project built on the **Global Superstore** historical transaction dataset (2011–2014). It combines rigorous Python-based data engineering, exploratory business analysis, predictive modeling, and interactive Microsoft Power BI reporting to transform raw order-line records into actionable business intelligence.

---

## Business Problem

**Central Business Question:**  
> *"Is Global Superstore Growing Profitably, and What Should the Business Improve to Perform Better?"*

Global Superstore operates across multiple markets, regions, and countries, selling diverse product categories to Consumer, Corporate, and Home Office customer segments. Despite strong top-line sales activity, management needs clarity on:

- Which products, customers, and markets drive the highest sales and profit.
- Whether top-line revenue growth translates into sustainable profitability.
- Which products, countries, or regions suffer from low or negative profitability.
- How discounting practices affect profit margins and loss-making rates.
- How shipping modes and order priorities relate to dispatch intervals.
- Whether Machine Learning can proactively flag potentially loss-making transactions.

All analysis is structured around **18 finalized business questions (Q1–Q18)** spanning five analytical categories: Finding Patterns, Categorizing Things, Discovering Connections, Spotting Anomalies, and Making Predictions (see [AGENT_RULES.md](AGENT_RULES.md)).

---

## Project Objectives

1. **Audit & Preserve Raw Data:** Inspect and validate `Global_Superstore2.csv` without modifying the original source file.
2. **Clean & Engineer Reliable Features:** Standardize dates, types, missing values, and derived metrics (such as profit margin and order-to-ship dispatch time) in reproducible Python modules.
3. **Answer Business Questions Q1–Q16:** Perform rigorous order-line, order-level (`Order ID`), customer-level, and regional analyses with clear visualizations and summary tables.
4. **Build Predictive & Forecasting Insights (Q17–Q18):** Train a leakage-free primary Machine Learning classification model to identify potentially loss-making transactions, and evaluate historical monthly trends for future planning.
5. **Deliver Executive Dashboards:** Export clean, analysis-ready datasets for interactive Microsoft Power BI dashboards.

---

## Technology Stack

| Layer | Tools |
| :--- | :--- |
| **Data Processing & Analysis** | Python, Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **Machine Learning** | Scikit-learn, XGBoost |
| **Interactive Exploration** | Jupyter Notebook |
| **Business Dashboards** | Microsoft Power BI |

---

## Directory Structure

```text
RetailScope/
├── data/
│   ├── raw/                  # Immutable original dataset (Global_Superstore2.csv)
│   ├── processed/            # Cleaned and feature-engineered datasets
│   └── exports/
│       └── power_bi/         # Curated tables exported for Microsoft Power BI
├── notebooks/                # Jupyter notebooks for exploration, analysis, and modeling
├── src/
│   └── retailscope/          # Reusable Python modules for data, analysis, and ML
├── models/                   # Saved trained ML models and evaluation artifacts
├── reports/
│   ├── figures/              # Saved charts and plots
│   └── tables/               # Saved summary CSV/markdown tables
├── tests/                    # Automated validation and unit tests
├── docs/                     # Technical notes, data dictionary, and phase documentation
├── requirements.txt          # Minimal Python dependencies
├── README.md                 # Project overview and usage guide
├── AGENT_RULES.md            # Permanent rules, dataset limits, and 18 business questions
└── .gitignore                # Git exclusions for environments, caches, and temp files
```

---

## Development Phases

RetailScope is developed incrementally in strict, user-approved phases:

- **Phase 0 — Project Initialization (Completed):** Set up repository structure, governance rules (`AGENT_RULES.md`), documentation (`README.md`), minimal `requirements.txt`, and `.gitignore`.
- **Phase 1 — Environment Setup & Raw Data Audit (Planned):** Install dependencies, verify `data/raw/Global_Superstore2.csv`, inspect schema, dimensions, missing values, duplicates, and zero-profit edge cases.
- **Phase 2 — Data Cleaning & Feature Engineering (Planned):** Build reproducible cleaning pipelines, derive order-to-ship intervals and profit metrics, and save validated datasets to `data/processed/`.
- **Phase 3 — Exploratory Data Analysis (Q1–Q16) (Planned):** Answer pattern, segmentation, correlation, and anomaly questions with validated tables and visual figures.
- **Phase 4 — Machine Learning & Forecasting (Q17–Q18) (Planned):** Train and evaluate the loss-making transaction classifier (Scikit-learn / XGBoost) without data leakage, and analyze sales trend forecasts.
- **Phase 5 — Power BI Export & Final Reporting (Planned):** Export clean fact/dimension tables to `data/exports/power_bi/` and connect them to Microsoft Power BI dashboards.

---

## How the Project Will Work

1. **Raw Data Remains Untouched:** `Global_Superstore2.csv` is placed in `data/raw/` and treated as read-only.
2. **Modular Python Pipeline:** Reusable functions in `src/retailscope/` handle data loading, validation, cleaning, feature engineering, and modeling, backed by unit tests in `tests/`.
3. **Notebooks for Narrative & Visuals:** Jupyter notebooks in `notebooks/` import from `src/retailscope/` to run step-by-step analyses and generate charts in `reports/figures/` and tables in `reports/tables/`.
4. **Power BI Integration:** Curated datasets in `data/exports/power_bi/` serve as the single source of truth for interactive Power BI dashboards.
5. **Phase-Gated Workflow:** Each phase ends with verification outputs and awaits explicit approval before proceeding.
