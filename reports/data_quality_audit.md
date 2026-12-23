# RetailScope — Phase 1 Raw Data Quality Audit Report

**Dataset Audited:** `data/raw/Global_Superstore2.csv`  
**Audit Notebook:** `notebooks/01_data_audit.ipynb`  
**Supporting Tables:** `reports/tables/*.csv`  
**Audit Scope:** Strictly read-only inspection of the raw CSV. No records were modified, imputed, deduplicated, or exported as cleaned data.

---

## Executive Summary

The raw dataset `Global_Superstore2.csv` loaded successfully with **51,290 rows** and **24 columns**, matching the exact column names and order expected in `AGENT_RULES.md`.

Key takeaways for Phase 2 preparation:
1. **Encoding:** The file is encoded in **Windows-1252 (`cp1252`)**, not UTF-8 (standard UTF-8 decoding fails at byte position 6,145).
2. **Missing Values:** Only **1 column** (`Postal Code`) has missing values (`41,296` rows, `80.5147%`), and it is missing exclusively for **non-United States** transactions (`0` missing in US rows; `0` populated in non-US rows). All other 23 columns have `0` missing values.
3. **Dates:** `Order Date` spans `2011-01-01` to `2014-12-31`, and `Ship Date` spans `2011-01-03` to `2015-01-07` (`286` rows ordered in late 2014 dispatched in early 2015). All dates parse cleanly under `DD-MM-YYYY`, with `0` missing dates and `0` cases where `Ship Date` precedes `Order Date`.
4. **Zero-Profit Records:** There are **`668` break-even rows (`Profit == 0`, `1.3024%`)**, alongside `38,078` profitable rows (`74.2406%`) and `12,544` loss-making rows (`24.4570%`). Zero-profit records must be carefully handled (not misclassified as loss-making) before Phase 2/ML target design.
5. **Identifier Consistency Check:** While `Row ID` is 100% unique (`51,290` distinct values) and `exact_duplicate_rows` is `0`, `659` `Order ID` values appear across multiple `Order Date`s and multiple `Customer ID`s (`419` across multiple `Segment`s, `37` across multiple `Market`s). In addition, `457` `Product ID`s map to multiple `Product Name`s and `1,944` `Product Name`s map to multiple `Product ID`s. These identifier behaviors should be examined before order-level (Q8) and product-level (Q4) aggregations in Phase 2.

---

## 1. Dataset Structure & File Integrity (Section A)

| Property | Observed Value |
| :--- | :--- |
| **File Path** | `data/raw/Global_Superstore2.csv` |
| **File Size** | `12,089,916` bytes (`11.5298` MB) |
| **SHA-256 Checksum** | `f4653031058bce3c6c510e0d113144133b36f83fa9bf03c03d66cf6c0567b89c` |
| **Encoding** | `cp1252` (`utf-8` and `utf-8-sig` fail at byte 6,145) |
| **Row Count** | `51,290` |
| **Column Count** | `24` |
| **In-Memory Usage (deep)** | `55,190,521` bytes (`52.6338` MB) |
| **Schema Match (`AGENT_RULES.md`)** | `True` (exact column names and order match) |

All 24 columns:
`Row ID`, `Order ID`, `Order Date`, `Ship Date`, `Ship Mode`, `Customer ID`, `Customer Name`, `Segment`, `City`, `State`, `Country`, `Postal Code`, `Market`, `Region`, `Product ID`, `Category`, `Sub-Category`, `Product Name`, `Sales`, `Quantity`, `Discount`, `Profit`, `Shipping Cost`, `Order Priority`.

*Source table:* `reports/tables/dataset_overview.csv`

---

## 2. Missing Values (Section B)

- **Columns with no missing values (23 of 24):** All columns except `Postal Code` have `51,290` non-null entries (`0` missing).
- **Columns with missing values (1 of 24):**
  - `Postal Code` (`float64`): **`41,296` missing (`80.5147%`)**, `9,994` non-null (`19.4853%`).
  - Every `United States` row (`9,994` rows) has a `Postal Code`, and every non-US row (`41,296` rows) has `NaN` for `Postal Code`. Because `Postal Code` is stored as `float64` due to `NaN` values, formatting should be handled carefully if used in Phase 2 (without fabricating missing postal codes for non-US rows).

*Source table:* `reports/tables/missing_values_report.csv`

---

## 3. Duplicate & Identifier Cardinality Findings (Section C)

| Metric | Count | Interpretation |
| :--- | ---: | :--- |
| **Total rows (order lines)** | `51,290` | Transaction / order-line level records |
| **Exact duplicate rows (all 24 columns)** | `0` | No identical full-row duplicates |
| **Duplicate rows excluding `Row ID`** | `0` | No duplicate line items hidden behind distinct `Row ID`s |
| **Distinct `Row ID`** | `51,290` | `0` duplicate `Row ID`s |
| **Distinct `Order ID`** | `25,035` | `12,257` single-line orders + `12,778` multi-line orders |
| **Repeated `Order ID` rows** | `26,255` | Additional line items sharing an `Order ID` (expected in order-line data, **not** duplicate errors) |
| **Distinct `Customer ID`** | `1,590` | Unique customer IDs |
| **Distinct `Product ID`** | `10,292` | Unique product IDs |

*Source table:* `reports/tables/duplicate_report.csv`

---

## 4. Date Audit Findings (Section D)

Both `Order Date` and `Ship Date` are currently stored as strings (`str`) in `DD-MM-YYYY` (`%d-%m-%Y`) format. Parsing them temporarily into datetime Series for audit checks revealed:

- **`Order Date`:** `2011-01-01` to `2014-12-31` (`0` missing, `0` unparseable under `%d-%m-%Y`).
- **`Ship Date`:** `2011-01-03` to `2015-01-07` (`0` missing, `0` unparseable under `%d-%m-%Y`).
- **Logical Ordering:** **`0` records** have `Ship Date < Order Date`. Dispatch interval (`Ship Date - Order Date`) ranges from **`0` to `7` days**, with a median of **`4.0` days**.
- **Year-Wise Order-Line Distribution (`Order Date`):**
  - `2011`: `8,998` rows
  - `2012`: `10,962` rows
  - `2013`: `13,799` rows
  - `2014`: `17,531` rows
- **Year-Wise Dispatch Distribution (`Ship Date`):**
  - `2011`: `8,829` rows | `2012`: `10,974` rows | `2013`: `13,772` rows | `2014`: `17,429` rows | `2015`: `286` rows (late-2014 orders dispatched in January 2015).

*Source table:* `reports/tables/date_audit_report.csv`

---

## 5. Numeric Audit Findings (Section E)

All five core numeric columns (`Sales`, `Quantity`, `Discount`, `Profit`, `Shipping Cost`) contain **0 missing values** and **0 invalid/non-numeric entries**:

| Column | Dtype | Min | Max | Mean | Median | Std Dev | Zero Count | Negative Count |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Sales` | `float64` | `0.444` | `22,638.48` | `246.4906` | `85.053` | `487.5654` | `0` | `0` |
| `Quantity` | `int64` | `1` | `14` | `3.4765` | `3.0` | `2.2788` | `0` | `0` |
| `Discount` | `float64` | `0.0` | `0.85` | `0.1429` | `0.0` | `0.2123` | `29,009` | `0` |
| `Profit` | `float64` | `-6,599.978` | `8,399.976` | `28.6110` | `9.24` | `174.3410` | `668` | `12,544` |
| `Shipping Cost` | `float64` | `0.0` | `933.57` | `26.3759` | `7.79` | `57.2968` | `2` | `0` |

Observations:
- `Sales`, `Quantity`, `Discount`, and `Shipping Cost` contain no negative values.
- `Shipping Cost` has `2` records equal to `0.0` (worth verifying during anomaly checks in Phase 3 / Q15).
- `Discount` ranges from `0.0` (`29,009` rows with no discount) up to `0.85` (`85%`).
- `Profit` shows strong dispersion (`-6,599.978` to `8,399.976`), with `12,544` negative rows.

*Source table:* `reports/tables/numeric_audit_report.csv`

---

## 6. Zero-Profit Records (Section F)

| Category | Record Count | Share of Rows | Rule Note |
| :--- | ---: | ---: | :--- |
| **Positive Profit (`Profit > 0`)** | `38,078` | `74.2406%` | Profitable order line |
| **Negative Profit (`Profit < 0`)** | `12,544` | `24.4570%` | Loss-making order line |
| **Zero Profit (`Profit == 0`)** | `668` | `1.3024%` | Break-even (**not** classified as loss-making) |
| **Missing Profit** | `0` | `0.0000%` | None |

In Phase 2 / Phase 4 (Q17), the project must explicitly decide how `668` break-even (`Profit == 0`) rows are treated (e.g., whether binary target is `is_loss_making = (Profit < 0)` vs. excluding/separating `Profit == 0`), without lumping zero-profit rows into loss-making counts.

*Source table:* `reports/tables/zero_profit_report.csv`

---

## 7. Categorical Audit Findings (Section G)

All 8 audited categorical columns have **0 missing values**, **0 leading/trailing whitespace issues**, **0 double-space issues**, and **0 case/whitespace collisions**:

| Column | Unique Values | Details / Notable Values |
| :--- | ---: | :--- |
| `Ship Mode` | `4` | `Standard Class` (`30,775`), `Second Class` (`10,309`), `First Class` (`7,505`), `Same Day` (`2,701`) |
| `Segment` | `3` | `Consumer` (`26,518`), `Corporate` (`15,429`), `Home Office` (`9,343`) |
| `Country` | `147` | Top: `United States` (`9,994`), `Australia` (`2,837`), `France` (`2,827`), `Mexico` (`2,644`), `Germany` (`2,065`) |
| `Market` | `7` | `APAC` (`11,002`), `LATAM` (`10,294`), `EU` (`10,000`), `US` (`9,994`), `EMEA` (`5,029`), `Africa` (`4,587`), `Canada` (`384`) |
| `Region` | `13` | `Central` (`11,117`), `South` (`6,645`), `EMEA` (`5,029`), `North` (`4,785`), `Africa` (`4,587`), `Oceania` (`3,487`), `West` (`3,203`), `Southeast Asia` (`3,129`), `East` (`2,848`), `North Asia` (`2,338`), `Central Asia` (`2,048`), `Caribbean` (`1,690`), `Canada` (`384`) |
| `Category` | `3` | `Office Supplies` (`31,273`), `Technology` (`10,141`), `Furniture` (`9,876`) |
| `Sub-Category` | `17` | Largest: `Binders` (`6,152`); smallest: `Tables` (`861`) |
| `Order Priority` | `4` | `Medium` (`29,433`), `High` (`15,501`), `Critical` (`3,932`), `Low` (`2,424`) |

Note on `Region` and `Market` naming: `EMEA`, `Africa`, and `Canada` appear identically in both `Market` and `Region` (each with `5,029`, `4,587`, and `384` rows respectively), whereas `Central`, `South`, and `North` in `Region` span multiple non-US/US markets (a known structure in Global Superstore that should be kept in mind during Q2 market/region grouping).

*Source table:* `reports/tables/categorical_audit_report.csv`

---

## 8. Dataset Consistency & Issues Requiring Attention Before Phase 2 (Section H)

Additional consistency checks surfaced the following structural details:

1. **Non-unique `Order ID` across dates/customers (`659` Order IDs):**
   - `659` `Order ID` values appear with more than one `Order Date` and more than one `Customer ID` (`419` across multiple `Segment`s, `37` across multiple `Market`s).
   - **Why this matters:** For **Q1, Q5, Q8, and Q12**, counting distinct `Order ID` or aggregating profit by raw `Order ID` alone could merge unrelated orders that happened to share an `Order ID` string across different customers, dates, or markets. Phase 2 should inspect sample colliding `Order ID`s and decide whether order-level keys require `Order ID` vs. composite keys (e.g., `(Order ID, Order Date, Customer ID)` or documenting exact `Order ID` behavior per `AGENT_RULES.md`).
2. **Many-to-many `Product ID` and `Product Name` mapping:**
   - `457` `Product ID` values map to multiple `Product Name` strings, and `1,944` `Product Name` values map to multiple `Product ID` values.
   - **Why this matters:** For **Q4 (Best-Selling Products)**, ranking by `Product Name` vs. `Product ID` can yield different results; Phase 2 should standardize which identifier defines a "product" for Q4.
3. **File Encoding (`cp1252`):**
   - Any future loader in `src/retailscope/` must explicitly read `Global_Superstore2.csv` with `encoding="cp1252"` (not default UTF-8).
4. **Date Strings (`DD-MM-YYYY`):**
   - `Order Date` and `Ship Date` must be parsed with `format="%d-%m-%Y"` (`dayfirst=True`) in Phase 2 so day/month values are never swapped.
5. **`Postal Code` Missingness (`80.5147%`):**
   - Missing exclusively outside the United States; do not impute or fabricate non-US postal codes.
6. **Zero-Profit Records (`668` rows) & Zero Shipping Cost (`2` rows):**
   - Confirm exact handling of `Profit == 0` in binary classification rules (Q17) and inspect the `2` zero-shipping-cost transactions during Phase 2/3.
