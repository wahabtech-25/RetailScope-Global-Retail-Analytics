# RetailScope — Power BI Data Model Guide

**Target Folder:** `data/exports/power_bi/`  
**Scope Note:** This guide documents the star-schema relationships to configure inside Microsoft Power BI Desktop during Phase 7. No `.pbix` file has been created in Phase 6.

---

## 1. Model Overview: Star Schema with Shared Dimensions

RetailScope separates **descriptive lookup tables (Dimensions)** from **measurement tables (Facts)**:

- **Dimension Tables (4):**
  - `DIM_Date` (`1,461` rows: `2011-01-01` to `2014-12-31`)
  - `DIM_Product` (`3,797` rows: unique `Product Group`)
  - `DIM_Customer` (`1,590` rows: unique `Customer ID`)
  - `DIM_Geography` (`152` rows: unique `Geography Key`)
- **Fact Tables (4):**
  - `Fact_OrderLines` (`51,290` rows: one row per product order line)
  - `Fact_Transactions` (`25,754` rows: one row per distinct `Transaction Key`)
  - `Fact_ModelPredictions_2014` (`17,307` rows: 2014 XGBoost test-set predictions, excluding break-even rows)
  - `Fact_ModelPerformance` (`2` rows: verified 2014 XGBoost evaluation summary at thresholds `0.50` and `0.80`)

---

## 2. Recommended Core Relationships

Configure these **7 one-to-many (`1:*`)** relationships with **Single** cross-filter direction (Dimension filters Fact):

| # | From (Dimension — `1` Side) | To (Fact — `*` Side) | Cardinality | Cross-Filter Direction |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `DIM_Date[Date]` | `Fact_OrderLines[Order Date]` | One-to-Many (`1:*`) | Single (`DIM_Date` → `Fact_OrderLines`) |
| 2 | `DIM_Date[Date]` | `Fact_Transactions[Order Date]` | One-to-Many (`1:*`) | Single (`DIM_Date` → `Fact_Transactions`) |
| 3 | `DIM_Product[Product Group]` | `Fact_OrderLines[Product Group]` | One-to-Many (`1:*`) | Single (`DIM_Product` → `Fact_OrderLines`) |
| 4 | `DIM_Customer[Customer ID]` | `Fact_OrderLines[Customer ID]` | One-to-Many (`1:*`) | Single (`DIM_Customer` → `Fact_OrderLines`) |
| 5 | `DIM_Customer[Customer ID]` | `Fact_Transactions[Customer ID]` | One-to-Many (`1:*`) | Single (`DIM_Customer` → `Fact_Transactions`) |
| 6 | `DIM_Geography[Geography Key]` | `Fact_OrderLines[Geography Key]` | One-to-Many (`1:*`) | Single (`DIM_Geography` → `Fact_OrderLines`) |
| 7 | `DIM_Geography[Geography Key]` | `Fact_Transactions[Geography Key]` | One-to-Many (`1:*`) | Single (`DIM_Geography` → `Fact_Transactions`) |

### Optional Relationships for Model Predictions (Page 6)
- `Fact_ModelPredictions_2014` can stand alone for the dedicated XGBoost Risk Insights page (it already contains `Order Date`, `Category`, `Sub-Category`, `Segment`, `Country`, `Market`, `Region`, `Ship Mode`, and `Order Priority`), **or** you may link `DIM_Date[Date]` → `Fact_ModelPredictions_2014[Order Date]` (`1:*`, Single direction) if you want shared date slicers across pages.
- `Fact_ModelPerformance` is a small disconnected summary table (`2` rows) used directly in KPI cards and threshold comparison tables on Page 6.

---

## 3. Core Modeling Concepts Explained Simply

### Dimension Tables vs. Fact Tables
- **Dimension tables** answer *"Who, What, Where, When?"* (`DIM_Customer`, `DIM_Product`, `DIM_Geography`, `DIM_Date`). Every key in a dimension table appears **exactly once** (unique primary key).
- **Fact tables** store business events and numbers (*"How much was sold, what was the profit, how many days to dispatch?"*). Keys appear **many times** in fact tables because one customer places many orders and one date has many transactions.

### One-to-Many (`1:*`) and Single Filter Direction
- In a **one-to-many** relationship, one unique row in a dimension table (for example, `DIM_Customer[Customer ID] = "AA-10315"`) matches many rows in `Fact_OrderLines` and `Fact_Transactions`.
- **Single filter direction** means slicers and visual filters always flow **downhill** from the Dimension (`1` side) to the Fact (`*` side). Never turn on bi-directional filtering unless strictly necessary, as it can introduce filter ambiguity across multiple fact tables.

### Why `Fact_OrderLines` and `Fact_Transactions` Must NOT Be Joined Directly
1. **Different Granularity:** `Fact_OrderLines` has `51,290` rows (multiple items per order), while `Fact_Transactions` has `25,754` rows (one row per `Transaction Key`).
2. **Avoid Double-Counting & Ambiguity:** Joining two fact tables directly creates a many-to-many or ambiguous filter path where filtering `Product Group` could distort transaction-level totals, or summing `Fact_Transactions[Total Sales]` alongside `Fact_OrderLines[Sales]` could cause confusion.
3. **Conformed Dimensions Solve This Cleanly:** Instead of joining the two fact tables together, both `Fact_OrderLines` and `Fact_Transactions` connect independently to the shared dimensions (`DIM_Date`, `DIM_Customer`, `DIM_Geography`). When a user selects `Year = 2014` or `Market = APAC` from a dimension slicer, Power BI filters both fact tables cleanly and independently.

---

## 4. Import Settings Checklist for Phase 7

When loading CSVs into Power BI Desktop:
- Select **UTF-8** encoding (`65001`).
- Ensure `Postal Code` in `Fact_OrderLines` is treated as **Text** (not summed as a number).
- Mark `DIM_Date` as the **Date Table** (`DIM_Date[Date]`), and sort `DIM_Date[Month Name]` by `DIM_Date[Month Number]` so months display in January–December order rather than alphabetically.
- Disable Power BI's **Auto date/time** option and disable auto-detected relationships that conflict with the 7 defined relationships above.
