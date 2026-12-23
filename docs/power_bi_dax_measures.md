# RetailScope — Power BI DAX Measures Guide

All DAX measures below are written in beginner-friendly syntax using exact table and column names exported in `data/exports/power_bi/`. Every ratio uses `DIVIDE()` to avoid divide-by-zero errors, and order-line metrics are strictly separated from transaction-level metrics.

---

## 1. Core Financial & Volume Measures (`Fact_OrderLines`)

```dax
Total Sales =
SUM(Fact_OrderLines[Sales])
```
*Meaning:* Adds up `Sales` across all selected order lines.

```dax
Total Profit =
SUM(Fact_OrderLines[Profit])
```
*Meaning:* Adds up net `Profit` (including both positive and negative order lines) across all selected rows.

```dax
Total Quantity =
SUM(Fact_OrderLines[Quantity])
```
*Meaning:* Adds up total product units sold.

```dax
Order Lines =
COUNTROWS(Fact_OrderLines)
```
*Meaning:* Counts individual order-line records (`51,290` overall). Do not confuse this with distinct orders.

```dax
Profit Margin =
DIVIDE([Total Profit], [Total Sales], 0) * 100
```
*Meaning:* Computes aggregate group-level profit margin (`Total Profit / Total Sales * 100`), matching our analytical rule rather than averaging row-level percentages.

```dax
Average Discount =
AVERAGE(Fact_OrderLines[Discount])
```
*Meaning:* Calculates the average order-line discount rate (e.g., `0.1429` = `14.29%`).

---

## 2. Transaction & Customer Measures (`Fact_Transactions` & `Fact_OrderLines`)

```dax
Distinct Transactions =
COUNTROWS(Fact_Transactions)
```
*Meaning:* Counts unique transactions (`25,754` overall) using `Fact_Transactions`, where each row is one `Transaction Key` (`Order ID + Customer ID + Order Date`).

```dax
Distinct Customers =
DISTINCTCOUNT(Fact_Transactions[Customer ID])
```
*Meaning:* Counts unique `Customer ID`s (`1,590` overall) with transactions in the current filter context.

```dax
Average Order Value =
DIVIDE(SUM(Fact_Transactions[Total Sales]), [Distinct Transactions], 0)
```
*Meaning:* Calculates average sales revenue per distinct transaction (`Total Sales / Distinct Transactions`).

```dax
Average Dispatch Days =
AVERAGE(Fact_Transactions[Order-to-Ship Days])
```
*Meaning:* Calculates the average `Ship Date - Order Date` dispatch interval at the distinct transaction level (so multi-line transactions are not weighted multiple times). Remember: this measures dispatch interval, not customer delivery time.

---

## 3. Order-Line Profitability Counts (`Fact_OrderLines`)

```dax
Profitable Order Lines =
CALCULATE(
    COUNTROWS(Fact_OrderLines),
    Fact_OrderLines[Profitability] = "Profitable"
)
```
*Meaning:* Counts order lines where `Profit > 0` (`38,078` overall).

```dax
Loss-Making Order Lines =
CALCULATE(
    COUNTROWS(Fact_OrderLines),
    Fact_OrderLines[Profitability] = "Loss-making"
)
```
*Meaning:* Counts order lines where `Profit < 0` (`12,544` overall).

```dax
Break-even Order Lines =
CALCULATE(
    COUNTROWS(Fact_OrderLines),
    Fact_OrderLines[Profitability] = "Break-even"
)
```
*Meaning:* Counts order lines where `Profit == 0` (`668` overall), kept strictly separate from losses.

---

## 4. Transaction-Level Profitability Counts (`Fact_Transactions`)

```dax
Profitable Transactions =
CALCULATE(
    COUNTROWS(Fact_Transactions),
    Fact_Transactions[Transaction Profitability] = "Profitable"
)
```
*Meaning:* Counts distinct `Transaction Key`s whose combined `Total Profit > 0` (`19,277` overall).

```dax
Loss-Making Transactions =
CALCULATE(
    COUNTROWS(Fact_Transactions),
    Fact_Transactions[Transaction Profitability] = "Loss-making"
)
```
*Meaning:* Counts distinct `Transaction Key`s whose combined `Total Profit < 0` (`6,314` overall).

```dax
Break-even Transactions =
CALCULATE(
    COUNTROWS(Fact_Transactions),
    Fact_Transactions[Transaction Profitability] = "Break-even"
)
```
*Meaning:* Counts distinct `Transaction Key`s whose combined `Total Profit == 0` (`163` overall).

---

## 5. XGBoost 2014 Test Prediction Measures (`Fact_ModelPredictions_2014`)

Remember: `Fact_ModelPredictions_2014` covers **2014 binary test order lines only** (`17,307` rows, excluding break-even records). Target encoding is `0 = Loss-making` and `1 = Profitable`.

```dax
Predicted Loss-Making Lines (Default Threshold) =
CALCULATE(
    COUNTROWS(Fact_ModelPredictions_2014),
    Fact_ModelPredictions_2014[Predicted Class at Default Threshold] = 0
)
```
*Meaning:* Counts 2014 test lines flagged as Loss-making at the default `0.50` loss probability threshold (`5,257` total = `3,984` true losses + `1,273` false positives).

```dax
Predicted Loss-Making Lines (Selected Threshold) =
CALCULATE(
    COUNTROWS(Fact_ModelPredictions_2014),
    Fact_ModelPredictions_2014[Predicted Class at Selected Threshold] = 0
)
```
*Meaning:* Counts 2014 test lines flagged as Loss-making at the validation-selected `0.80` threshold (`3,786` total = `3,441` true losses + `345` false positives).

```dax
Actual Loss-Making Lines in Test Set =
CALCULATE(
    COUNTROWS(Fact_ModelPredictions_2014),
    Fact_ModelPredictions_2014[Actual Class] = 0
)
```
*Meaning:* Counts actual loss-making order lines in the 2014 test set (`4,311` rows).

```dax
Correctly Predicted Loss-Making Lines =
CALCULATE(
    COUNTROWS(Fact_ModelPredictions_2014),
    Fact_ModelPredictions_2014[Actual Class] = 0,
    Fact_ModelPredictions_2014[Predicted Class at Selected Threshold] = 0
)
```
*Meaning:* Counts true positives for the loss-making class at the selected `0.80` threshold (`3,441` rows).

```dax
Loss-Making Precision =
DIVIDE(
    [Correctly Predicted Loss-Making Lines],
    [Predicted Loss-Making Lines (Selected Threshold)],
    0
)
```
*Meaning:* Share of lines flagged as Loss-making at threshold `0.80` that were actually loss-making (`3,441 / 3,786 = 90.89%`). Format as Percentage in Power BI.

```dax
Loss-Making Recall =
DIVIDE(
    [Correctly Predicted Loss-Making Lines],
    [Actual Loss-Making Lines in Test Set],
    0
)
```
*Meaning:* Share of all actual 2014 loss-making lines successfully caught at threshold `0.80` (`3,441 / 4,311 = 79.82%`). Format as Percentage in Power BI.
