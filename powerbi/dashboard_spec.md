# Power BI Dashboard Specification Document
## Project: Revenue Performance Analytics & Business Intelligence

This document provides the layout and design specification for building the **Revenue Performance Analytics** Power BI dashboard. It is designed to look premium, utilizing a dark glassmorphic theme defined in `powerbi/theme.json`.

---

## 1. Data Model Relationships
In the Model view of Power BI, configure the following relationships (Star Schema). Ensure all relationships are **1-to-Many (1:*)** from dimension to fact, and cross-filter direction is set to **Single**:

* `Dim_Calendar[Calendar_Key]` (1) → `Fact_Orders[Order_Date_Key]` (*)
* `Dim_Customers[Customer_Key]` (1) → `Fact_Orders[Customer_Key]` (*)
* `Dim_Products[Product_Key]` (1) → `Fact_Orders[Product_Key]` (*)
* `Dim_Regions[Region_Key]` (1) → `Fact_Orders[Region_Key]` (*)

---

## 2. Global Layout & Theme Rules
* **Background Color:** `#0e1117` (Deep slate dark)
* **Visual Card Background:** `#1a1f29` with 20% transparency, 1px border (`#2c3545`), rounded corners (8px), and drop shadow (transparency 70%, blur 8px).
* **Typography:** `Segoe UI` for all titles and labels. Main visual titles: Bold, 12pt, white (`#ffffff`). Labels/axes: 9pt, light gray (`#b0b8c4`).
* **Interactive Navigation Header:** A horizontal banner at the top of every page containing:
  * Company logo.
  * Page title (dynamic, displaying selected year).
  * Navigation Buttons: Executive Overview, Revenue, Customer, Product, Geography, Pricing, Profitability, Executive Summary.
  * Slicers: Year (`Dim_Calendar[Year]`), Quarter (`Dim_Calendar[Quarter]`), Segment (`Dim_Customers[Segment]`), and Region (`Dim_Regions[Region]`).

---

## 3. Detailed Page Layout Specifications (8 Pages)

### Page 1: Executive Overview
* **Purpose:** High-level executive monitoring. Provides the C-suite with a snapshot of sales and profit margins, identifying areas requiring deeper inspection.
* **Layout Grid:**
  * **Top Row (KPI Cards):** 
    1. Total Revenue (`[Total Sales]`, formatted `$#,##0`)
    2. Net Profit (`[Total Profit]`, formatted `$#,##0`, color conditional: Green for positive, Red for negative)
    3. Profit Margin % (`[Profit Margin %]`, formatted `0.0%`)
    4. Total Orders (`[Total Orders]`, formatted `#,##0`)
  * **Middle Left (Decomposition Tree):** 
    * *Analyze:* `[Total Profit]`
    * *Explain By:* `Dim_Products[Category]`, `Dim_Products[Sub_Category]`, `Dim_Regions[Region]`, `Fact_Orders[Shipping_Mode]`.
    * *Business Value:* Allows executives to drill down into profit pools and instantly isolate drag factors.
  * **Middle Right (Key Influencers):**
    * *Analyze:* `[Profit Margin %]` to find what decreases the margin.
    * *Explain By:* `Fact_Orders[Discount]`, `Dim_Products[Sub_Category]`, `Dim_Regions[Region]`, `Fact_Orders[Shipping_Mode]`.
  * **Bottom Row (Summary KPI Line Trend):** Monthly Sales vs. Profit margin over time.

---

### Page 2: Revenue Performance
* **Purpose:** Focused analysis of top-line revenue trajectories, growth rates, and future pacing.
* **Layout Grid:**
  * **Left Column (Trends):** 
    * Area Chart: Chronological monthly revenue (`[Total Sales]`) with a 3-month rolling average line (`[Sales 3M Rolling Average]`).
  * **Right Top (Growth KPIs):** 
    * Table/Matrix: YoY Revenue Growth % and MoM Revenue Growth % by Category and Sub-category.
  * **Right Bottom (Forecast):** 
    * Line Chart: Actual sales (`[Total Sales]`) with Power BI's built-in 12-month exponential smoothing forecast (95% confidence interval).
    * Forecast Accuracy Card: Displays `[Forecast Accuracy %]`.

---

### Page 3: Customer Analytics
* **Purpose:** Customer behavior analysis. Examines customer value, loyalty, and segment patterns.
* **Layout Grid:**
  * **Top Left (Pareto Chart):** 
    * Bar-Line Combo: Bar showing cumulative sales per customer (`Dim_Customers[Customer_Name]`), line showing cumulative Sales Share (`[Customer Sales Share Pct]`). 
    * *Business Value:* Demonstrates if the top 20% of customers account for 80% of revenue.
  * **Top Right (Cohort Matrix):** 
    * Matrix: Customer retention rate cohorts by segment and join-year.
  * **Bottom Left (Loyalty Metrics):** 
    * KPI Cards: `[Active Customers]`, `[Repeat Customer Rate]`, and `[Average Customer Sales (CLV)]`.
  * **Bottom Right (Frequency Scatter):** 
    * Scatter: Customer Lifetime Sales (X-axis) vs. Order Count (Y-axis), bubble size by Profit.

---

### Page 4: Product Performance
* **Purpose:** In-depth product margin and inventory group review.
* **Layout Grid:**
  * **Left Column (Pareto Products):** 
    * Table: Top 10 products by sales revenue and bottom 10 products by profit loss.
  * **Right Column (Product Matrix):**
    * Matrix: Category and Sub-category in rows. Columns show: Sales, Profit, Units Sold, Profit Margin %, Average Discount.
    * *Conditional Formatting:* Apply color gradient to `Profit Margin %` (dark red to dark green).

---

### Page 5: Regional Performance
* **Purpose:** Geographic performance reporting and sales leadership review.
* **Layout Grid:**
  * **Left Side (Map Visual):** 
    * Map: Bubble size based on Sales, bubble color based on Profit Margin % (red for negative, green for positive).
  * **Right Top (Regional Manager Scorecard):** 
    * Table: Regional Manager name, Region, Total Sales, Total Profit, Profit Margin %, Average Discount.
  * **Right Bottom (Bar Chart):** 
    * Horizontal Bar: Top 10 states by sales and top 10 cities by net losses.

---

### Page 6: Pricing & Discount Analysis
* **Purpose:** Quantify the margin erosion caused by deep discounting.
* **Layout Grid:**
  * **Left Side (Erosion scatter):** 
    * Scatter plot: Transaction Sales (X-axis) vs. Profit Margin % (Y-axis), colored by Discount Band.
    * *Observation:* Shows a steep decline in margins as discount rates cross 20%.
  * **Right Top (Discount Band KPI Matrix):** 
    * Matrix: Discount Bands in rows. Columns: Sales, Net Profit, Average Discount, Profit Margin %, and Revenue Leakage %.
  * **Right Bottom (Discount Effectiveness Card):** 
    * KPI Card showing `[Discount Effectiveness]` (sales generated per dollar discounted).

---

### Page 7: Profitability Analysis
* **Purpose:** Audit profit leakage and trace operational cost-drivers.
* **Layout Grid:**
  * **Left Side (Waterfall Chart):** 
    * Waterfall Chart: Shows Gross Revenue → less COGS → less Estimated Shipping Cost → Net Profit.
  * **Right Top (Leakage Scorecard):** 
    * Table: Sub-category, Sales, Profit, Revenue Leakage %, and count of unprofitable orders.
  * **Right Bottom (Expedited Shipping Losses):** 
    * Matrix: Shipping Mode in rows, Order Priority in columns. Cell values: Profit (colored red/green).
    * *Observation:* Standard class is profitable; Same Day shipping on low-value items shows heavy losses.

---

### Page 8: Executive Summary
* **Purpose:** Direct insights text panel for C-suite action.
* **Layout Grid:**
  * **Left Side (Dynamic Summary Cards):** 
    * Small cards showing Total Revenue, Margin, Leakage %, and YoY Growth.
  * **Right Side (Strategic Panel):** 
    * Text Card with HTML layout containing structured findings using the **Observation → Evidence → Business Impact → Recommendation** framework:
      1. *Furniture Discounting:* Low margin (Furniture margin < 3% vs Technology > 15%) caused by excessive 30-40% discounting.
      2. *Expedited Logistics:* Same-day shipping on office supplies under $50 is unprofitable.
      3. *Customer Pareto:* Top 20% of customers account for 73% of sales, highlighting customer concentration risk.
      4. *Action Plan:* Cap discounts at 20% max for furniture, enforce minimum purchase limits ($75) for free expedited shipping.

---

## 4. Advanced Interactive Features to Configure
1. **Field Parameters:** Create a parameter `Product Category Selection` containing `Dim_Products[Category]` and `Dim_Products[Sub_Category]`. Bind this parameter to slicers and column charts to allow dynamic dimensional switching.
2. **Bookmarks & Navigation:**
   - Configure a "Reset Filters" bookmark linked to a button in the header.
   - Configure "Toggle Trend View" bookmark to swap between a Line Chart (Sales) and a Bar Chart (Units) on the Revenue Performance page.
3. **Drill-Through Actions:**
   - Configure a drill-through target page named "Customer Detail". On the Customer Analytics page, allow users to right-click a customer bubble/name and drill-through to see their individual order history, shipping modes, and profit contributions.
4. **Custom Tooltips:**
   - Create a hidden tooltip page. Bind it to the map visual on the Regional Performance page so hovering over a city/state displays a small mini-table showing the top 3 unprofitable sub-categories in that city.
