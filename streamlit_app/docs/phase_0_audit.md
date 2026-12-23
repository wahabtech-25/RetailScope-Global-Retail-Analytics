# RetailScope Streamlit Application — Phase 0: Existing Project Audit

**Project Name:** RetailScope — Global Retail Intelligence & Analytics  
**Audit Date:** 2026-12-20  
**Scope:** Strictly read-only audit of existing RetailScope artifacts, trained XGBoost model, preprocessing pipeline, inference logic, and environment readiness prior to building the Streamlit application.

---

## 1. Verified Project & Model Artifacts

All Phase 5 model artifacts exist and load cleanly in `D:\RetailScope\.venv`:

| Artifact | Path | Size (Bytes) | SHA-256 Checksum |
| :--- | :--- | ---: | :--- |
| **Trained XGBoost Model (Native JSON)** | `models/xgboost_loss_prediction.json` | `711,059` | `1A74ADD032B7225DE5E58E4552E8058C1D424B025F3D29B52EB563E80419893E` |
| **Encoded Feature Column List (198 columns)** | `models/xgboost_feature_columns.txt` | `3,662` | `62716740A413699A8C633936A21B2DAB7ABB1D7842B5370153B0250C5015BED5` |
| **Phase 5 Notebook** | `notebooks/05_xgboost_classification.ipynb` | `549,306` | — |
| **Phase 5 Model Report** | `reports/phase5_xgboost_model_report.md` | `11,118` | — |
| **Model Configuration** | `reports/tables/phase5/model_configuration.csv` | `1,348` | — |
| **Saved 2014 Test Predictions** | `reports/tables/phase5/test_predictions.csv` | `1,702,927` | — |
| **Saved 2014 Test Metrics** | `reports/tables/phase5/test_metrics_comparison.csv` | `370` | — |
| **Power BI Dashboard File** | `RetailScope.pbix` | Present | — |

Protected datasets verified untouched:
- `data/raw/Global_Superstore2.csv`: SHA-256 `F4653031058BCE3C6C510E0D113144133B36F83FA9BF03C03D66CF6C0567B89C`
- `data/processed/Global_Superstore_Cleaned.csv`: SHA-256 `1D6644FB8503BF81F95ACDB7E93812EAE5BA463792BAA6FE13F63E057A9138F9`

---

## 2. How the Existing Model Was Trained & Loaded

- **Algorithm:** `XGBClassifier` (`xgboost==3.4.1`) with `objective="binary:logistic"`, `eval_metric="logloss"`, `n_estimators=300`, `learning_rate=0.05`, `max_depth=5`, `subsample=0.8`, `colsample_bytree=0.8`, `tree_method="hist"`, `random_state=42`, `importance_type="gain"`.
- **Chronological Training / Validation / Test Split (`50,622` binary rows; `668` break-even `Profit == 0` rows excluded):**
  - Training (`2011–2012`): `19,709` rows (`14,798` Profitable, `4,911` Loss-making; balanced sample weights `w0 = 2.0066`, `w1 = 0.6659`).
  - Validation (`2013`): `13,606` rows (used exclusively to select threshold `0.80` by highest Loss-making F1-score).
  - Test (`2014`): `17,307` rows.
- **Loading in Inference Code:**
  ```python
  from xgboost import XGBClassifier
  model = XGBClassifier()
  model.load_model("models/xgboost_loss_prediction.json")
  ```
  Verified `model.n_features_in_ == 198` and `model.classes_ == [0, 1]`.

---

## 3. Approved 14 Input Features & Excluded Leakage Columns

### Approved Raw Input Features (14)
- **Numerical Features (6):**
  1. `Sales`
  2. `Quantity`
  3. `Discount`
  4. `Order Year` (extracted from `Order Date`, or entered directly as integer year)
  5. `Order Month` (extracted from `Order Date`, integer `1`–`12`)
  6. `Order Quarter` (extracted from `Order Date`, integer `1`–`4`)
- **Categorical Features (8):**
  7. `Category` (`3` values)
  8. `Sub-Category` (`17` values)
  9. `Segment` (`3` values)
  10. `Country` (`141` trained dummy columns; `6` additional 2013–2014 countries map to all-zero country dummies via `reindex(..., fill_value=0)`)
  11. `Market` (`7` values)
  12. `Region` (`13` values)
  13. `Ship Mode` (`4` values)
  14. `Order Priority` (`4` values)

### Strictly Excluded Columns (Never Used as Inputs)
- **Target & Leakage Fields:** `Profit`, `Profit Margin`, `Shipping Cost`, `Ship Date`, `Order-to-Ship Days`.
- **Identifiers & High-Cardinality/Missing Fields:** `Row ID`, `Order ID`, `Transaction Key`, `Customer ID`, `Customer Name`, `Product ID`, `Product Name`, `City`, `State`, `Postal Code`.

---

## 4. Exact Preprocessing & 198-Column One-Hot Encoding Process

In `notebooks/05_xgboost_classification.ipynb` (Cell 27):
1. Build a single-row (or batch) DataFrame containing the 14 raw features in `selected_features`.
2. Apply Pandas one-hot encoding with `dtype=int`:
   ```python
   encoded_df = pd.get_dummies(input_df[selected_features], columns=categorical_features, dtype=int)
   ```
   *(Because `pd.get_dummies` uses `prefix=col` and `prefix_sep="_"` by default, each categorical column becomes `<ColumnName>_<CategoryValue>`.)*
3. Align columns strictly to the exact 198-feature order loaded from `models/xgboost_feature_columns.txt`, filling missing dummy columns with `0`:
   ```python
   aligned_df = encoded_df.reindex(columns=training_feature_columns, fill_value=0)
   ```
4. **Encoded Column Breakdown (Total = `198`):**
   - `6` numerical features (`Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`)
   - `3` `Category_*`
   - `17` `Sub-Category_*`
   - `3` `Segment_*`
   - `141` `Country_*`
   - `7` `Market_*`
   - `13` `Region_*`
   - `4` `Ship Mode_*`
   - `4` `Order Priority_*`
   - Sum: `6 + 3 + 17 + 3 + 141 + 7 + 13 + 4 + 4 = 198`.
5. **Unknown / Unseen Category Handling:** Any unseen category value (for example, `Bahrain`, `Chad`, `Equatorial Guinea`, `Eritrea`, `Montenegro`, or `Slovenia` in `Country`) produces a dummy column dropped by `.reindex(columns=training_feature_columns, fill_value=0)`, leaving all trained dummy columns for that feature as `0`.

---

## 5. Exact Score Definition, Class Mapping & Frozen `0.80` Threshold

Verified directly from `notebooks/05_xgboost_classification.ipynb` (Cells 35, 37, and 40):
- **Model `classes_`:** `[0, 1]` where `0 = Loss-making` and `1 = Profitable`.
- **Profitable Score (`predict_proba(aligned_df)[:, 1]`):** Model-estimated score for Class `1` (`Profitable`).
- **Loss-Making Score (`1.0 - prob_profitable`):** Model-estimated score for Class `0` (`Loss-making`). It is **not** `predict_proba[:, 1]`.
- **Frozen Decision Rule (Threshold = `0.80`):**
  - If `loss_score >= 0.80`: Predict **`0`** (`Loss-making`)
  - Else (`loss_score < 0.80`): Predict **`1`** (`Profitable`)
- **Live Inference Parity Check (5 sample rows from `reports/tables/phase5/test_predictions.csv`):**
  - `Row ID 40155`: saved `0.018753` vs. live `0.018753` (Exact match)
  - `Row ID 13779`: saved `0.456425` vs. live `0.456425` (Exact match)
  - `Row ID 36178`: saved `0.000331` vs. live `0.000331` (Exact match)
  - `Row ID 12069`: saved `0.000470` vs. live `0.000470` (Exact match)
  - `Row ID 22096`: saved `0.395670` vs. live `0.395670` (Exact match)

---

## 6. Missing Requirement / Blocker Identified Before Phase 1

- **`streamlit` is NOT currently installed in `D:\RetailScope\.venv`:**
  - Verified via `.\.venv\Scripts\python.exe -m pip show streamlit` → `WARNING: Package(s) not found: streamlit`.
  - All other required libraries (`pandas==3.1.2`, `numpy==2.5.5`, `xgboost==3.4.1`, `scikit-learn==1.10.0`) are already installed in `.venv`.
  - **Action Needed:** Approval to install `streamlit` into `D:\RetailScope\.venv` when starting Phase 1 so `streamlit run app.py` can execute.

---

## 7. Acceptance Criteria Status

- Model artifacts (`models/xgboost_loss_prediction.json`, `models/xgboost_feature_columns.txt`), preprocessing steps, 198 feature order, and `0.80` loss-score threshold logic are 100% verified.
- Ready to await user approval to install `streamlit` in `.venv` and proceed to **Phase 1 — Application Structure and Interface**.
