# Phase 4: Final Testing, Verification & Documentation

## 1. Overview

Phase 4 provides end-to-end verification of the completed RetailScope Streamlit application inside `D:\RetailScope\streamlit_app\`. This phase independently verifies:

- Full 17,307-row prediction parity against saved Phase 5 test outputs (`reports/tables/phase5/test_predictions.csv`).
- Exact 198-column preprocessing and `0.80` frozen threshold logic.
- Input validation, error handling, reset/sequential prediction flow, and `Order Year` historical-domain warnings.
- Live application startup using `python -m streamlit run app.py`.
- Integrity of all protected model, dataset, notebook, report, and Power BI files.

---

## 2. Test Environment and Package Versions

All tests ran inside the existing project virtual environment (`D:\RetailScope\.venv`):

- **Operating System:** Windows 11 (`Windows-11-10.0.26300-SP0`)
- **Python:** `3.12.15`
- **Streamlit:** `1.68.0`
- **Pandas:** `3.1.2`
- **NumPy:** `2.5.5`
- **XGBoost:** `3.4.1`
- **Scikit-learn:** `1.10.0`

No additional libraries were installed in Phase 4.

---

## 3. Model Loading, 198-Feature Verification & Preprocessing Check

Verified via `model_inference.py`:

- **Model File:** `models/xgboost_loss_prediction.json` loaded into `XGBClassifier` with `n_features_in_ == 198` and `classes_ == [0, 1]`.
- **Feature List:** `models/xgboost_feature_columns.txt` loaded `198` column names in exact Phase 5 training order (`6` numerical features + `192` one-hot encoded columns across the `8` categorical features).
- **Approved Inputs Only:** Only the `14` approved inputs (`Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`, `Category`, `Sub-Category`, `Segment`, `Country`, `Market`, `Region`, `Ship Mode`, `Order Priority`) enter `preprocess_order_inputs()`. Identifiers (`Row ID`, `Order ID`, `Customer ID`, `Product ID`), `Profit`, `Shipping Cost`, and `Ship Date` are excluded.
- **Unseen Categories (All 6 Historical Test-Only Countries):** Independently tested `"Bahrain"`, `"Chad"`, `"Equatorial Guinea"`, `"Eritrea"`, `"Montenegro"`, and `"Slovenia"` through `validate_order_inputs()` + `preprocess_order_inputs()`. All 6 returned shape `(1, 198)`, exact column-order match, and `sum(Country_*) == 0`, reproducing the Phase 5 all-zero unseen-category behavior.
- **Decision Rule & Score Notice:** Verified `loss_score = 1.0 - P(Profitable)` with `loss_score >= 0.80 -> 0 (LOSS-MAKING)` and `< 0.80 -> 1 (PROFITABLE)`. Retained the UI and documentation disclaimer that `loss_score` is a raw score, not a calibrated real-world probability.

---

## 4. Full 17,307-Record Prediction Parity Results

Every single saved 2014 test record in `reports/tables/phase5/test_predictions.csv` (`17,307` rows) was matched by `Row ID` to `data/processed/Global_Superstore_Cleaned.csv`, validated via `validate_order_inputs()`, one-hot encoded and aligned via `preprocess_order_inputs()`, scored using the frozen `models/xgboost_loss_prediction.json` model and `0.80` rule, and compared against saved Phase 5 outputs. In addition, the `50` test rows closest to the `0.80` boundary were directly passed through `predict_order_line()` one row at a time.

| Verification Metric | Observed Result |
|---|---|
| Total Saved 2014 Test Records | `17,307` |
| Unique `Row ID`s Matched in Cleaned Dataset | `17,307` |
| Missing Records | `0` |
| Duplicate Records | `0` |
| Column-Order / Shape Mismatches (`!= (1, 198)`) | `0` |
| Loss-Score Mismatches (`abs_diff > 1e-6`) | `0` |
| Selected-Threshold (`0.80`) Class Mismatches | `0` |
| Prediction Label Mismatches | `0` |
| Near-`0.80` Boundary (`50` rows via `predict_order_line`) Mismatches (`> 1e-6` or class diff) | `0` |
| Maximum Absolute Loss-Score Difference | `0.0000005312` (`5.312e-7`) |
| Final Parity Status | **PASS** |

*Note:* During an intermediate run, a tight `1e-12` check between single-row float32 `predict_proba` and 17,307-row batch `predict_proba` flagged differences around `1e-7` on boundary rows. Direct inspection confirmed `0` class flips and a maximum difference of `5.59e-7` against `test_predictions.csv`, well within the `1e-6` tolerance.

---

## 5. Order Year Training-Domain Review

- **Finding:** Form validation permits `Order Year` from `2011` to `2030`, while the historical Global Superstore data only covers `2011–2014` (`2011–2012` training, `2013` validation, `2014` test).
- **Resolution in `streamlit_app/app.py`:**
  - Kept the model and predictions completely unchanged (no silent clamping or altered outputs).
  - Added a dynamic Section A warning banner and Section B out-of-domain prediction notice whenever the entered or predicted `Order Year` falls outside `2011–2014`, informing the user that future/out-of-range years have not been independently validated.
  - Updated `streamlit_app/README.md` to document this historical-domain limitation clearly.

---

## 6. Input Validation, Code Style & UI Workflow Test Results

Executed `verify_phase4_app.py` (with bounded 30s `AppTest` timeout):

1. **Beginner-Friendly AST Check:** Verified `lambdas=0`, `comps=0`, and `decorators=0` across `config.py`, `styles.py`, `model_inference.py`, and `app.py`.
2. **Invalid Input Rejections:** Verified `ValueError` rejections for missing `Sales` (`None`), negative `Sales` (`-10.0`), `NaN` `Discount`, invalid `Quantity` (`0`), `Discount > 0.90` (`0.95`), and empty `Category` (`""`).
3. **Interactive UI Workflow (`streamlit.testing.v1.AppTest`, unsandboxed execution after Phase 3 sandbox timeout observation):**
   - Initial load: `4` number inputs + `10` selectboxes = `14` features rendered cleanly, `latest_prediction is None`, zero exceptions.
   - **Order 1 (Profitable):** Returned `class=1`, `PROFITABLE`, `loss_score=0.000117`.
   - **Stale Prediction Clearing:** Changing `Discount` to `0.70` cleared `latest_prediction` immediately before clicking Predict (`True`).
   - **Order 2 (Loss-making, Turkey / Furniture / Tables):** Returned `class=0`, `LOSS-MAKING`, `loss_score=0.999840`.
   - **Out-of-Domain Year Warning (`Order Year = 2025`):** Displayed Section A and Section B warnings (`>= 3` total warnings including calibration notice) while returning a genuine model prediction without exceptions.
   - **Reset Form & Order 3:** Clicking **Reset Form** cleared `latest_prediction` and restored defaults (`Order Year=2014`, `Discount=0.00`); submitting a third order (`Sales=500.00`) returned `class=1`, `PROFITABLE`, `loss_score=0.000119`.
4. **Live Server Launch Verification (`python -m streamlit run app.py`):**
   - Executed from `D:\RetailScope\streamlit_app` via `D:\RetailScope\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true --server.port 8503`.
   - Returned `HEALTH_OK=True` and `HTTP_STATUS=200`.

---

## 7. Protected Artifact Integrity Verification

All four SHA-256 checksums matched exactly:

| Protected File | Verified SHA-256 Hash |
|---|---|
| `models/xgboost_loss_prediction.json` | `1A74ADD032B7225DE5E58E4552E8058C1D424B025F3D29B52EB563E80419893E` |
| `models/xgboost_feature_columns.txt` | `62716740A413699A8C633936A21B2DAB7ABB1D7842B5370153B0250C5015BED5` |
| `data/processed/Global_Superstore_Cleaned.csv` | `1D6644FB8503BF81F95ACDB7E93812EAE5BA463792BAA6FE13F63E057A9138F9` |
| `data/raw/Global_Superstore2.csv` | `F4653031058BCE3C6C510E0D113144133B36F83FA9BF03C03D66CF6C0567B89C` |

Also verified untouched presence and timestamps (last modified `2026-12-17`) of:
- All 9 files in `data/exports/power_bi/` (`DIM_Customer.csv`, `DIM_Date.csv`, `DIM_Geography.csv`, `DIM_Product.csv`, `export_manifest.csv`, `Fact_ModelPerformance.csv`, `Fact_ModelPredictions_2014.csv`, `Fact_OrderLines.csv`, `Fact_Transactions.csv`).
- All 7 files in `reports/tables/phase5/` (`data_split_summary.csv`, `feature_importance.csv`, `feature_leakage_audit.csv`, `model_configuration.csv`, `test_metrics_comparison.csv`, `test_predictions.csv`, `validation_threshold_comparison.csv`).
- `RetailScope.pbix` (`7,159,276` bytes) and `reports/phase5_xgboost_model_report.md` (`11,118` bytes).

---

## 8. Known Limitations and Test Notes

- **Order-Line Scope & Uncalibrated Score:** Predicts individual order lines (`0`/`1`), not dollar profit or multi-line transactions; `loss_score` is uncalibrated.
- **Historical Data Range:** Validated only on `2011–2014`; years outside this range show a UI warning.
- **Sandbox Execution Note:** Automated `AppTest` and live server HTTP checks require unsandboxed execution on Windows due to Streamlit local port binding and user-directory restrictions inside the default sandbox. Inside `.venv`, using `python -m streamlit run app.py` runs reliably without `PATH` errors.
- **Failed / Skipped Tests:** None in the final verified state (`0` failed, `0` skipped).
