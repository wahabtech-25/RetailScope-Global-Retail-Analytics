# RetailScope — Power BI Dashboard Structure Plan (Phase 7 Blueprint)

**Purpose:** Recommended 6-page executive dashboard layout for Microsoft Power BI Desktop. Actual `.pbix` creation and visual building belong to Phase 7.

---

## Global Design Guidelines
- **Consistent Slicers:** Place `DIM_Date[Year]`, `DIM_Geography[Market]`, and `DIM_Customer[Segment]` slicers consistently at the top or left panel of Pages 1–5.
- **Clear Granularity Labels:** Label every KPI card clearly as **Order Lines** (`Fact_OrderLines`) or **Transactions** (`Fact_Transactions`) so numbers are never confused.
- **Color Convention:** Use consistent colors—Navy/Blue for Sales, Green/Teal for Profitable, Crimson/Red for Loss-making, and Neutral Gray for Break-even.

---

## PAGE 1 — Executive Overview
*Answers: Is Global Superstore growing profitably overall?*
- **KPI Cards:** `Total Sales` (`$12.64M`), `Total Profit` (`$1.47M`), `Profit Margin` (`11.61%`), `Distinct Transactions` (`25,754`), `Distinct Customers` (`1,590`).
- **Visuals:**
  - Yearly Sales & Profit clustered bar/line chart (`DIM_Date[Year]`).
  - Monthly Sales & Profit trend line (`DIM_Date[Year-Month]`) showing Q4 seasonality.
  - Transaction Profitability donut/bar breakdown (`Profitable Transactions` `19,277`, `Loss-Making Transactions` `6,314`, `Break-even Transactions` `163`).

## PAGE 2 — Product Intelligence
*Answers: Which categories, sub-categories, and products drive revenue vs. losses?*
- **KPI Cards:** `Total Sales`, `Total Profit`, `Profit Margin`, `Total Quantity`, `Order Lines`.
- **Visuals:**
  - Category Sales vs. Profit clustered bar chart (`DIM_Product[Category]`).
  - Sub-Category Profit & Profit Margin horizontal bar chart highlighting `Tables` (`-$64.08K`, `-8.46%`) and `Copiers` (`$258.57K`, `17.13%`).
  - Sub-Category Sales vs. Profit scatter quadrant (showing the 4 Q6 profitability groups).
  - Top 10 `Product Group`s by Sales and Top 10 by Quantity tables.

## PAGE 3 — Customer Intelligence
*Answers: Which customer segments and buying patterns drive the business?*
- **KPI Cards:** `Distinct Customers`, `Distinct Transactions`, `Average Order Value`, `Profit Margin`.
- **Visuals:**
  - Segment comparison table/cards (`Consumer`, `Corporate`, `Home Office`: Sales, Profit, `Distinct Transactions`, `Average Order Value`, `Profit Margin`).
  - Repeat vs. One-time Buyer contribution summary (`1,580` repeat buyers = `99.97%` of sales vs. `10` one-time buyers).
  - Segment × Category Sales Share matrix (`DIM_Customer[Segment]` × `DIM_Product[Category]`).

## PAGE 4 — Regional Intelligence
*Answers: Which markets, regions, and countries perform strongly or show margin anomalies?*
- **KPI Cards:** `Total Sales`, `Total Profit`, `Profit Margin`, `Loss-Making Transactions`.
- **Visuals:**
  - Market-level Sales, Profit, and `Profit Margin` comparison (`APAC`, `EU`, `US`, `LATAM`, `EMEA`, `Africa`, `Canada`).
  - Region-level Profit Margin bar chart highlighting `Southeast Asia` (`2.02%`) and `EMEA` (`5.45%`).
  - Top/Bottom Countries table (`DIM_Geography[Country]`) highlighting high-sales, negative-profit anomalies (`Philippines`, `Turkey`, `Nigeria`, `Netherlands`).

## PAGE 5 — Discount and Shipping Analysis
*Answers: How do discount tiers relate to losses, and how do shipping modes relate to dispatch timing?*
- **KPI Cards:** `Average Discount` (`14.29%`), `Average Dispatch Days` (`3.97` days), `Loss-Making Order Lines` (`12,544`).
- **Visuals:**
  - Discount Range vs. Profit and `Profit Margin` combo chart (showing the sharp turn to negative margins above `20%` discount).
  - `Order Lines` vs. `Loss-Making Order Lines` across discount ranges.
  - Shipping Mode transaction counts and `Average Dispatch Days` (`Fact_Transactions[Ship Mode]` — explicitly labeled as *Order-to-Ship Dispatch Interval, not delivery time*).
  - `Order Priority` vs. `Average Dispatch Days` table.

## PAGE 6 — XGBoost Risk Insights (2014 Test Set Only)
*Answers: How effectively did XGBoost identify 2014 loss-making order lines?*
- **Header Banner:** Clearly states scope = *2014 Test Population Only (`17,307` binary order lines; `668` break-even rows excluded).*
- **KPI Cards (from `Fact_ModelPerformance` & `Fact_ModelPredictions_2014`):** `ROC-AUC` (`0.9792`), `PR-AUC` (`0.9438`), `Loss-Making Precision` (`90.89%` at `0.80`), `Loss-Making Recall` (`79.82%` at `0.80`), `Actual Loss-Making Lines in Test Set` (`4,311`), `Predicted Loss-Making Lines (Selected Threshold)` (`3,786`).
- **Visuals:**
  - Default (`0.50`) vs. Selected (`0.80`) threshold performance comparison table (`Fact_ModelPerformance`).
  - Actual vs. Predicted Loss-Making Lines breakdown (`3,441` TP, `870` FN, `345` FP, `12,651` TN at threshold `0.80`).
  - Predicted Loss Probability histogram/distribution across `Fact_ModelPredictions_2014`.
  - Top 15 XGBoost Gain Feature Importances chart (imported from `reports/tables/phase5/feature_importance.csv` or embedded visual note).
