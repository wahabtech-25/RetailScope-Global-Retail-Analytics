# Phase 3: Complete Prediction Workflow Documentation

## 1. Overview

Phase 3 completes the end-to-end interactive prediction workflow in `D:\RetailScope\streamlit_app\app.py` connected to `D:\RetailScope\streamlit_app\model_inference.py`. A user can enter an individual order line, validate the 14 approved features, run live XGBoost inference using the frozen `0.80` loss threshold, inspect the result, clear stale outputs automatically on input changes or resets, and test multiple order lines sequentially.

---

## 2. Complete Five-Step Prediction Workflow

1. **Step 1 — Enter Order Information**
   - In Section A of `app.py`, the user enters all 14 approved features (`Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`, `Category`, `Sub-Category`, `Segment`, `Country`, `Market`, `Region`, `Ship Mode`, and `Order Priority`).
   - Selecting `Category` dynamically filters `Sub-Category` to valid sub-categories for that category.
2. **Step 2 — Validate Inputs**
   - Inputs are collected via `build_order_inputs()` and checked by `validate_order_inputs()` in `model_inference.py`.
   - Invalid or missing values are rejected with plain-English `ValueError` messages without silently substituting invented numbers.
3. **Step 3 — Predict Profitability**
   - Clicking **PREDICT PROFITABILITY** calls `predict_order_line()` in `model_inference.py` (no duplicate model logic in `app.py`).
   - `preprocess_order_inputs()` reproduces Phase 5 `pd.get_dummies` one-hot encoding and `.reindex(..., fill_value=0)` alignment across all 198 columns.
   - `loss_score = 1.0 - prob_profitable` is evaluated against `FROZEN_LOSS_THRESHOLD = 0.80`.
4. **Step 4 — Display the Prediction**
   - Section B renders:
     - **Predicted Class:** `PROFITABLE` (Green `#16866A`) or `LOSS-MAKING` (Red `#D95757`)
     - **Class Value:** `1` or `0`
     - **Model-Estimated Loss Score:** raw `loss_score` rounded to 4 decimal places
     - **Applied Decision Threshold:** `0.80`
     - **Business Interpretation:** clear explanation comparing `loss_score` against `0.80`
   - A warning banner clearly informs the user that `loss_score` is a raw model output score and **not** a calibrated real-world probability, and that predictions apply to individual order lines only.
5. **Step 5 — Enter Another Order (Stale Clearing & Reset)**
   - Every input widget binds `on_change=clear_prediction_state`, which clears `latest_prediction`, `prediction_error`, and `predicted_inputs` as soon as any field is edited.
   - As an extra safeguard before rendering Section B, `app.py` checks `st.session_state["predicted_inputs"] != current_order_inputs` and calls `clear_prediction_state()` so stale predictions are never shown after an input change.
   - Clicking **Reset Form** runs `reset_form_inputs()`, restoring all 14 `DEFAULT_INPUTS` values and clearing any previous prediction or error so a user can cleanly test another order.

---

## 3. Input Validation and Error Handling

Handled in `model_inference.py` (`validate_order_inputs`, `load_xgboost_model`, `load_feature_columns`) and caught safely in `app.py`:

- **Missing numerical values (`None`):** Rejected with `"Missing value for <field>. Please enter a valid number."`
- **Invalid numerical values (`bool`, non-numeric strings, `NaN`, `inf`):** Rejected with clear field-specific messages.
- **Invalid numeric bounds:**
  - `Sales <= 0`: `"Sales must be greater than 0."`
  - `Quantity < 1` or non-integer: `"Quantity must be a whole integer of at least 1."`
  - `Discount < 0.00` or `> 0.90`: `"Discount must be between 0.00 and 0.90."`
  - `Order Year` outside `2011–2030`, `Order Month` outside `1–12`, `Order Quarter` outside `1–4`, or non-integers: rejected with clear field messages.
- **Missing or empty categorical selections:** Rejected with `"<field> must be a non-empty text value."` or `"<field> cannot be empty."`
- **Model artifact loading errors:** `(FileNotFoundError, ValueError)` are surfaced cleanly in Section B; unexpected loading failures show a safe non-technical message without tracebacks.
- **Unexpected inference errors:** `ValueError` validation issues display `"Invalid input: ..."`; unexpected non-validation errors display `"An unexpected error occurred while running the prediction. Please verify your inputs or click Reset Form and try again."` without exposing tracebacks.

---

## 4. Tests Performed and Observed Results

All tests were executed after final Phase 3 code edits using `D:\RetailScope\.venv\Scripts\python.exe`:

1. **Beginner-Friendly Code Style Check (AST):**
   - `config.py`, `styles.py`, `model_inference.py`, `app.py` each passed with `lambdas=0`, `comps=0`, and `decorators=0`.
2. **Direct Workflow & Validation Tests (`verify_phase3.py`):**
   - **Order 1 (Profitable):** `Sales=420.00`, `Quantity=2`, `Discount=0.00`, `Technology / Phones`, `United States / US / West`, `2014-08 Q3` -> `predicted_class=1` (`PROFITABLE`), `loss_score=0.000164`, `threshold=0.80`.
   - **10 Invalid Input Cases:** `missing_sales`, `nan_sales`, `non_numeric_sales`, `negative_sales`, `zero_quantity`, `float_quantity`, `negative_discount`, `excessive_discount`, `missing_category`, and `empty_country` all raised clear `ValueError` messages.
   - **Session State Helpers:** `clear_prediction_state()` cleared stale results; `reset_form_inputs()` restored all 14 `DEFAULT_INPUTS` and cleared `latest_prediction`, `prediction_error`, and `predicted_inputs`.
   - **Order 2 (Loss-making):** `Sales=150.00`, `Quantity=4`, `Discount=0.70`, `Furniture / Tables`, `Turkey / EMEA / EMEA`, `High`, `2014-11 Q4` -> `predicted_class=0` (`LOSS-MAKING`), `loss_score=0.999833`, `threshold=0.80`.
3. **End-to-End Interactive UI Workflow (`streamlit.testing.v1.AppTest`):**
   - Note on sandbox behavior: Inside the restricted sandbox, `AppTest` exceeded the 25-second bounded timeout; running the bounded `AppTest` check with sandbox bypass cleanly completed in 11 seconds (`APPTEST_EXIT: 0`) and verified:
     - Initial render starts with `latest_prediction=None` and no warnings.
     - Default Order 1 click -> `PROFITABLE` (`class=1`, `loss_score=0.000117`).
     - Changing `Discount` to `0.70` immediately cleared `latest_prediction` (`UI_STALE_CLEARED_ON_CHANGE: True`).
     - Submitting Order 2 (`Sales=150.00`, `Quantity=4`, `Discount=0.70`, `Furniture / Tables`, `Corporate`, `EMEA`, `EMEA`, `Turkey`, `High`) -> `LOSS-MAKING` (`class=0`, `loss_score=0.999840`).
     - Clicking **Reset Form** restored defaults (`discount=0.00`, `sales=250.00`, `category="Technology"`) and cleared `latest_prediction`.
     - Submitting again after Reset returned `PROFITABLE` (`class=1`, `loss_score=0.000117`).
4. **Live Server Startup Check:**
   - Running `streamlit run D:\RetailScope\streamlit_app\app.py --server.headless true --server.port 8502` returned `HEALTH_OK=True` and `HTTP_STATUS=200`.
5. **Protected File Integrity (SHA-256 Unchanged):**
   - `models/xgboost_loss_prediction.json`: `1A74ADD032B7225DE5E58E4552E8058C1D424B025F3D29B52EB563E80419893E`
   - `models/xgboost_feature_columns.txt`: `62716740A413699A8C633936A21B2DAB7ABB1D7842B5370153B0250C5015BED5`
   - `data/processed/Global_Superstore_Cleaned.csv`: `1D6644FB8503BF81F95ACDB7E93812EAE5BA463792BAA6FE13F63E057A9138F9`
   - `data/raw/Global_Superstore2.csv`: `F4653031058BCE3C6C510E0D113144133B36F83FA9BF03C03D66CF6C0567B89C`

---

## 5. Limitations

- **Order-Line Scope:** Predictions apply only to individual order lines (`0` = Loss-making, `1` = Profitable); exact dollar profit and whole-transaction profit are not predicted.
- **Unverified Probability Calibration:** `loss_score` is a raw score derived from `1.0 - P(Profitable)` and should not be treated as a calibrated real-world probability.
- **Independent Calendar Inputs:** `Order Month` and `Order Quarter` are selected independently as approved Phase 5 features.
- **Phase 4 Scope:** Full 2014 test-set (`17,307` rows) prediction parity verification is reserved for Phase 4.
