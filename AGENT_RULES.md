# RetailScope — Agent & Project Rules

**Project:** RetailScope — Global Retail Intelligence & Analytics  
**Tagline:** Turning Retail Data into Business Insights.  

This document defines the permanent rules, business scope, dataset constraints, finalized analytical questions, and phase boundaries for the RetailScope project.

---

## 1. Central Business Problem

**Central Business Question:**  
*"Is Global Superstore Growing Profitably, and What Should the Business Improve to Perform Better?"*

Global Superstore operates across multiple countries, markets, and regions and sells different product categories to different customer segments. Using historical transaction data, the project seeks to answer:

- Which products, customers, and markets generate the most sales?
- Whether sales growth translates into actual profitability.
- Which products or regions experience low or negative profitability?
- How discounts relate to profitability.
- How shipping modes relate to dispatch performance.
- Which business areas need improvement?
- Whether Machine Learning can help identify potentially loss-making transactions.

The project combines historical data analysis, business insights, and one primary Machine Learning classification model to support business decision-making.

---

## 2. Technology Stack Constraints

**Approved Technologies:**
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Jupyter Notebook
- Microsoft Power BI (for final interactive dashboards)

**Division of Responsibilities:**
- **Python** handles data cleaning, analysis, and Machine Learning.
- **Microsoft Power BI** handles final interactive business dashboards.

**Strict Restrictions:**
- Do **not** introduce unnecessary technologies or libraries.
- Do **not** use PySpark unless explicitly approved.

---

## 3. Dataset Information & Limitations

- **Dataset:** Global Superstore Dataset
- **Expected Raw CSV Filename:** `data/raw/Global_Superstore2.csv`
- **Expected Columns (24):**
  1. `Row ID`
  2. `Order ID`
  3. `Order Date`
  4. `Ship Date`
  5. `Ship Mode`
  6. `Customer ID`
  7. `Customer Name`
  8. `Segment`
  9. `City`
  10. `State`
  11. `Country`
  12. `Postal Code`
  13. `Market`
  14. `Region`
  15. `Product ID`
  16. `Category`
  17. `Sub-Category`
  18. `Product Name`
  19. `Sales`
  20. `Quantity`
  21. `Discount`
  22. `Profit`
  23. `Shipping Cost`
  24. `Order Priority`
- **Verification Rule:** Always verify actual dimensions, column names, and values against the CSV file rather than assuming prior expectations (previously inspected version had ~51,290 rows and 24 columns).

### Important Dataset Limitations
- No gender column.
- No payment method column.
- No customer review or feedback column.
- No actual delivery date.
- `Ship Date` represents **dispatch date**, not confirmed delivery date.
- **Never create, fabricate, or assume unavailable information.**

---

## 4. Finalized Business Questions (Q1–Q18)

All analytical work must align with these 18 finalized questions.

### Category A — Finding Patterns
- **Q1. Overall Business Growth:** Between 2011 and 2014, what trends occurred in monthly, quarterly and yearly total sales, total profit and distinct order count, and during which periods did the business experience the highest growth or decline?
- **Q2. Market and Regional Performance:** Between 2011 and 2014, which markets, regions and countries contributed the most to total sales and profit, and how did their yearly performance change?
- **Q3. Product Category Performance:** Between 2011 and 2014, which product categories and sub-categories generated the highest sales, total profit and profit margin in each year, and did the top-performing categories remain consistent?
- **Q4. Best-Selling Products:** For each year between 2011 and 2014, which five products ranked highest by sales and quantity sold, and did their rankings remain consistent?

### Category B — Categorizing Things
- **Q5. Customer Segment Classification:** Which customer segment — Consumer, Corporate or Home Office — is most valuable based on distinct orders, total sales, total profit, average order value and profit margin?
- **Q6. Product Profitability Groups:** How can product sub-categories be classified into four groups: High Sales–High Profit, High Sales–Low Profit, Low Sales–High Profit and Low Sales–Low Profit?
- **Q7. Customer Buying Behaviour:** How many customers were one-time buyers versus repeat buyers between 2011 and 2014, and how much did each group contribute to total sales and profit?
- **Q8. Order Profitability Classification:** After calculating total profit at the Order ID level, how many orders were profitable versus loss-making, and how did their distribution vary across markets, regions and customer segments?

### Category C — Discovering Connections
- **Q9. Discount vs Profitability:** What relationship existed between discount percentage and profit margin, and which discount ranges contained a higher proportion of loss-making transactions?
- **Q10. Shipping Mode and Dispatch Time:** What relationship existed between shipping modes, order priorities and order-to-ship time, and which shipping modes had comparatively longer dispatch intervals?
- **Q11. Customer Segment and Product Preference:** Did Consumer, Corporate and Home Office customers demonstrate different category and sub-category preferences, and how were these patterns associated with sales and profitability?
- **Q12. Order Size vs Profitability:** What relationship existed between order quantity, total sales and total order profit, and did larger orders consistently generate higher profit?

### Category D — Spotting Something Unusual
- **Q13. High Sales but Low or Negative Profit:** Which product sub-categories generated high sales but negative total profit or unusually low profit margins?
- **Q14. Regional Profitability Anomalies:** Which countries or regions showed negative profit or unusually low profit margins despite high sales?
- **Q15. Unusual Transactions:** Which order lines demonstrated unusually high discounts, exceptionally high shipping costs or unusually long order-to-ship intervals compared with similar transactions?
- **Q16. Unexpected Sales and Profit Changes:** Which months, years, markets or product categories experienced unexpected spikes or sharp declines in sales and profit compared with previous periods and usual trends?

### Category E — Making Predictions
- **Q17. Loss-Making Transaction Prediction:** Can a Machine Learning classification model predict whether an order line will be profitable or loss-making using available order characteristics?
- **Q18. Sales Forecasting:** Based on historical monthly sales patterns from 2011 to 2014, which markets and product categories may show higher or declining sales trends in the next planning period?

---

## 5. Critical Analytical Rules

1. The dataset is at **transaction / order-line level**.
2. **Never** confuse row count with distinct order count.
3. Always use **distinct `Order ID`** for order counts.
4. For **Q8**, aggregate `Profit` by `Order ID` before classifying orders as profitable vs. loss-making.
5. For **Q17**, clearly distinguish transaction-level (order-line) prediction from order-level profitability.
6. **Profit Margin** must be calculated as: `(Total Profit / Total Sales) * 100`.
7. **Never** claim correlation proves causation.
8. **Order-to-ship time** is `Ship Date - Order Date` (dispatch interval), **not** delivery time.
9. Preserve the original raw dataset untouched (`data/raw/`).
10. Check whether records have **zero profit** (`Profit == 0`) before deciding binary classification handling.
11. Avoid **data leakage** in the Machine Learning phase.
12. Do **not** fabricate missing data.

---

## 6. Development Rules

- Inspect the existing workspace before creating or modifying files.
- Never delete or overwrite unrelated files.
- Use meaningful filenames and organized directories.
- Write readable, reusable, and well-commented Python code.
- Validate outputs after every major operation.
- Explain technical decisions in simple, beginner-friendly language.
- Do not install packages unnecessarily.
- Do not run destructive commands.
- Do not claim a task is complete without showing verification evidence.

---

## 7. Phase Execution Restrictions

- Work strictly within the currently approved phase.
- **Never** start future phases automatically.
- Stop at the end of each phase, present verification evidence, and wait for explicit user approval before moving to the next phase.
