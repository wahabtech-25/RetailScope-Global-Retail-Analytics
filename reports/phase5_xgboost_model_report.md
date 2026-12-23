# RetailScope — Phase 5 XGBoost Classification Model Report (Q17)

**Project:** RetailScope — Global Retail Intelligence & Analytics  
**Tagline:** Turning Retail Data into Business Insights.  
**Notebook:** `notebooks/05_xgboost_classification.ipynb`  
**Saved Model:** `models/xgboost_loss_prediction.json` (`198` encoded features in `models/xgboost_feature_columns.txt`)  
**Cleaned Input (Unmodified):** `data/processed/Global_Superstore_Cleaned.csv`  
**Supporting Tables:** `reports/tables/phase5/*.csv`  
**Visualizations:** `reports/figures/phase5/*.png` (`10` charts)  

---

## 1. Business Objective

Global Superstore aims to answer **Business Question Q17**:
> *"Can available order characteristics predict whether an individual order line will be profitable or loss-making?"*

Because `24.46%` of historical order lines (`12,544` of `51,290` rows) generated negative profit (`-$920,646.16` total order-line loss), an early-warning classifier helps flag high-risk order lines before fulfillment.

---

## 2. Classification Problem Definition

- **Algorithm:** `XGBClassifier` (`XGBoost`, `objective="binary:logistic"`) — the sole classification algorithm used in Phase 5.
- **Prediction Unit:** Individual transaction **order line** (not aggregated multi-line transactions).
- **Outputs:** Predicted probability of Profitable (`Class 1`) and derived probability of Loss-making (`1 - P(Profitable)`).

---

## 3. Target Creation

Using `Profit` solely to derive the target:
- **Profitable (`Profit > 0`):** `Target = 1` (`38,078` order lines, `74.24%` of all `51,290` rows)
- **Loss-making (`Profit < 0`):** `Target = 0` (`12,544` order lines, `24.46%` of all `51,290` rows)
- **Break-even (`Profit == 0`):** `668` order lines (`1.30%` of all `51,290` rows)

---

## 4. Break-even Treatment

- All `668` break-even (`Profit == 0`) records are **preserved intact** in `data/processed/Global_Superstore_Cleaned.csv` and never labeled as losses.
- Break-even records are excluded **only** from the binary classification modeling population (`50,622` total binary rows = `38,078` Profitable + `12,544` Loss-making).

---

## 5. Feature Selection

Using `pandas.get_dummies()` aligned strictly to training columns (`198` encoded features):
- **Numerical Features (6):** `Sales`, `Quantity`, `Discount`, `Order Year`, `Order Month`, `Order Quarter`.
- **Categorical Features (8):** `Category`, `Sub-Category`, `Segment`, `Country`, `Market`, `Region`, `Ship Mode`, `Order Priority`.

---

## 6. Prediction Timing Assumption

The model is designed to run **after order entry is finalized and before dispatch or profit realization**. `Ship Mode` and `Order Priority` are treated as selected by the customer/order-entry system at placement time; if either is assigned only after order placement in a specific operational workflow, it should be excluded in future deployment.

---

## 7. Data Leakage Prevention

Audited and documented in `reports/tables/phase5/feature_leakage_audit.csv`:
- **Strictly Excluded Target & Post-Event Fields:** `Profit`, `Profit Margin`, `Shipping Cost`, `Ship Date`, `Order-to-Ship Days`.
- **Strictly Excluded Identifiers & High-Cardinality/Missing Fields:** `Row ID`, `Order ID`, `Transaction Key`, `Customer ID`, `Customer Name`, `Product ID`, `Product Name`, `City`, `State`, `Postal Code` (`80.51%` missing outside US).
- **Preprocessing Isolation:** One-hot encoding columns and class weights are derived strictly from the `2011–2012` training set; `2013` validation and `2014` test sets are aligned to training columns (`fill_value=0`).

---

## 8. Chronological Split

Split strictly by `Order Date` year (`reports/tables/phase5/data_split_summary.csv`), with **zero `Transaction Key` overlap** across any pair of partitions (`0` Train–Val, `0` Train–Test, `0` Val–Test):

| Split | Order Years | Rows | Distinct `Transaction Key`s | Profitable (`1`) | Loss-making (`0`) | Loss Rate (%) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **Train** | `2011–2012` | `19,709` | `9,934` | `14,798` (`75.08%`) | `4,911` (`24.92%`) | `24.92%` |
| **Validation** | `2013` | `13,606` | `6,839` | `10,284` (`75.58%`) | `3,322` (`24.42%`) | `24.42%` |
| **Test** | `2014` | `17,307` | `8,818` | `12,996` (`75.09%`) | `4,311` (`24.91%`) | `24.91%` |
| **Total Binary** | `2011–2014` | `50,622` | `25,591` | `38,078` (`75.22%`) | `12,544` (`24.78%`) | `24.78%` |

---

## 9. Class Imbalance Handling

In the `2011–2012` training set (`19,709` rows), Profitable outnumbers Loss-making by `3.01 : 1`. Balanced sample weights were computed from training labels only:
- `weight_class_0` (Loss-making): `19709 / (2 * 4911) = 2.0066`
- `weight_class_1` (Profitable): `19709 / (2 * 14798) = 0.6659`

These sample weights were passed to `XGBClassifier.fit(..., sample_weight=sample_weights_train)`.

---

## 10. XGBoost Configuration

```python
XGBClassifier(
    objective="binary:logistic",
    eval_metric="logloss",
    n_estimators=300,
    learning_rate=0.05,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    tree_method="hist",
    random_state=42,
    n_jobs=-1,
    importance_type="gain",
)
```

---

## 11. Training Procedure

The model was fit exclusively on `X_train` (`19,709 × 198`), `y_train`, and `sample_weights_train`. Neither `2013` validation nor `2014` test rows were used during training.

---

## 12. Validation Threshold Selection

Across 17 candidate loss probability thresholds (`0.10` to `0.90`) evaluated on the **2013 validation set** (`reports/tables/phase5/validation_threshold_comparison.csv`), **`0.80`** achieved the highest Loss-making F1-score:
- At `0.50` (default): Precision `0.7596`, Recall `0.9199`, F1-score `0.8321`
- At `0.65`: Precision `0.8451`, Recall `0.8576`, F1-score `0.8513`
- At `0.75`: Precision `0.8938`, Recall `0.8134`, F1-score `0.8517`
- **At `0.80` (Selected):** Precision **`0.9138`**, Recall **`0.7977`**, F1-score **`0.8518`**

The threshold `0.80` was locked from validation data before touching the 2014 test set.

---

## 13. Default Threshold (`0.50`) Results on 2014 Test Set

From `reports/tables/phase5/test_metrics_comparison.csv`:
- **Accuracy:** `0.9076` (`90.76%`)
- **Balanced Accuracy:** `0.9131` (`91.31%`)
- **Loss-making Precision:** `0.7578` (`75.78%`)
- **Loss-making Recall:** `0.9241` (`92.41%`)
- **Loss-making F1-score:** `0.8328` (`83.28%`)
- **Profitable Precision:** `0.9729` (`97.29%`)
- **Profitable Recall:** `0.9020` (`90.20%`)

---

## 14. Selected Threshold (`0.80`) Results on 2014 Test Set

From `reports/tables/phase5/test_metrics_comparison.csv`:
- **Accuracy:** `0.9298` (`92.98%`)
- **Balanced Accuracy:** `0.8858` (`88.58%`)
- **Loss-making Precision:** `0.9089` (`90.89%`)
- **Loss-making Recall:** `0.7982` (`79.82%`)
- **Loss-making F1-score:** `0.8499` (`84.99%`)
- **Profitable Precision:** `0.9357` (`93.57%`)
- **Profitable Recall:** `0.9735` (`97.35%`)

---

## 15. Final 2014 Test Performance (Threshold-Independent Ranking Metrics)

With Loss-making explicitly defined as the positive evaluation class (`Actual Loss = 1` when `Target == 0`, scored with `Predicted Loss Probability`):
- **ROC-AUC:** **`0.9792`**
- **PR-AUC (Average Precision):** **`0.9438`** (compared with `0.2491` random baseline loss rate in 2014)

---

## 16. Confusion Matrix Interpretation

On the `17,307` 2014 test order lines (`4,311` actual loss-making, `12,996` actual profitable):

| Outcome Cell | Default Threshold (`0.50`) | Selected Threshold (`0.80`) | Interpretation |
| :--- | ---: | ---: | :--- |
| **Actual Loss → Predicted Loss (`TP_loss`)** | `3,984` | `3,441` | Loss-making lines successfully flagged |
| **Actual Loss → Predicted Profitable (`FN_loss`)** | `327` | `870` | Missed loss-making lines (**False Negatives**) |
| **Actual Profitable → Predicted Loss (`FP_loss`)** | `1,273` | `345` | Profitable lines falsely flagged as risky (**False Positives**) |
| **Actual Profitable → Predicted Profitable (`TN_loss`)** | `11,723` | `12,651` | Profitable lines correctly cleared |

---

## 17. Precision and Recall Discussion

Because balanced training sample weights (`w0 = 2.0066` vs. `w1 = 0.6659`) boost predicted loss probabilities, the default `0.50` cutoff acts aggressively: it captures **`92.41%`** of losses (`3,984` of `4,311`) but triggers **`1,273` false alarms** (`75.78%` precision). Raising the threshold to the validation-selected **`0.80`** eliminates **`72.9%` of false alarms** (`1,273` → `345` False Positives, raising precision to **`90.89%`**) while still catching **`79.82%`** of all loss-making lines (`3,441` of `4,311`) and lifting Loss F1-score from `0.8328` to `0.8499`. Operations teams can choose `0.50` when catching nearly every loss is the priority, or `0.80` when minimizing unnecessary order review friction is preferred.

---

## 18. Feature Importance Findings

Top 10 gain-based features (`reports/tables/phase5/feature_importance.csv`):
1. `Discount` (`0.2088`)
2. `Country_Turkey` (`0.0749`)
3. `Country_Nigeria` (`0.0681`)
4. `Region_Africa` (`0.0623`)
5. `Country_Honduras` (`0.0443`)
6. `Country_Netherlands` (`0.0430`)
7. `Country_India` (`0.0341`)
8. `Country_Singapore` (`0.0294`)
9. `Market_Africa` (`0.0259`)
10. `Market_EMEA` (`0.0237`)

These features align closely with Phase 4 findings: `Discount` and specific international markets/countries provide the strongest predictive splits in the model. Note that feature importance reflects predictive splits, **not** causal proof.

---

## 19. Business Interpretation

Using only order-entry information known before fulfillment (`Sales`, `Quantity`, `Discount`, `Order Date` features, product hierarchy, customer segment, geography, `Ship Mode`, and `Order Priority`), the XGBoost model reliably separates risky order lines from profitable ones (`ROC-AUC = 0.9792`, `PR-AUC = 0.9438`). Integrating this risk score into order entry would allow Global Superstore to trigger targeted discount or margin checks on high-risk order lines (especially heavily discounted international orders) before dispatch.

---

## 20. Model Limitations

1. **Break-even Exclusion:** `668` zero-profit rows (`1.30%`) are excluded from binary training and evaluation.
2. **Order-Entry Assumption:** Assumes `Ship Mode` and `Order Priority` are known at prediction time.
3. **Excluded `Shipping Cost`:** Omitted to prevent post-processing leakage; therefore, unexpected freight cost spikes cannot be directly observed by the model at order entry.
4. **Temporal Drift:** Trained on `2011–2012` and evaluated on `2014`; changes in future regional pricing or discount rules require periodic recalibration.
5. **Order-Line Granularity:** Predicts individual order lines rather than whole multi-line `Transaction Key` totals.

---

## 21. Final Conclusion

The Phase 5 XGBoost classifier provides strong, leakage-free out-of-time predictive performance on unseen 2014 order lines (`ROC-AUC = 0.9792`, `PR-AUC = 0.9438`, Loss F1-score `0.8499` at threshold `0.80`), directly answering Business Question Q17 while preserving both the raw and cleaned datasets untouched.
