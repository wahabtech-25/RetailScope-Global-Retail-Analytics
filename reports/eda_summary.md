# RetailScope — Phase 3 Exploratory Data Analysis (EDA) Summary

**Notebook:** `notebooks/03_exploratory_data_analysis.ipynb`  
**Input Dataset (Unmodified):** `data/processed/Global_Superstore_Cleaned.csv`  
**Supporting Tables:** `reports/tables/eda_*.csv` (`15` tables)  
**Generated Figures:** `reports/figures/eda_*.png` (`33` charts)  

---

## 1. Project and EDA Objective

**RetailScope — Global Retail Intelligence & Analytics** aims to answer the central business question:  
*"Is Global Superstore Growing Profitably, and What Should the Business Improve to Perform Better?"*

The objective of **Phase 3 (Exploratory Data Analysis)** was strictly preliminary exploration:
- Validate the approved analytical identifiers (`Transaction Key` and `Product Name + Category + Sub-Category`) in memory without modifying the cleaned dataset.
- Understand numerical distributions, time-based sales behavior, order-line profitability patterns, customer activity, product categories, geographic performance, discount–profit associations, and shipping dispatch intervals.
- Identify key observations and data nuances to guide the complete 18-question business analysis in Phase 4.

---

## 2. Dataset Overview

From `reports/tables/eda_dataset_overview.csv`:
- **Order-Line Rows:** `51,290`
- **Original Columns:** `24` (`Row ID` is unique across all `51,290` rows)
- **Order Date Range:** `2011-01-01` to `2014-12-31`
- **Ship Date Range:** `2011-01-03` to `2015-01-07` (the `286` early-2015 dispatch rows correspond to late-2014 orders)
- **Distinct Customers (`Customer ID`):** `1,590`
- **Distinct Raw `Order ID`s:** `25,035`
- **Distinct `Transaction Key` (`Order ID + Customer ID + Order Date`):** `25,754` (`0` collisions across `Order Date`, `Customer ID`, `Segment`, or `Market`)
- **Distinct Product IDs / Product Names / Product Groups (`Product Name + Category + Sub-Category`):** `10,292` / `3,788` / `3,797`
  - Only one product name (`"Staples"`) appears across multiple categories and sub-categories (`10` combinations: `1` in `Furniture > Furnishings` and `9` in `Office Supplies`), which accounts for the `9` additional groups (`3,788 + 9 = 3,797`).
- **Geographic & Product Coverage:** `147` Countries, `7` Markets, `13` Regions, `3` Categories, `17` Sub-Categories.

---

## 3. Important Numerical Observations

From `reports/tables/eda_numeric_summary.csv`:

| Column | Mean | Median | Min | Max | Std Dev | Skewness | Distribution Shape |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `Sales` | `246.49` | `85.05` | `0.44` | `22,638.48` | `487.57` | `8.14` | Heavily right-skewed with high-value orders |
| `Profit` | `28.61` | `9.24` | `-6,599.98` | `8,399.98` | `174.34` | `4.16` | Concentrated near zero with extreme positive and negative tails |
| `Quantity` | `3.48` | `3.00` | `1.00` | `14.00` | `2.28` | `1.36` | Moderately right-skewed discrete counts |
| `Discount` | `0.14` | `0.00` | `0.00` | `0.85` | `0.21` | `1.39` | Right-skewed with large zero-discount spike (`29,009` rows) |
| `Shipping Cost` | `26.38` | `7.79` | `0.00` | `933.57` | `57.30` | `5.86` | Heavily right-skewed (`2` zero-cost rows) |

Because `Sales`, `Profit`, and `Shipping Cost` are strongly skewed with large legitimate transactions in the tails, medians and totals should always be examined alongside averages in Phase 4.

---

## 4. Initial Sales Patterns

From `reports/tables/eda_yearly_sales.csv`, `eda_quarterly_sales.csv`, and `eda_monthly_sales.csv`:
- **Total Sales (2011–2014):** **`$12,642,501.91`** across `25,754` distinct transactions (`51,290` order lines).
- **Yearly Sales Totals, Sales Share of Total (%), and Year-over-Year Growth (%):**
  - `2011`: `$2,259,450.90` | Sales Share of Total (%): `17.87%` | Year-over-Year Growth (%): `N/A` (`2010` not present in dataset) | `4,516` transactions
  - `2012`: `$2,677,438.69` | Sales Share of Total (%): `21.18%` | Year-over-Year Growth (%): **`18.50%`** | `5,480` transactions
  - `2013`: `$3,405,746.45` | Sales Share of Total (%): `26.94%` | Year-over-Year Growth (%): **`27.20%`** *(exact calculation: `(3,405,746.44938 - 2,677,438.6944) / 2,677,438.6944 * 100 = 27.2017%`)* | `6,890` transactions
  - `2014`: `$4,299,865.87` | Sales Share of Total (%): `34.01%` | Year-over-Year Growth (%): **`26.25%`** | `8,868` transactions
- **Difference Between Sales Share and Year-over-Year Growth:**
  - **Sales Share of Total (%)** measures what percentage of total 4-year sales occurred in each individual year (the four shares `17.87% + 21.18% + 26.94% + 34.01%` sum to `100.00%`).
  - **Year-over-Year Growth (%)** measures how much sales changed from one year to the next (`(Current Year Sales - Previous Year Sales) / Previous Year Sales * 100`).
- **Recurring Quarterly Seasonality:** Every year shows the same seasonal climb from **Q1** (lowest) to **Q4** (highest), peaking in November–December (`2014-11` reached `$555,279.03` and `2014-12` reached `$503,143.69`).
- **Category & Market Leaders:** `Technology` (`$4,744,557.50`) leads sales, followed by `Furniture` (`$4,110,874.19`) and `Office Supplies` (`$3,787,070.23`). `APAC` (`$3,585,744.13`) and `EU` (`$2,938,089.06`) are the largest sales markets.

---

## 5. Initial Profitability Patterns

From `reports/tables/eda_profitability_summary.csv`:
- **Overall Total Profit:** **`$1,467,457.29`** (mean `$28.61` per order line).
- **Order-Line Profitability Classification:**
  - **Profitable (`Profit > 0`):** `38,078` order lines (`74.24%`), contributing `$9,999,778.62` in sales and `$2,388,103.45` in profit (average `+$62.72`).
  - **Loss-making (`Profit < 0`):** `12,544` order lines (`24.46%`), contributing `$2,490,017.62` in sales and `-$920,646.16` in profit (average `-$73.39`).
  - **Break-even (`Profit == 0`):** `668` order lines (`1.30%`), contributing `$152,705.67` in sales and `$0.00` profit.
- **Category Profit Imbalance:** `Technology` generates the highest total profit (`$663,778.73`), followed by `Office Supplies` (`$518,473.83`). `Furniture` generates the lowest total profit (`$285,204.72`) despite having higher sales than `Office Supplies`.
- *Note:* These counts reflect **order-line** profitability; order-level (`Transaction Key`) profitability will be evaluated in Phase 4 (Q8).

---

## 6. Customer Observations

From `reports/tables/eda_customer_segment_summary.csv`:
- **Distinct Customers (`1,590`):** Divided cleanly across the three segments without overlap: `Consumer` (`818`), `Corporate` (`476`), and `Home Office` (`296`).
- **Segment Shares:**
  - `Consumer`: `13,305` transactions (`51.66%`), `$6,507,949.42` sales, `$749,239.78` profit.
  - `Corporate`: `7,732` transactions (`30.02%`), `$3,824,697.52` sales, `$441,208.33` profit.
  - `Home Office`: `4,717` transactions (`18.32%`), `$2,309,854.97` sales, `$277,009.18` profit.
- **Repeat-Purchase Behaviour:** Counting distinct `Transaction Key` values per `Customer ID` shows that **`1,580` customers (`99.37%`)** placed `2` or more transactions (median `14.0`, mean `16.2`, max `41`), while only `10` customers (`0.63%`) were one-time buyers (`1` transaction). Average transactions per customer are nearly identical across segments (`15.94` to `16.27`).

---

## 7. Product Observations

From `reports/tables/eda_product_category_summary.csv`, `eda_subcategory_summary.csv`, `eda_top_products_sales.csv`, and `eda_top_products_quantity.csv`:
- **Order-Line Volume vs. Revenue:** `Office Supplies` generates `60.97%` of all order lines (`31,273`) and `108,182` units sold across `2,079` distinct product groups, whereas `Technology` leads revenue (`$4.74M`) and profit (`$663.78K`) with only `10,141` order lines.
- **Sub-Category Highlights:** `Binders` (`6,152` lines) and `Storage` (`5,059` lines) are the most frequent sub-categories. `Phones` (`$1,706,824.14`) and `Copiers` (`$1,509,436.27`) lead in sales, while `Copiers` (`$258,567.55`) leads in total profit. Conversely, **`Tables`** (`861` lines, `$757,041.92` sales) records a **negative total profit (`-$64,083.39`)**.
- **Preliminary Top Products (`Product Name + Category + Sub-Category`):**
  - Top Sales items are Smartphones led by `Apple Smart Phone, Full Size` (`$86,935.78`) and `Cisco Smart Phone, Full Size` (`$76,441.53`), plus `Canon imageCLASS 2200 Advanced Copier` (`$61,599.82`). Notice that `Samsung Smart Phone, Cordless` is in the Top 10 by Sales (`$48,653.46`) yet shows slight negative profit (`-$198.09`).
  - Top Quantity items are high-volume office supplies led by `Cardinal Index Tab, Clear` (`337` units) and `Eldon File Cart, Single Width` (`321` units). Splitting `"Staples"` by `Category` and `Sub-Category` prevents combining unrelated items under a generic name.

---

## 8. Regional Observations

From `reports/tables/eda_market_summary.csv` and `eda_region_summary.csv`:
- **Market Performance:** `APAC` (`$3,585,744.13` sales, `12.16%` margin) and `EU` (`$2,938,089.06` sales, `12.69%` margin) generate the highest sales and profit. `Canada` has the smallest sales (`$66,928.17`) but the highest profit margin (`26.62%`), while `EMEA` (`$806,161.31` sales, `$43,897.97` profit) has the lowest market margin (`5.45%`).
- **Region Performance:** `Central` leads in both sales (`$2,822,302.52`) and profit (`$311,403.98`), while `North Asia` (`19.52%` margin) and `Central Asia` (`17.60%` margin) show strong profitability. In contrast, **`Southeast Asia`** (`$884,423.17` sales, `$17,852.33` profit) records an unusually low **`2.02%`** profit margin, and `EMEA` (`5.45%`) and `South` (`8.77%`) also trail the overall average.
- **Country Highlights:** The `United States` (`$2,297,200.86` sales, `$286,397.02` profit) leads all `147` countries. Among the top 15 countries by sales, **`Philippines`** (`$183,420.17` sales) stands out with negative total profit (`-$16,128.23`).

---

## 9. Discount and Profit Relationship Observations

From `reports/tables/eda_correlation_summary.csv` and the Discount exploration:
- **Linear Correlations:**
  - `Discount` vs. `Profit`: **`r = -0.3165`** (moderate negative linear relationship)
  - `Sales` vs. `Profit`: **`r = +0.4849`** (moderate positive linear relationship)
  - `Sales` vs. `Shipping Cost`: **`r = +0.7681`** (strong positive linear relationship)
  - `Quantity` vs. `Profit`: **`r = +0.1044`** (weak positive linear relationship)
- **Threshold Behaviour:** Zero-discount lines (`29,009` rows at `0.0`) generate `$1,770,695.27` in total profit (`+$61.04` average, `$17.82` median). Across higher discount levels above `20%` (such as `0.30`, `0.40`, `0.50`, `0.60`, and `0.70`), both average and median profit turn sharply negative (`0.70` averages `-$104.34` with `-$186,350.48` total loss).
- **Fractional Discount Tiers:** In addition to standard 10%-step tiers, small counts of fractional values exist (`0.002`, `0.202`, `0.402`, `0.602`).
- **Causation Reminder:** These observed relationships indicate statistical association only and **do not establish causation**.

---

## 10. Shipping Observations

From `reports/tables/eda_shipping_summary.csv`:
- **Transaction-Level Consistency (`25,754` `Transaction Key`s):** Every `Transaction Key` has **zero inconsistencies** across `Order Date`, `Ship Date`, `Ship Mode`, and `Order Priority` (`0` keys map to more than one value in any of these four fields).
- **Order-to-Ship Dispatch Interval (`Ship Date - Order Date`):** Spans `0` to `7` days overall (transaction-level mean `3.9665` days vs. order-line mean `3.9694` days; median `4.00` days in both). Remember this measures **dispatch interval only**, not actual delivery time.
- **Transaction-Level vs. Order-Line Comparison by `Ship Mode`:**
  - `Same Day`: `1,349` transactions (`0.0423` avg days) vs. `2,701` order lines (`0.0374` avg days), difference `+0.0049` days, median `0.0` days, avg shipping cost `$85.97` per transaction (`$42.94` per line).
  - `First Class`: `3,847` transactions (`2.1892` avg days) vs. `7,505` order lines (`2.1817` avg days), difference `+0.0075` days, median `2.0` days, avg shipping cost `$80.09` per transaction (`$41.05` per line).
  - `Second Class`: `5,146` transactions (`3.2200` avg days) vs. `10,309` order lines (`3.2302` avg days), difference `-0.0102` days, median `3.0` days, avg shipping cost `$61.04` per transaction (`$30.47` per line).
  - `Standard Class`: `15,412` transactions (`5.0029` avg days) vs. `30,775` order lines (`4.9980` avg days), difference `+0.0049` days, median `5.0` days, avg shipping cost `$39.88` per transaction (`$19.97` per line).
- **Why Both Are Reported:** Computing dispatch averages at the distinct `Transaction Key` level prevents multi-line transactions from being weighted multiple times. The numerical differences are tiny (`<= 0.0102` days), and all medians are identical across both methods.
- **Order Priority Distribution (Distinct Transactions / Order Lines):** `Medium` (`14,736` / `29,433`), `High` (`7,830` / `15,501`), `Critical` (`1,973` / `3,932`), and `Low` (`1,215` / `2,424`).

---

## 11. Important Findings for Phase 4

1. **Profitability vs. Growth Tension (Q1, Q3, Q6, Q13):** Sales nearly doubled from 2011 to 2014, yet `24.46%` of order lines lose money and `Tables` loses `-$64.08K` overall. Phase 4 should analyze sub-category profit margins and year-by-year consistency.
2. **Discount Threshold Investigation (Q9, Q17):** Losses cluster heavily above `20%` discount; Phase 4 should bin discounts cleanly (accounting for `0.002`, `0.202`, `0.402`, `0.602`) and test whether discount interacts with category and region.
3. **Regional Anomalies (Q2, Q14):** `Southeast Asia` (`2.02%` margin), `EMEA` (`5.45%` margin), and countries like `Philippines` (`-$16.13K` profit) need country- and category-level drill-downs.
4. **Order-Level vs. Line-Level Profitability (Q8, Q12):** Because `12,778` raw orders (and multi-line `Transaction Key` orders) combine multiple items, Phase 4 must aggregate profit by `Transaction Key` (and document comparison with raw `Order ID`) before classifying whole orders as profitable or loss-making.
5. **Customer Repeat Dynamics (Q7):** With `1,580` repeat buyers vs. `10` one-time buyers (`Transaction Key` basis), Phase 4 should verify how customer counts and sales shares look under both `Transaction Key` and raw `Order ID`.

---

## 12. Data Limitations

1. **No Delivery Date:** `Ship Date` indicates dispatch only; actual transit or delivery time is unavailable.
2. **Missing Business Attributes:** No customer gender, payment method, or customer review/feedback columns exist.
3. **Missing Non-US Postal Codes:** `41,296` non-US rows (`80.51%`) have missing `Postal Code` values.
4. **Identifier Nuances:** `660` raw `Order ID` collisions require `Transaction Key` for distinct transaction counts, and fractional discount values (`0.002`, `0.202`, `0.402`, `0.602`) require range-based binning rather than exact matching.
5. **Observational Data Only:** Historical observational data shows associations, not causal proof.

---

## 13. Conclusion

Exploratory Data Analysis confirms that Global Superstore achieved strong, seasonal revenue growth from 2011 to 2014 (`$12.64M` total sales across `25,754` distinct transactions), driven primarily by `APAC`, `EU`, `Technology`, and `Consumer` orders. However, profitability is uneven: nearly a quarter (`24.46%`) of order lines lose money, `Furniture` (`Tables`) and regions such as `Southeast Asia` and `EMEA` show weak or negative margins, and higher discounts (`>20%`) are strongly associated with negative profits. These exploratory patterns directly establish the analytical focus for Phase 4.
