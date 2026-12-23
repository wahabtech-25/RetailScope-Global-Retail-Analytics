# RetailScope — Predictive Analytics Streamlit Application

## A. Project Overview

**RetailScope — Global Retail Intelligence & Analytics** (*Turning Retail Data into Business Insights*) investigates the historical profitability of Global Superstore transactions (2011–2014). While the Power BI dashboard visualizes historical performance and saved 2014 evaluations, this **Streamlit application** provides an interactive interface connected directly to the trained Phase 5 XGBoost classification model so users can test individual order-line inputs and view live model predictions.

---

## B. Application Purpose

The application predicts whether an **individual retail order line** is likely to be:

- **PROFITABLE (`Class = 1`)**
- **LOSS-MAKING (`Class = 0`)**

Predictions are generated live using the pre-trained Phase 5 XGBoost model and the frozen `0.80` loss-making decision threshold.

---

## C. Technology Stack

All application components run inside the existing project virtual environment (`D:\RetailScope\.venv`) using only verified installed packages:

- **Python** (`3.12.15`)
- **Streamlit** (`1.68.0`) — interactive web interface
- **Pandas** (`3.1.2`) — input DataFrame construction, one-hot encoding, and 198-column alignment
- **NumPy** (`2.5.5`) — numeric array handling
- **XGBoost** (`3.4.1`) — loads and runs the existing trained `XGBClassifier` (`models/xgboost_loss_prediction.json`)
- **Scikit-learn** (`1.10.0`) — required runtime dependency for the `XGBClassifier` estimator interface

No additional ML algorithms or external libraries are used.

---

## D. Model Information

- **Model Artifact:** `models/xgboost_loss_prediction.json` (Phase 5 `XGBClassifier`, not retrained)
- **Encoded Column Reference:** `models/xgboost_feature_columns.txt` (`198` columns in exact training order)
- **Approved Input Features (14 total):**
  - **6 Numerical Features:** `Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`
  - **8 Categorical Features:** `Category`, `Sub-Category`, `Segment`, `Country`, `Market`, `Region`, `Ship Mode`, `Order Priority`
- **Preprocessing Pipeline:** Inputs are converted into a 1-row DataFrame, one-hot encoded with `pd.get_dummies(..., dtype=int)`, and aligned to the exact 198 training columns with `.reindex(columns=training_feature_columns, fill_value=0)`.
- **Class Definitions:**
  - `1 = Profitable` (`Profit > 0`)
  - `0 = Loss-making` (`Profit < 0`)
- **Score Calculation & Frozen Threshold:**
  - `prob_profitable = model.predict_proba(aligned_df)[:, 1]`
  - `loss_score = 1.0 - prob_profitable`
  - If `loss_score >= 0.80`, the order line is classified as **LOSS-MAKING (`0`)**.
  - Otherwise (`loss_score < 0.80`), it is classified as **PROFITABLE (`1`)**.

---

## E. Application Workflow

1. **Enter Order Information:** Fill in the 14 approved order-line fields in **Section A**. Changing `Category` automatically updates available `Sub-Category` options.
2. **Validate Inputs:** All numerical bounds (`Sales > 0`, integer `Quantity >= 1`, `Discount` between `0.00` and `0.90`, valid calendar integers) and non-empty categorical selections are checked before inference.
3. **Click Predict Profitability:** Clicking **PREDICT PROFITABILITY** passes the 14 inputs to `predict_order_line()` in `model_inference.py`, runs exact Phase 5 preprocessing, and executes XGBoost inference.
4. **View Prediction:** **Section B** displays the Predicted Class (`PROFITABLE` in green `#16866A` or `LOSS-MAKING` in red `#D95757`), Class Value (`1` or `0`), Model-Estimated Loss Score, Applied Threshold (`0.80`), and a short business interpretation.
5. **Reset and Enter Another Order:** Editing any input field clears stale prediction output automatically. Clicking **Reset Form** restores all 14 default values and clears Section B so another order can be tested immediately.

---

## F. Project Folder Structure

```text
D:\RetailScope\
├── models\
│   ├── xgboost_loss_prediction.json      # Frozen Phase 5 XGBoost model
│   └── xgboost_feature_columns.txt       # Exact 198 encoded column names
└── streamlit_app\
    ├── .streamlit\
    │   └── config.toml                   # RetailScope Corporate Light theme
    ├── docs\
    │   ├── phase_0_audit.md              # Phase 0 model and artifact audit
    │   ├── phase_1_interface.md          # Phase 1 interface documentation
    │   ├── phase_2_model_integration.md  # Phase 2 XGBoost integration report
    │   ├── phase_3_prediction_workflow.md# Phase 3 workflow documentation
    │   └── phase_4_testing.md            # Phase 4 full verification report
    ├── app.py                            # Main Streamlit entry point & UI
    ├── config.py                         # Palette, paths, features, options
    ├── model_inference.py                # Loading, validation, preprocessing, inference
    ├── styles.py                         # Custom CSS and RetailScope header
    └── README.md                         # Beginner-friendly application guide
```

---

## G. Installation and Run Instructions

This application reuses the existing project virtual environment (`D:\RetailScope\.venv`). No extra package installation is needed.

### Recommended Launch Command (Windows PowerShell)

```powershell
cd D:\RetailScope\streamlit_app

& "D:\RetailScope\.venv\Scripts\python.exe" -m streamlit run app.py
```

Running `python -m streamlit` explicitly guarantees that Streamlit executes inside `D:\RetailScope\.venv` and avoids Windows `PATH` issues that can occur when running a standalone `streamlit` command from outside an activated environment.

After starting, open the local URL printed in the terminal (typically `http://localhost:8501`) in your browser. Press `Ctrl + C` in PowerShell to stop the server.

---

## H. Application Limitations

- **Order-Line Scope Only:** Predictions classify individual order lines (`Profitable` vs. `Loss-making`), not total multi-line transactions, and break-even lines (`Profit == 0`) were excluded from binary training.
- **No Exact Dollar Profit Prediction:** The model does not forecast exact profit amounts or dollar margins.
- **Uncalibrated Score:** The displayed `loss_score` is a raw score computed as `1.0 - P(Profitable)` and is **not** a calibrated real-world probability, because probability calibration has not been independently verified.
- **Historical Data Coverage:** Training (`2011–2012`) and validation (`2013`) cover 2011–2013, and the independent test set covers `2014`.
- **Future-Year Predictions:** Entering an `Order Year` outside `2011–2014` triggers a warning banner because years after 2014 have not been independently validated.
- **Unknown Categorical Values:** Any category/country absent from the 2011–2012 training columns (such as the six 2013–2014-only countries: `Bahrain`, `Chad`, `Equatorial Guinea`, `Eritrea`, `Montenegro`, and `Slovenia`) receives all-zero dummy encoding for that feature, reproducing the verified Phase 5 behavior.
