# Phase 2: XGBoost Model Integration Documentation

## 1. Overview

Phase 2 connects the existing Phase 5 trained XGBoost classification model to the RetailScope Streamlit web application. When a user fills in the 14 approved order-line features and clicks **PREDICT PROFITABILITY**, the application validates the inputs, reproduces the exact Phase 5 preprocessing pipeline, runs live XGBoost inference, applies the frozen `0.80` loss-score threshold, and displays the predicted profitability class in Section B.

No model retraining, hyperparameter changes, or threshold modifications were performed.

---

## 2. Verified Model Artifacts

The inference module (`streamlit_app/model_inference.py`) loads the frozen Phase 5 artifacts defined in `streamlit_app/config.py`:

| Artifact | Path | Verified Requirement |
|---|---|---|
| Trained XGBoost Classifier | `models/xgboost_loss_prediction.json` | Loads into `XGBClassifier`, `n_features_in_ == 198`, `classes_ == [0, 1]` |
| Encoded Feature Column List | `models/xgboost_feature_columns.txt` | Contains exactly `198` column names in exact training order |

Both files are loaded once per browser session and stored in `st.session_state` (`xgb_model` and `feature_columns`) inside `streamlit_app/app.py`. If either file is missing or fails validation, the application displays a clear Streamlit error message without fabricating outputs.

---

## 3. Approved Input Features (14 Raw Columns)

The application accepts only the 14 approved Phase 5 features:

### Numerical Features (6)
1. `Sales` (must be greater than `0`)
2. `Quantity` (integer, at least `1`)
3. `Discount` (decimal between `0.00` and `0.90`)
4. `Order Year` (integer, `2011` to `2030`)
5. `Order Month` (integer, `1` to `12`)
6. `Order Quarter` (integer, `1` to `4`)

### Categorical Features (8)
7. `Category`
8. `Sub-Category`
9. `Segment`
10. `Country`
11. `Market`
12. `Region`
13. `Ship Mode`
14. `Order Priority`

---

## 4. Preprocessing and 198-Column Alignment

`validate_order_inputs()` in `streamlit_app/model_inference.py` checks that all 14 keys exist, rejects `None`, booleans, `NaN`, or infinite numeric values, validates numeric bounds, and verifies non-empty categorical strings.

`preprocess_order_inputs()` then reproduces the exact Phase 5 preprocessing steps:

1. Build a single-row DataFrame using the 14 selected columns in their approved order (`NUMERICAL_FEATURES + CATEGORICAL_FEATURES`).
2. Apply one-hot encoding with Pandas:
   ```python
   encoded_df = pd.get_dummies(
       input_df[selected_features],
       columns=CATEGORICAL_FEATURES,
       dtype=int,
   )
   ```
3. Align the encoded row to the exact 198 training columns:
   ```python
   aligned_df = encoded_df.reindex(columns=training_feature_columns, fill_value=0)
   ```
4. Verify that `aligned_df.shape == (1, 198)` and `list(aligned_df.columns) == training_feature_columns`.

### Unseen Category Behavior
If a categorical value was not present during 2011–2012 training (such as the six countries absent from training: `Bahrain`, `Chad`, `Equatorial Guinea`, `Eritrea`, `Montenegro`, and `Slovenia`), `pd.get_dummies` produces an unseen dummy column that is dropped during `reindex(..., fill_value=0)`, leaving all training dummy columns for that field as `0`. This reproduces the verified Phase 5 inference behavior.

---

## 5. Score Definitions and Frozen Decision Threshold

The Phase 5 `XGBClassifier` maps classes as:
- `1 = Profitable` (`Profit > 0`)
- `0 = Loss-making` (`Profit < 0`)

In `predict_order_line()`, `model.predict_proba(aligned_df)` returns probabilities in class order `[0, 1]`:

```python
probabilities = model.predict_proba(aligned_df)
prob_profitable = float(probabilities[0][1])
loss_score = 1.0 - prob_profitable
```

The frozen Phase 5 decision rule (`FROZEN_LOSS_THRESHOLD = 0.80`) is then applied:

- If `loss_score >= 0.80`, predict `0` (`LOSS-MAKING`).
- Otherwise (`loss_score < 0.80`), predict `1` (`PROFITABLE`).

**Important Calibration Notice:** The reported `loss_score` is a raw model-estimated score from `1.0 - P(Profitable)` and is **not** a calibrated real-world probability, because probability calibration has not been independently verified.

---

## 6. Application Prediction Workflow

1. On initial page load, `streamlit_app/app.py` initializes `st.session_state` and renders Section A (the 14-input form) and Section B (neutral waiting state). No prediction is shown before clicking **PREDICT PROFITABILITY**.
2. Clicking **PREDICT PROFITABILITY** validates inputs, runs `predict_order_line()`, and stores the result in `st.session_state["latest_prediction"]`.
3. `render_prediction_result()` displays:
   - **Predicted Class:** `PROFITABLE` (Green `#16866A`) or `LOSS-MAKING` (Red `#D95757`)
   - **Class Value:** `1` or `0`
   - **Model-Estimated Loss Score:** formatted to 4 decimal places (`loss_score`), along with the calibration disclaimer
   - **Applied Decision Threshold:** `0.80`
   - A short business interpretation explaining how `loss_score` compares with the `0.80` threshold
4. Clicking **RESET** restores the default form inputs and clears `latest_prediction` and `prediction_error`.

---

## 7. Validation and Testing Results

All checks were executed using `D:\RetailScope\.venv\Scripts\python.exe` after completing Phase 2 edits:

1. **Beginner-Friendly Code Style (AST Check):** Verified `0` lambda functions, `0` comprehensions, and `0` decorators across `streamlit_app/config.py`, `streamlit_app/styles.py`, `streamlit_app/model_inference.py`, and `streamlit_app/app.py`.
2. **Artifact Loading:** Loaded `198` columns from `models/xgboost_feature_columns.txt` and `XGBClassifier` (`n_features_in_ == 198`, `classes_ == [0, 1]`) from `models/xgboost_loss_prediction.json`.
3. **Sample Profitable Prediction:** Input (`Sales=500.0`, `Quantity=2`, `Discount=0.0`, `Technology / Accessories`, `United States / US / West`, `Standard Class`, `Medium`, `2014-10`, `Q4`) returned `predicted_class=1` (`PROFITABLE`), `loss_score=0.000258`, `threshold=0.8`, `encoded_feature_count=198`, `aligned_columns_match=True`.
4. **Sample Loss-Making Prediction:** Input (`Sales=100.0`, `Quantity=3`, `Discount=0.70`, `Furniture / Tables`, `Turkey / EMEA / EMEA`, `Standard Class`, `High`, `2014-11`, `Q4`) returned `predicted_class=0` (`LOSS-MAKING`), `loss_score=0.999843`, `threshold=0.8`, `encoded_feature_count=198`, `aligned_columns_match=True`.
5. **Unseen Country Encoding (`Bahrain`):** Produced aligned shape `(1, 198)` with exact training column order (`True`) and `sum(Country_*) == 0`.
6. **Invalid Input Validation:** Rejected `Sales <= 0`, `Discount > 0.90`, missing required key (`Market`), and whitespace-only `Category` with clear `ValueError` messages.
7. **Saved Prediction Parity Spot-Checks (2014 Test Rows):**
   - `Row ID 40155`: live `loss_score=0.01875323`, `predicted_class=1` (`PROFITABLE`), matching `test_predictions.csv` (`0.018753`, `1`).
   - `Row ID 31980`: live `loss_score=0.99907416`, `predicted_class=0` (`LOSS-MAKING`), matching `test_predictions.csv` (`0.999074`, `0`).
   - `Row ID 13879` (`0.50 <= loss_score < 0.80` boundary check): live `loss_score=0.56734303`, `predicted_class=1` (`PROFITABLE`), matching `test_predictions.csv` (`0.567343`, default `0`, selected `0.80` class `1`).
8. **Live Streamlit Server Check:** Running `streamlit run D:\RetailScope\streamlit_app\app.py --server.headless true --server.port 8502` returned `HEALTH_OK=True` and `HTTP_STATUS=200`.
9. **Protected File SHA-256 Verification:** Confirmed unchanged SHA-256 hashes for `models/xgboost_loss_prediction.json`, `models/xgboost_feature_columns.txt`, `data/processed/Global_Superstore_Cleaned.csv`, and `data/raw/Global_Superstore2.csv`.

---

## 8. Limitations

- **Unverified Probability Calibration:** `loss_score` should be interpreted as a ranking/decision score relative to the `0.80` threshold rather than a calibrated real-world probability.
- **Order-Line Scope:** Predictions apply to individual order lines, not entire multi-line transactions, and break-even lines (`Profit == 0`) were excluded from the binary model training population.
- **Feature Timing Assumption:** `Ship Mode` and `Order Priority` are assumed to be finalized at the moment of prediction.
- **Unseen Training Countries:** Six countries absent from 2011–2012 training receive all-zero `Country_*` dummy encoding (`Market` and `Region` signals still apply).
- **Full Test-Set Parity Deferred:** Full parity testing across all `17,307` rows of the 2014 test set belongs to Phase 4 verification rather than Phase 2.
