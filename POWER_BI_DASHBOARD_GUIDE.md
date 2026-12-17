# Power BI Dashboard Guide

## Load
Import `ecommerce_sales_dataset.xlsx`, using the `Orders` sheet for the main report.

## Core DAX measures
```DAX
Total Revenue = SUM(Orders[Revenue])
Total Profit = SUM(Orders[Profit])
Total Orders = DISTINCTCOUNT(Orders[Order_ID])
Total Customers = DISTINCTCOUNT(Orders[Customer_ID])
Average Order Value = DIVIDE([Total Revenue], [Total Orders])
Profit Margin % = DIVIDE([Total Profit], [Total Revenue])
Repeat Orders = CALCULATE([Total Orders], Orders[Customer_Type] = "Repeat")
Repeat Order % = DIVIDE([Repeat Orders], [Total Orders])
```

## Page 1 — Executive Overview
KPI cards: Revenue, Profit, Orders, Customers, AOV, Profit Margin.
Charts: Monthly Revenue Trend, Revenue by Category, Revenue by Region.
Slicers: Year, Quarter, Region, Category.

## Page 2 — Customer Analysis
Charts: New vs Repeat Orders, Revenue by Activity Segment, Top 10 Customers, Orders per Customer.
Slicers: Region, Customer Type, Activity Segment.

## Page 3 — Product & Revenue
Charts: Top 10 Products by Revenue, Top 10 by Profit, Category Revenue vs Profit, Revenue by Region.

## Page 4 — Trends & Recommendations
Charts: Monthly Revenue and Profit, Monthly Orders, Category trend.
Add a text panel with Finding → Evidence → Possible Reason → Recommended Action.

## Design
Use a clean light background, navy headings, blue/purple accents, consistent KPI cards, and limited visuals per page.
