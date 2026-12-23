# RetailScope — Phase 4 Business Questions Analysis Report (Q1–Q18)

**Project:** RetailScope — Global Retail Intelligence & Analytics  
**Tagline:** Turning Retail Data into Business Insights.  
**Notebook:** `notebooks/04_business_questions_analysis.ipynb`  
**Cleaned Input (Unmodified):** `data/processed/Global_Superstore_Cleaned.csv` (`51,290` rows × `24` columns)  
**Supporting Tables:** `reports/tables/phase4/*.csv` (`39` tables) and `reports/tables/q17_classification_readiness.csv`  
**Visualizations:** `reports/figures/phase4/*.png` (`24` figures)  

---

## 1. Business Problem

**Central Business Question:**  
> *"Is Global Superstore Growing Profitably, and What Should the Business Improve to Perform Better?"*

Global Superstore sells products across `147` countries, `7` markets, and `13` regions in three product categories (`Technology`, `Furniture`, `Office Supplies`) and three customer segments (`Consumer`, `Corporate`, `Home Office`). Management needs evidence-based clarity on sales vs. profit growth, regional and sub-category profit leaks, discounting impacts, shipping dispatch timing, operational anomalies, and readiness for predictive modeling.

---

## 2. Analytical Objectives

This phase systematically answers all **18 finalized business questions (Q1–Q18)** organized into five connected business chapters:
1. **Chapter 1 — Are We Growing?** (`Q1`, `Q2`)
2. **Chapter 2 — What Drives Our Revenue?** (`Q3`, `Q4`, `Q5`, `Q7`, `Q11`)
3. **Chapter 3 — Are We Actually Profitable?** (`Q6`, `Q8`, `Q9`, `Q12`, `Q13`, `Q14`)
4. **Chapter 4 — Where Are the Operational Issues?** (`Q10`, `Q15`, `Q16`)
5. **Chapter 5 — What Should We Prepare For Next?** (`Q17` readiness only; `Q18` historical trend outlook only)

---

## 3. Data and Metric Definitions

- **Dataset Granularity:** Transaction / order-line level (`51,290` rows).
- **`Transaction Key`:** Derived in memory as `Order ID + Customer ID + Order Date` (`25,754` distinct transactions; `0` inconsistencies across `Order Date`, `Customer ID`, `Segment`, `Market`, `Ship Date`, `Ship Mode`, and `Order Priority`).
- **`Product Group`:** Derived in memory as `Product Name + Category + Sub-Category` (`3,797` distinct product groups; keeps `"Staples"` separated across its `10` category/sub-category pairs).
- **Profit Classification:** `Profitable` (`Profit > 0`), `Loss-making` (`Profit < 0`), `Break-even` (`Profit == 0`). Zero-profit records (`668` order lines / `163` transactions) are never classified as losses.
- **Group Profit Margin (%):** Always calculated as `(Total Profit / Total Sales) * 100`.
- **Average Order Value (AOV):** `Total Sales / Distinct Transactions`.
- **Order-to-Ship Days:** `Ship Date - Order Date` (dispatch interval only, **not** actual delivery time).

---

## 4. Important Methodological Decisions

1. **Primary vs. Secondary Order Key (`Q8`, `Q12`):** `Transaction Key` (`25,754`) is used as the primary order key because `660` raw `Order ID`s collide across different dates, customers, segments, or markets. Secondary comparisons with raw `Order ID` (`25,035`) are documented to show collision impact.
2. **Sales Share vs. YoY Growth (`Q1`):** `Sales Share of Total (%)` (fraction of 4-year total sales) is strictly separated from `Year-over-Year Growth (%)` (`N/A` for 2011 because 2010 is absent).
3. **Range-Based Discount Binning (`Q9`):** All `51,290` rows—including fractional values such as `0.002`, `0.202`, `0.402`, and `0.602`—are assigned cleanly to 10 mutually exclusive discount ranges.
4. **Statistical Thresholds (`Q6`, `Q13`, `Q14`, `Q15`, `Q16`):** Median thresholds (`Q6`, `Q13`, `Q14`), `Q3 + 1.5 * IQR` (`Q15`), and `Mean ± 1.5 * Std Dev` (`Q16`) are applied transparently without removing records or assuming errors/fraud.
5. **Phase 4 Scope Guardrails:** No XGBoost or ML model is trained (`Q17` is classification readiness only) and no ML time-series forecasting model is fitted (`Q18` is historical directional trend analysis only).

---

## 5. Business Questions Findings & Interpretations (Q1–Q18)

### Chapter 1 — Are We Growing?

#### Q1. Overall Business Growth
- **Calculated Results (`q01_yearly_performance.csv`, `q01_quarterly_performance.csv`, `q01_monthly_performance.csv`):**
  - `2011`: Sales `$2,259,450.90` (`17.87%` share), Profit `$248,940.81` (`11.02%` margin), `4,516` transactions (`N/A` YoY).
  - `2012`: Sales `$2,677,438.69` (`21.18%` share, **`+18.50%`** YoY), Profit `$307,415.28` (`11.48%` margin, **`+23.49%`** YoY), `5,480` transactions (`+21.35%` YoY).
  - `2013`: Sales `$3,405,746.45` (`26.94%` share, **`+27.20%`** YoY), Profit `$406,935.23` (`11.95%` margin, **`+32.37%`** YoY), `6,890` transactions (`+25.73%` YoY).
  - `2014`: Sales `$4,299,865.87` (`34.01%` share, **`+26.25%`** YoY), Profit `$504,165.97` (`11.73%` margin, **`+23.89%`** YoY), `8,868` transactions (`+28.71%` YoY).
  - Seasonal peaks occur every Q4 (peak sales month: `2014-11` `$555,279.03`; peak profit month: `2014-09` `$67,979.45`), while lowest months occur early in the year (`2011-02` sales `$91,152.16`; `2011-07` profit `$5,585.00`; steepest MoM sales decline `2012-01` `-59.34%`).
- **Business Interpretation:** Revenue, profit, and order volume all roughly doubled over four years, showing healthy expansion, though overall profit margin plateaued near `11.6%–11.9%`.

#### Q2. Market and Regional Performance
- **Calculated Results (`q02_market_performance.csv`, `q02_region_performance.csv`, `q02_country_performance.csv`):**
  - **Top Markets:** `APAC` (`$3,585,744.13` sales, `$436,000.05` profit, `12.16%` margin) and `EU` (`$2,938,089.06` sales, `$372,829.74` profit, `12.69%` margin), followed by `US` (`$2,297,200.86` sales, `$286,397.02` profit, `12.47%` margin) and `LATAM` (`$2,164,605.17` sales, `$221,643.49` profit, `10.24%` margin). `EMEA` has the weakest market margin (`5.45%`), while `Canada` has the highest (`26.62%`) on small volume (`$66,928.17`).
  - **Regions & Countries:** `Central` leads in sales (`$2,822,302.52`) and profit (`$311,403.98`); `Southeast Asia` has an unusually low `2.02%` margin (`$17,852.33` profit on `$884,423.17` sales). Top 3 countries by sales are `United States` (`$2,297,200.86`), `Australia` (`$925,235.85`), and `France` (`$858,931.08`).
- **Business Interpretation:** Growth is broad-based geographically, but margin gaps in `EMEA` and `Southeast Asia` drag down overall profitability.

---

### Chapter 2 — What Drives Our Revenue?

#### Q3. Product Category Performance
- **Calculated Results (`q03_yearly_category_performance.csv`, `q03_subcategory_performance.csv`):**
  - `Technology` ranked #1 in Sales, Profit, and Margin in every year 2011–2014 (overall `$4,744,557.50` sales, `$663,778.73` profit, `13.99%` margin).
  - `Office Supplies` generated `$3,787,070.23` sales and `$518,473.83` profit (`13.69%` margin).
  - `Furniture` generated `$4,110,874.19` sales but only `$285,204.72` profit (`6.94%` margin), dragged down by `Tables` (`-$64,083.39` profit).
- **Business Interpretation:** `Technology` and `Office Supplies` are the profit engines, whereas `Furniture` delivers high revenue with weak margin efficiency.

#### Q4. Best-Selling Products
- **Calculated Results (`q04_top_products_sales.csv`, `q04_top_products_quantity.csv`):**
  - Top-5 annual rankings shifted every year under the `Product Name + Category + Sub-Category` grouping.
  - High-ticket `Phones`, `Copiers`, and `Machines` led annual Sales (`2011`: `Cisco TelePresence System EX90 Videoconferencing Unit` `$22,638.48`, though at `-$1,811.08` loss; `2012`: `Nokia Smart Phone, Full Size` `$21,099.53`; `2013`: `Motorola Smart Phone, Full Size` `$29,357.10`; `2014`: `Canon imageCLASS 2200 Advanced Copier` `$35,699.90`).
  - Low-ticket office supplies led annual Quantity (`2011`: `Office Star Bag Chairs, Set of Two` `66` units; `2012`: `Avery Index Tab, Clear` & `Sanford Pencil Sharpener, Water Color` `84` units each; `2013`: `Cardinal Index Tab, Clear` `119` units; `2014`: `Stockwell Paper Clips, Assorted Sizes` `135` units).
- **Business Interpretation:** Revenue leadership comes from high-value technology/copier items, while unit demand leadership comes from repeatable office consumables.

#### Q5. Customer Segment Classification
- **Calculated Results (`q05_customer_segment_metrics.csv`):**
  - `Consumer`: `818` customers, `13,305` transactions, `$6,507,949.42` sales, `$749,239.78` profit, AOV `$489.14`, margin `11.51%`.
  - `Corporate`: `476` customers, `7,732` transactions, `$3,824,697.52` sales, `$441,208.33` profit, AOV `$494.66`, margin `11.54%`.
  - `Home Office`: `296` customers, `4,717` transactions, `$2,309,854.97` sales, `$277,009.18` profit, AOV `$489.69`, margin `11.99%`.
- **Business Interpretation:** `Consumer` is the most valuable segment by total volume (>51% of sales and profit), while per-transaction efficiency (AOV and margin) is nearly uniform across segments.

#### Q7. Customer Buying Behaviour
- **Calculated Results (`q07_customer_buying_behaviour.csv`):**
  - **Repeat Buyers (`>1` transaction):** `1,580` customers (`99.37%`), `25,744` transactions (avg `16.29`), `$12,639,336.33` Sales (`99.97%`), `$1,468,247.00` Profit (`100.05%`).
  - **One-time Buyers (`1` transaction):** `10` customers (`0.63%`), `$3,165.58` Sales (`0.03%`), **`-$789.71` Profit (`-0.05%`)**.
- **Business Interpretation:** Retention is the core revenue driver; almost all revenue and profit come from repeat customers.

#### Q11. Customer Segment and Product Preference
- **Calculated Results (`q11_segment_product_preference.csv`):**
  - Category sales shares are nearly identical across segments: `Technology` (`37.07%–38.95%`), `Furniture` (`31.08%–33.06%`), and `Office Supplies` (`29.87%–30.00%`). `Binders`, `Storage`, and `Art` lead order-line counts in all three segments.
- **Business Interpretation:** Product preferences do not differ sharply by customer segment; category-level margin differences affect all segments similarly.

---

### Chapter 3 — Are We Actually Profitable?

#### Q6. Product Profitability Groups
- **Calculated Results (`q06_product_profitability_groups.csv`):**
  - Using median sub-category Sales (`$749,237.02`) and median Profit (`$59,207.68`) as thresholds (`>= median` = High):
    - **High Sales – High Profit (`7`):** `Phones`, `Copiers`, `Chairs`, `Bookcases`, `Storage`, `Appliances`, `Accessories`.
    - **High Sales – Low Profit (`2`):** `Machines` (`$779,060.07` sales, `$58,867.87` profit), `Tables` (`$757,041.92` sales, `-$64,083.39` profit).
    - **Low Sales – High Profit (`2`):** `Binders` (`$461,911.51` sales, `$72,449.85` profit), `Paper` (`$244,291.72` sales, `$59,207.68` profit).
    - **Low Sales – Low Profit (`6`):** `Furnishings`, `Art`, `Supplies`, `Envelopes`, `Fasteners`, `Labels`.
- **Business Interpretation:** `Tables` and `Machines` require urgent margin review because they tie up high sales without delivering proportional profit.

#### Q8. Transaction Profitability Classification
- **Calculated Results (`q08_transaction_profitability.csv`, `q08_profitability_by_market.csv`, `q08_profitability_by_segment.csv`):**
  - Across `25,754` `Transaction Key`s: **`19,277` Profitable (`74.85%`, `$2,316,850.45`)**, **`6,314` Loss-making (`24.52%`, `-$849,393.16`)**, **`163` Break-even (`0.63%`, `$0.00`)**.
  - Loss-making transaction rates peak in `EMEA` (`31.22%`), `APAC` (`28.66%`), and `LATAM` (`26.80%`), while `Canada` has `0.00%` loss-making transactions (`203` profitable, `2` break-even). Segments vary narrowly (`24.16%–25.03%`).
  - **Raw `Order ID` Sensitivity Check:** Grouping by raw `Order ID` (`25,035`) merges `719` transactions across `660` colliding IDs (`18,754` Profitable, `6,125` Loss-making, `156` Break-even), confirming `Transaction Key` is essential to prevent offsetting unrelated orders.
- **Business Interpretation:** Nearly one in four transactions loses money (`-$849.39K` total loss drag), concentrated in specific international markets rather than customer segments.

#### Q9. Discount vs Profitability
- **Calculated Results (`q09_discount_range_analysis.csv`):**
  - Correlation (`Discount` vs. `Profit`): **`r = -0.3165`** (moderate negative association, not causal proof).
  - `No Discount (0%)` (`29,009` lines): `$1,770,695.27` profit, `25.32%` margin, **`0.00%` loss lines**.
  - `Above 0% to 10%` (`4,679` lines): `$338,189.26` profit, `17.23%` margin, `19.26%` loss lines.
  - `Above 10% to 20%` (`6,274` lines): `$173,254.84` profit, `9.86%` margin, `23.32%` loss lines.
  - `Above 20% to 30%` (`967` lines): `-$21,155.61` profit, `-5.53%` margin, **`62.15%` loss lines**.
  - `Above 30% to 40%` (`3,400` lines): `-$166,115.45` profit, `-23.69%` margin, **`80.21%` loss lines**.
  - `Above 40% to 50%` (`2,789` lines): `-$214,829.37` profit, `-45.26%` margin, **`96.09%` loss lines**.
  - `Above 50% to 90%` (`4,172` lines combined across `50%–60%`, `60%–70%`, `70%–80%`, `80%–90%`): **`100.00%` loss-making lines** (`-$412,581.66` combined loss).
- **Business Interpretation:** `20%` is the critical profitability threshold in historical data—every tier above `20%` produces net negative margin.

#### Q12. Order Size vs Profitability
- **Calculated Results (`q12_transaction_size_analysis.csv`):**
  - Transaction-level correlations: `Quantity` vs. `Profit` **`r = +0.1822`**, `Sales` vs. `Profit` **`r = +0.5145`**, `Quantity` vs. `Sales` **`r = +0.5295`**. (Raw `Order ID` gives `0.1886` / `0.5175`.)
  - Average profit rises with quantity (`1–3` units: `$17.45` avg / `$7.20` median; `16+` units: `$176.63` avg / `$147.25` median), but **loss rates remain ~24%–26% in every bucket** (`582` transactions with `16+` units still lost money, `25.62%`).
- **Business Interpretation:** Larger orders do not protect against losses when discounting or low-margin products are involved.

#### Q13. High Sales but Low or Negative Profit
- **Calculated Results (`q13_subcategory_profitability.csv`):**
  - Median sub-category Sales: `$749,237.02`; Median Margin: `13.85%`.
  - **Negative Total Profit (`1`):** `Tables` (`$757,041.92` sales, `-$64,083.39` profit, `-8.46%` margin).
  - **High Sales – Low Margin (`5`):** `Machines` (`7.56%`), `Chairs` (`9.35%`), `Storage` (`9.62%`), `Bookcases` (`11.04%`), `Phones` (`12.70%`).
- **Business Interpretation:** `Tables` actively destroys profit, while `Machines`, `Chairs`, `Storage`, and `Bookcases` convert substantial revenue into sub-12% margins.

#### Q14. Regional Profitability Anomalies
- **Calculated Results (`q14_region_profitability.csv`, `q14_country_profitability.csv`):**
  - **Regions (`13`):** No region has negative total profit, but `Southeast Asia` (`$884,423.17` sales, `2.02%` margin), `EMEA` (`$806,161.31` sales, `5.45%` margin), `South` (`8.77%`), `Oceania` (`10.92%`), and `Central` (`11.03%`) fall below the median regional margin (`11.34%`) despite above-median sales.
  - **Countries (`147`, median sales `$14,254.05`):** **`18` high-sales countries** have negative total profit, led in sales/losses by `Philippines` (`$183,420.17` sales, `-$16,128.23` profit), `Dominican Republic` (`$126,140.58`, `-$7,613.50`), `Turkey` (`$108,507.95`, `-$98,447.23`), `Honduras` (`$90,125.65`, `-$29,482.37`), `Netherlands` (`$77,514.95`, `-$41,070.07`), and `Nigeria` (`$54,350.35`, `-$80,750.72`).
- **Business Interpretation:** Country-level anomalies—not broad regional failure—explain a large share of international losses; further operational/pricing review is warranted without assuming mismanagement.

---

### Chapter 4 — Where Are the Operational Issues?

#### Q10. Shipping Mode and Dispatch Time
- **Calculated Results (`q10_shipping_mode_analysis.csv`, `q10_order_priority_analysis.csv`):**
  - Distinct transactions (`25,754`): `Standard Class` (`15,412`, `5.00` avg / `5.0` median days, `4–7` range), `Second Class` (`5,146`, `3.22` avg / `3.0` median, `2–5`), `First Class` (`3,847`, `2.19` avg / `2.0` median, `1–3`), `Same Day` (`1,349`, `0.04` avg / `0.0` median, `0–1`).
  - Order Priority: `Critical` (`1.82` avg days), `High` (`3.08`), `Medium` (`4.52`), `Low` (`6.50`).
- **Business Interpretation:** Dispatch intervals align cleanly with service tiers and priorities (`Order-to-Ship Days` measures dispatch only, not delivery time).

#### Q15. Unusual Transactions
- **Calculated Results (`q15_unusual_discount_records.csv`, `q15_unusual_shipping_cost_records.csv`, `q15_unusual_dispatch_records.csv`):**
  - **Discount (`Q1=0.0`, `Q3=0.20`, `Upper=0.50`):** `4,172` order lines exceed `0.50` (up to `0.85`).
  - **Shipping Cost (`Q1=2.61`, `Q3=24.45`, `Upper=57.21`):** `5,909` order lines exceed `$57.21` (up to `$933.57`).
  - **Dispatch Interval:** `0` transactions exceed the overall upper threshold (`8.0` days), but within `Same Day` (`Q1=0.0`, `Q3=0.0`, `Upper=0.0`), **`57` transactions** took `1` day instead of `0` days.
- **Business Interpretation:** Flagged records are preserved unchanged as audit candidates, not labeled errors or fraud.

#### Q16. Unexpected Sales and Profit Changes
- **Calculated Results (`q16_monthly_sales_profit_changes.csv`):**
  - Using `Mean ± 1.5 × Std Dev` on MoM changes: sharp sales declines occurred in `2012-01` (`-$198,145.01`), `2013-01` (`-$139,071.06`), `2013-07` (`-$166,590.66`), `2014-01` (`-$164,185.82`), and `2014-07` (`-$143,108.38`); unusual sales & profit spikes occurred in `2012-08` (`+$157,906.16` sales / `+$27,988.49` profit) and `2014-08` (`+$197,914.26` sales / `+$25,507.02` profit).
- **Business Interpretation:** Post-holiday January slowdowns and mid-year July dips vs. August surges reflect strong seasonal cycles in `APAC` and `EU`.

---

### Chapter 5 — What Should We Prepare For Next?

#### Q17. Loss-Making Transaction Prediction (Classification Readiness)
- **Calculated Results (`q17_classification_readiness.csv`, `q17_feature_leakage_audit.csv`):**
  - Total rows: `51,290`. Excluding `668` break-even (`Profit == 0`) rows yields **`50,622`** binary training rows: **`38,078` Profitable (`1`, `75.22%`)** vs. **`12,544` Loss-making (`0`, `24.78%`)** (`3.04:1` class imbalance).
  - Safe order-entry features: `Discount`, `Sales`, `Quantity`, `Category`, `Sub-Category`, `Segment`, `Market`, `Region`, `Ship Mode`, `Order Priority`, `Order Date` time features. `Profit` is strictly excluded; `Shipping Cost` and `Order-to-Ship Days` require leakage caution/ablation in Phase 5.

#### Q18. Sales Forecasting & Future Planning (Directional Outlook)
- **Calculated Results (`q18_market_sales_outlook.csv`, `q18_category_sales_outlook.csv`):**
  - Every market and category expanded from 2013 to 2014. Fastest recent growth: `EMEA` (`+47.42%`), `EU` (`+36.83%`), `APAC` (`+24.07%`), `Africa` (`+23.56%`); slowest: `LATAM` (`+16.20%`) and `US` (`+20.62%`). Across categories: `Office Supplies` (`+29.18%`), `Technology` (`+26.53%`), `Furniture` (`+23.29%`).
  - Reliable numerical forecasting in future work would require formal time-series modeling (seasonal decomposition, ARIMA/ETS) and external demand covariates.

---

## 6. Overall Business Story & Actionable Recommendations

Global Superstore **is growing profitably overall** (Sales and Profit doubled 2011–2014 at an `11.61%` aggregate margin), powered by `APAC`, `EU`, `Technology`, `Office Supplies`, and a `99.37%` repeat customer base. However, **`24.52%` of transactions lose money (`-$849.39K` drag)** due to heavy discounting (`>20%`), `Tables` (`-8.46%` margin), and specific high-loss countries (`Turkey`, `Nigeria`, `Netherlands`, `Philippines`).

**Top Recommendations:**
1. Cap or require approval for discounts above `20%`.
2. Reprice or restructure freight/procurement for `Tables` (`-$64.08K`) and `Machines` (`7.56%` margin).
3. Audit country-level discounting and shipping economics in `Southeast Asia`, `EMEA`, `Turkey`, `Nigeria`, `Netherlands`, and `Philippines`.
4. Maintain repeat-buyer retention programs (`99.97%` of sales).
5. Deploy a leakage-free XGBoost classifier in Phase 5 (`50,622` binary rows) to flag high-risk transactions prior to fulfillment.

---

## 7. Dataset Limitations & Conclusion

- No delivery date (`Ship Date` = dispatch date), no gender/payment/review columns, `80.51%` missing non-US `Postal Code`, and observational correlations do not establish causation.
- All `18` finalized business questions have been answered using verified, reproducible calculations from `Global_Superstore_Cleaned.csv`, establishing a clear analytical foundation for Phase 5.
