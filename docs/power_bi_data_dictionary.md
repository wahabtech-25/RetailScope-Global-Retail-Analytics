# RetailScope — Power BI Data Dictionary

All CSV files reside in `data/exports/power_bi/` (UTF-8 encoding, ISO `YYYY-MM-DD` dates, no index column).

---

## Key Granularity Distinctions
- **1 row in `Fact_OrderLines.csv`** = **1 product order line** (`51,290` rows total). Use this table for sales, profit, discount, category, sub-category, and product-group analysis.
- **1 row in `Fact_Transactions.csv`** = **1 distinct `Transaction Key`** (`Order ID + Customer ID + Order Date`, `25,754` rows total). Use this table for distinct order counts, transaction profitability, average order value, and transaction-level dispatch days.
- **1 row in `Fact_ModelPredictions_2014.csv`** = **1 predicted 2014 test order line** (`17,307` rows total; excludes break-even `Profit == 0` rows).

---

## 1. `Fact_OrderLines.csv` (`51,290` rows × `32` columns)
- **Purpose:** Primary order-line fact table preserving all `24` original columns plus derived analytical and relationship keys.
- **Primary Identifier:** `Row ID`
- **Relationship Columns:** `Order Date` (`DIM_Date[Date]`), `Product Group` (`DIM_Product[Product Group]`), `Customer ID` (`DIM_Customer[Customer ID]`), `Geography Key` (`DIM_Geography[Geography Key]`).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Row ID` | Whole Number | Unique order-line identifier (`51,290` unique) |
| `Order ID` | Text | Original raw order identifier (`25,035` unique; preserved unchanged) |
| `Order Date` | Date | Order placement date (`2011-01-01` to `2014-12-31`) |
| `Ship Date` | Date | Dispatch date (`2011-01-03` to `2015-01-07`; not delivery date) |
| `Ship Mode` | Text | `Standard Class`, `Second Class`, `First Class`, `Same Day` |
| `Customer ID` | Text | Unique customer identifier (`1,590` unique) |
| `Customer Name` | Text | Customer full name |
| `Segment` | Text | `Consumer`, `Corporate`, `Home Office` |
| `City` | Text | Destination city |
| `State` | Text | Destination state/province |
| `Country` | Text | Destination country (`147` unique) |
| `Postal Code` | Text | US ZIP code (`9,994` rows; empty for all `41,296` non-US rows) |
| `Market` | Text | Business market (`7` unique) |
| `Region` | Text | Geographic region (`13` unique) |
| `Product ID` | Text | Original raw SKU (`10,292` unique; preserved unchanged) |
| `Category` | Text | `Technology`, `Furniture`, `Office Supplies` |
| `Sub-Category` | Text | `17` product sub-categories |
| `Product Name` | Text | Product name (`3,788` unique) |
| `Sales` | Decimal Number | Order-line sales revenue (USD) |
| `Quantity` | Whole Number | Units ordered (`1` to `14`) |
| `Discount` | Decimal Number | Discount rate (`0.00` to `0.85`) |
| `Profit` | Decimal Number | Order-line net profit/loss (USD) |
| `Shipping Cost` | Decimal Number | Order-line shipping charge (USD) |
| `Order Priority` | Text | `Critical`, `High`, `Medium`, `Low` |
| `Transaction Key` | Text | Derived order key (`Order ID + Customer ID + Order Date`, `25,754` unique) |
| `Product Group` | Text | Derived product key (`Product Name | Category | Sub-Category`, `3,797` unique) |
| `Geography Key` | Text | Derived geography key (`Country | Market | Region`, `152` unique) |
| `Order Year` | Whole Number | Calendar year from `Order Date` (`2011`–`2014`) |
| `Order Month Number` | Whole Number | Calendar month number (`1`–`12`) |
| `Order Month Name` | Text | Calendar month name (`January`–`December`) |
| `Order Quarter` | Text | Calendar quarter (`Q1`–`Q4`) |
| `Profitability` | Text | `Profitable` (`Profit > 0`), `Loss-making` (`< 0`), `Break-even` (`== 0`) |

---

## 2. `Fact_Transactions.csv` (`25,754` rows × `19` columns)
- **Purpose:** Transaction-level fact table aggregated by verified `Transaction Key`.
- **Primary Identifier:** `Transaction Key`
- **Relationship Columns:** `Order Date` (`DIM_Date[Date]`), `Customer ID` (`DIM_Customer[Customer ID]`), `Geography Key` (`DIM_Geography[Geography Key]`).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Transaction Key` | Text | Unique transaction key (`25,754` unique) |
| `Order ID` | Text | Original order ID string |
| `Customer ID` | Text | Customer ID (verified 1-to-1 per `Transaction Key`) |
| `Order Date` | Date | Order placement date (verified 1-to-1) |
| `Ship Date` | Date | Dispatch date (verified 1-to-1) |
| `Geography Key` | Text | Composite `Country | Market | Region` key (verified 1-to-1) |
| `Segment` | Text | Customer segment (verified 1-to-1) |
| `Market` | Text | Business market (verified 1-to-1) |
| `Region` | Text | Geographic region (verified 1-to-1) |
| `Country` | Text | Country (verified 1-to-1) |
| `Ship Mode` | Text | Shipping tier (verified 1-to-1) |
| `Order Priority` | Text | Priority level (verified 1-to-1) |
| `Total Sales` | Decimal Number | Sum of order-line `Sales` per transaction |
| `Total Profit` | Decimal Number | Sum of order-line `Profit` per transaction |
| `Total Quantity` | Whole Number | Sum of `Quantity` per transaction |
| `Order Line Count` | Whole Number | Number of line items in the transaction |
| `Average Discount` | Decimal Number | Arithmetic mean of line-level `Discount` within transaction |
| `Order-to-Ship Days` | Whole Number | `Ship Date - Order Date` in days (dispatch interval, not delivery time) |
| `Transaction Profitability` | Text | `Profitable` (`19,277`), `Loss-making` (`6,314`), `Break-even` (`163`) |

---

## 3. `DIM_Date.csv` (`1,461` rows × `6` columns)
- **Purpose:** Continuous daily calendar (`2011-01-01` to `2014-12-31`).
- **Primary Identifier:** `Date` (links to `Order Date` in fact tables).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Date` | Date | Continuous calendar date (`2011-01-01` to `2014-12-31`) |
| `Year` | Whole Number | Calendar year (`2011`–`2014`) |
| `Month Number` | Whole Number | Month number (`1`–`12`) used to sort `Month Name` |
| `Month Name` | Text | Full month name (`January`–`December`) |
| `Quarter` | Text | Quarter label (`Q1`–`Q4`) |
| `Year-Month` | Text | Year-month label (`YYYY-MM`) |

---

## 4. `DIM_Product.csv` (`3,797` rows × `4` columns)
- **Purpose:** Global product lookup using approved `Product Group`.
- **Primary Identifier:** `Product Group` (links to `Fact_OrderLines[Product Group]`).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Product Group` | Text | Unique `Product Name | Category | Sub-Category` (`3,797` unique) |
| `Product Name` | Text | Product name (`3,788` unique; `"Staples"` separated across `10` groups) |
| `Category` | Text | Product category (`3` unique) |
| `Sub-Category` | Text | Product sub-category (`17` unique) |

---

## 5. `DIM_Customer.csv` (`1,590` rows × `3` columns)
- **Purpose:** Customer lookup table (`0` name/segment conflicts across `Customer ID`s).
- **Primary Identifier:** `Customer ID` (links to `Fact_OrderLines` and `Fact_Transactions`).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Customer ID` | Text | Unique customer ID (`1,590` unique) |
| `Customer Name` | Text | Customer full name |
| `Segment` | Text | Customer segment (`Consumer`, `Corporate`, `Home Office`) |

---

## 6. `DIM_Geography.csv` (`152` rows × `4` columns)
- **Purpose:** Unique geographical combinations of `Country`, `Market`, and `Region` (accounts for `Austria` and `Mongolia` spanning `2` markets/regions and `United States` spanning `4` regions).
- **Primary Identifier:** `Geography Key` (links to `Fact_OrderLines` and `Fact_Transactions`).

| Column Name | Expected Power BI Type | Meaning / Notes |
| :--- | :--- | :--- |
| `Geography Key` | Text | Unique `Country | Market | Region` (`152` unique) |
| `Country` | Text | Country name (`147` unique) |
| `Market` | Text | Business market (`7` unique) |
| `Region` | Text | Geographic region (`13` unique) |

---

## 7. `Fact_ModelPredictions_2014.csv` (`17,307` rows × `22` columns)
- **Purpose:** 2014 test-set XGBoost loss-prediction outputs joined to `Fact_OrderLines` on `Row ID` (excludes `Profit == 0` break-even rows).
- **Primary Identifier:** `Row ID`
- **Columns:** `Row ID` (Whole Number), `Transaction Key` (Text), `Order Date` (Date), `Sales` (Decimal), `Quantity` (Whole Number), `Discount` (Decimal), `Category` (Text), `Sub-Category` (Text), `Segment` (Text), `Country` (Text), `Market` (Text), `Region` (Text), `Ship Mode` (Text), `Order Priority` (Text), `Actual Profit` (Decimal), `Actual Class` (Whole Number: `0` = Loss, `1` = Profitable), `Actual Profitability Label` (Text), `Predicted Class at Default Threshold` (Whole Number at `0.50`), `Predicted Class at Selected Threshold` (Whole Number at `0.80`), `Predicted Loss Probability` (Decimal `0–1`), `Predicted Profitable Probability` (Decimal `0–1`), `Predicted Profitability Label at Selected Threshold` (Text).

---

## 8. `Fact_ModelPerformance.csv` (`2` rows × `11` columns)
- **Purpose:** Verified Phase 5 2014 test evaluation metrics for `0.50` (default) and `0.80` (selected validation) thresholds.
- **Primary Identifier:** `Setting`
- **Columns:** `Setting` (Text), `Loss Threshold` (Decimal), `Accuracy` (Decimal), `Balanced Accuracy` (Decimal), `Loss Precision` (Decimal), `Loss Recall` (Decimal), `Loss F1-score` (Decimal), `Profitable Precision` (Decimal), `Profitable Recall` (Decimal), `ROC-AUC` (Decimal, Loss-positive), `PR-AUC` (Decimal, Loss-positive).
