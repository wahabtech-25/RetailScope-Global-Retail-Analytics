# RetailScope — Phase 2 Data Identity Investigation, Cleaning & Preprocessing Report

**Notebook:** `notebooks/02_data_cleaning.ipynb`  
**Raw Input (Preserved Untouched):** `data/raw/Global_Superstore2.csv`  
**Cleaned Output:** `data/processed/Global_Superstore_Cleaned.csv`  
**Supporting Tables:** `reports/tables/`  

---

## 1. Original Dataset Condition

Before cleaning, `data/raw/Global_Superstore2.csv` contained:
- **Rows & Columns:** `51,290` rows × `24` columns (`Row ID` unique across all `51,290` records).
- **Encoding:** Windows-1252 (`cp1252`); standard UTF-8 decoding failed on accented/punctuation characters.
- **Duplicates:** `0` exact duplicate rows and `0` duplicate rows excluding `Row ID`.
- **Dates:** `Order Date` (`2011-01-01` to `2014-12-31`) and `Ship Date` (`2011-01-03` to `2015-01-07`, including `286` early-2015 dispatches) stored as `DD-MM-YYYY` text strings, with `0` missing values and `0` records where `Ship Date < Order Date`.
- **Numeric Columns:** `Sales`, `Quantity`, `Discount`, `Profit`, and `Shipping Cost` had `0` missing values and `0` invalid numeric values (`38,078` positive-profit, `12,544` negative-profit, `668` zero-profit rows, and `2` zero-shipping-cost rows).
- **Missing Values:** Only `Postal Code` had missing values (`41,296` rows / `80.5147%`, exclusively non-US rows). Due to `NaN` values, `Postal Code` was read as `float64`.
- **Categorical Columns:** Zero missing values and zero whitespace or case-collision issues across `Ship Mode`, `Segment`, `Country`, `Market`, `Region`, `Category`, `Sub-Category`, and `Order Priority`.

---

## 2. Important Issue A — Order ID Collision Findings

Inspection of `Order ID` revealed that **`660` distinct `Order ID` values** collide across separate transactions:
- `659` `Order ID`s appear with **multiple `Order Date`s**
- `659` `Order ID`s appear with **multiple `Customer ID`s**
- `419` `Order ID`s appear with **multiple `Segment`s**
- `37` `Order ID`s appear with **multiple `Market`s**
- `58` `Order ID`s appear with **multiple `Country` values**

Specific edge cases observed:
- `ES-2014-1903302`: Same `Order ID` and same `Customer ID` in EU (Austria), placed on two different dates (`28-04-2014` and `13-08-2014`).
- `ES-2014-5886915`: Same `Order ID` and same `Order Date` (`09-08-2014`) in EU (Spain), belonging to two different `Customer ID`s.
- Additional examples (10 colliding `Order ID`s across Algeria, Canada, and Democratic Republic of the Congo) are saved in `reports/tables/order_id_collision_examples.csv`.

### Candidate Order Identifier Comparison

| Candidate Key | Distinct Groups | Multi-Order Date | Multi-Customer ID | Multi-Market | Multi-Country | Multi-Segment |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Order ID` | `25,035` | `659` | `659` | `37` | `58` | `419` |
| `Order ID + Customer ID` | `25,753` | `1` | `0` | `0` | `0` | `0` |
| `Order ID + Customer ID + Order Date` | `25,754` | `0` | `0` | `0` | `0` | `0` |
| `Order ID + Customer ID + Order Date + Market` | `25,754` | `0` | `0` | `0` | `0` | `0` |

*Source table:* `reports/tables/order_id_candidate_comparison.csv`

### Recommendation (Awaiting Approval)
- **`Order ID + Customer ID + Order Date`** is the safest order identifier: it resolves **100%** of multi-date, multi-customer, multi-market, multi-country, and multi-segment collisions (`25,754` distinct transactions), while adding `Market` yields zero additional groups (`25,754`).
- Per Phase 2 rules, no composite order key has been created in the cleaned CSV yet, and raw `Order ID` remains unchanged until you approve which key Phase 3 should use for Q1, Q5, Q8, and Q12.

---

## 3. Important Issue B — Product ID and Product Name Mapping Findings

Inspection confirmed a many-to-many relationship between `Product ID` and `Product Name`:
- **`457` `Product ID`s map to multiple `Product Name`s:**
  - `334` span multiple `Market`s, `422` span multiple `Country` values, `1` spans multiple `Sub-Category` values, and `0` span multiple `Category` values.
  - For example, `FUR-BO-10000087` maps to `"Dania Classic Bookcase, Mobile"` in `APAC` and `"Sauder Corner Shelving, Pine"` in `LATAM` — completely different products reusing the same SKU string across regional catalogs.
- **`1,944` `Product Name`s map to multiple `Product ID`s:**
  - `1,935` span multiple `Market`s and `Country` values, and **`1` (`"Staples"`)** spans multiple `Category` and `Sub-Category` values.
  - For example, `"Acco 3-Hole Punch, Clear"` is sold under `OFF-ACC-10002849` (Africa/EMEA), `OFF-BI-10001138` (EU), `OFF-BI-10001293` (APAC), and `OFF-BI-10003585` (LATAM).
- Examples are saved in `reports/tables/product_id_to_names_examples.csv` and `reports/tables/product_name_to_ids_examples.csv`.

### Impact on Q4 (Best-Selling Products)

Testing overall Top-5 rankings across the three grouping methods (`reports/tables/product_grouping_comparison.csv`) shows substantial differences:
- **By `Product ID`:** Merges unrelated products that share a colliding `Product ID`. For example, `OFF-AR-10003651` ranks #1 by Quantity (`163` units) only because multiple distinct items share that ID; by Sales, `TEC-CO-10004722` (`$61,599.82`) ranks #1.
- **By `Product Name`:** Consolidates identical named products across regional catalogs. Top 4 by Sales become Smartphones (`Apple Smart Phone, Full Size` `$86,935.78`, `Cisco Smart Phone, Full Size` `$76,441.53`, `Motorola Smart Phone, Full Size` `$73,156.30`, `Nokia Smart Phone, Full Size` `$71,904.56`), and `Canon imageCLASS 2200 Advanced Copier` (`$61,599.82`) ranks #5; Top 1 by Quantity is `Staples` (`876` units).
- **By `Product ID + Product Name`:** Prevents merging different products with colliding `Product ID`s, but splits the same physical product across regional SKUs (e.g., Top 1 by Quantity becomes `OFF-AR-10000110 | Binney & Smith Sketch Pad, Blue` with `97` units).

### Recommendation (Awaiting Approval)
- **Do not use `Product ID` alone** for Q4 business-facing product reporting because `457` `Product ID`s collide across completely different items.
- **Recommended for Q4:** Use **`Product Name`** (for global business-facing product demand across markets), with explicit documentation of `"Staples"` spanning multiple categories, **or** **`Product ID + Product Name`** if you prefer keeping regional catalog SKUs distinct. Both options preserve original names/IDs without renaming or merging.

---

## 4. Cleaning Operations Performed

Only minimal, audit-supported cleaning steps were applied to a separate working copy (`df_clean`):
1. **Standardized File Encoding:** Loaded `Global_Superstore2.csv` with `encoding="cp1252"` and exported `Global_Superstore_Cleaned.csv` as `utf-8`.
2. **Parsed Calendar Dates:** Converted `Order Date` and `Ship Date` from `DD-MM-YYYY` strings using `format="%d-%m-%Y"`, validated `0` `NaT` values, confirmed `0` rows with `Ship Date < Order Date`, retained all `286` valid January 2015 shipping dates, and exported dates in unambiguous ISO `YYYY-MM-DD` format.
3. **Standardized `Postal Code` In-Memory Type:** Verified all `9,994` non-null `Postal Code` values are exact integers and converted the column to nullable `"Int64"` so exported CSV values have no `.0` decimal suffix while all `41,296` missing values remain empty (`NaN`/`<NA>`).
4. **Verified Categorical Cleanliness:** Re-confirmed `0` leading/trailing whitespace issues across all 8 categorical columns.

---

## 5. Operations Intentionally Not Performed

- Did **not** modify, overwrite, or move `data/raw/Global_Superstore2.csv`.
- Did **not** remove any rows (`0` exact duplicates found; all `51,290` order lines preserved).
- Did **not** impute, zero-fill, or fabricate the `41,296` missing non-US `Postal Code` values.
- Did **not** alter negative `Profit` values (`12,544` rows), zero `Profit` values (`668` rows), or zero `Shipping Cost` values (`2` rows).
- Did **not** remove extreme/outlier financial values.
- Did **not** modify `Order ID`, `Product ID`, or `Product Name`, and did **not** add unapproved composite keys or Machine Learning target columns.

---

## 6. Before-and-After Comparison

| Check Item | Before (Raw CSV) | After (Cleaned CSV) | Status |
| :--- | :--- | :--- | :--- |
| **Row Count** | `51,290` | `51,290` | Preserved |
| **Column Count** | `24` | `24` | Preserved |
| **Distinct `Row ID`** | `51,290` | `51,290` | Preserved |
| **Encoding** | `cp1252` | `utf-8` | Standardized |
| **`Order Date` Format** | `DD-MM-YYYY` (`str`) | `YYYY-MM-DD` (ISO CSV) | Standardized |
| **`Ship Date` Format** | `DD-MM-YYYY` (`str`) | `YYYY-MM-DD` (ISO CSV) | Standardized |
| **`Postal Code` Missing Count** | `41,296` | `41,296` | Preserved |
| **`Postal Code` Format** | `float64` (with `.0`) | `Int64` in memory (integer text in CSV, empty for missing) | Standardized |
| **Positive / Negative / Zero Profit** | `38,078` / `12,544` / `668` | `38,078` / `12,544` / `668` | Preserved |
| **Zero `Shipping Cost` Rows** | `2` | `2` | Preserved |
| **2015 `Ship Date` Rows** | `286` | `286` | Preserved |
| **Raw CSV SHA-256** | `f4653031058bce3c6c510e0d113144133b36f83fa9bf03c03d66cf6c0567b89c` | `f4653031058bce3c6c510e0d113144133b36f83fa9bf03c03d66cf6c0567b89c` | Verified Identical |

*Source table:* `reports/tables/cleaning_before_after_summary.csv`

---

## 7. Expected Data Types for Power BI Import

When importing `data/processed/Global_Superstore_Cleaned.csv` into Microsoft Power BI (UTF-8 encoding):
- **Whole Number:** `Row ID`, `Quantity`
- **Text (Recommended for IDs & Postal Code):** `Order ID`, `Customer ID`, `Product ID`, `Postal Code` *(keep as Text in Power BI so US ZIPs are never summed and missing values stay blank; note `449` US values are 4-digit integers in the original source without leading zeros)*, `Ship Mode`, `Customer Name`, `Segment`, `City`, `State`, `Country`, `Market`, `Region`, `Category`, `Sub-Category`, `Product Name`, `Order Priority`
- **Date:** `Order Date`, `Ship Date` (`YYYY-MM-DD`)
- **Decimal Number:** `Sales`, `Discount`, `Profit`, `Shipping Cost`

---

## 8. Remaining Data Limitations

1. **Unavailable Business Columns:** No gender, payment method, customer feedback/review, or actual confirmed delivery date (`Ship Date` is dispatch date only).
2. **Non-US `Postal Code` Missingness:** `80.5147%` (`41,296` rows) remain null because non-US rows lack postal codes in the source dataset; additionally, `449` US postal codes below `10000` lack leading zeros in the raw numeric source.
3. **Identifier Collisions:** Raw `Order ID` (`660` colliding IDs) and raw `Product ID` (`457` colliding IDs) remain unaltered pending user approval of grouping keys.

---

## 9. Recommended Decisions Awaiting Your Approval (Before Phase 3)

1. **Order Identifier for Q1, Q5, Q8, Q12:** Approve using **`Order ID + Customer ID + Order Date`** (`25,754` distinct transactions) vs. raw `Order ID` (`25,035` values).
2. **Product Grouping Rule for Q4:** Approve grouping by **`Product Name`** (recommended for business-facing product demand across markets) vs. **`Product ID + Product Name`**.
3. **Zero-Profit (`668` rows) Policy for Future Q8 / Q17:** Confirm treating `Profit > 0` as profitable, `Profit < 0` as loss-making, and `Profit == 0` (`668` rows) as break-even (not loss-making).
