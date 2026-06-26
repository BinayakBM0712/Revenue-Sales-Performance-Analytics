# Core Business Questions
## Project: Revenue Performance Analytics & Business Intelligence

To resolve our revenue slowdown and margin contraction problem, we must structure our analysis around 8 key business questions. These questions map directly to specific SQL queries, Python EDA visualizations, and Power BI dashboard pages.

---

### Question 1: Product Revenue Drivers
* **Question:** Which products and sub-categories generate the highest revenue, and how does this correlate with their sales volume?
* **Business Purpose:** Understand where our top-line revenue is coming from and identify if volume is concentrated in low-value items.
* **Target Visual/Query:** SQL Query for top products, Sub-Category Matrix on the Product Performance dashboard page.

---

### Question 2: Category Profitability & Margins
* **Question:** Which categories and products have the highest and lowest profit margins, and where are we operating at a loss?
* **Business Purpose:** Identify products that are high-revenue but low-margin (or negative-margin) which dilute the company's overall profitability.
* **Target Visual/Query:** Category Margin Breakdown, Profit Margin by Category query, Profitability Analysis page.

---

### Question 3: Impact of Discounts on Profitability
* **Question:** What is the impact of discounts on profitability, and at what threshold does discounting lead to margin erosion and revenue leakage?
* **Business Purpose:** Verify the hypothesis that excessive discounting is destroying margins, and define optimal discount bands.
* **Target Visual/Query:** Scatter plot of Discount vs. Profit Margin %, Discount Band Performance query, Pricing & Discount Analysis page.

---

### Question 4: Underperforming Regions & States
* **Question:** Which regions and states are underperforming in terms of revenue growth and profitability, and who are the responsible Sales Representatives/Managers?
* **Business Purpose:** Pinpoint geographic areas that require management intervention, quota realignment, or logistical changes.
* **Target Visual/Query:** Regional Profitability Map, Regional growth rates query, Regional Performance page.

---

### Question 5: Customer Lifetime Value (CLV) & Retention
* **Question:** Who are our highest-value and repeat customers, and what is their contribution to total revenue and profit?
* **Business Purpose:** Shift focus from transactional volume to customer lifetime value. Determine if we are retaining our most profitable customers.
* **Target Visual/Query:** Customer Contribution (Pareto 80/20) query, Repeat Customer analysis, Customer Analytics page.

---

### Question 6: Seasonality & Monthly Growth Trends
* **Question:** Which months, quarters, and seasons drive the most revenue and profit, and what is the month-over-month (MoM) growth rate?
* **Business Purpose:** Identify seasonal peaks and troughs to optimize inventory planning, marketing spend, and cash flow management.
* **Target Visual/Query:** MoM and QoQ Growth rates query, Time intelligence charts, Revenue Performance page.

---

### Question 7: Primary Drivers of Profit Leakage
* **Question:** What drives profit leakage across dimensions like Shipping Mode, Order Priority, and Product Sub-categories?
* **Business Purpose:** Isolate logistical or operational cost-drivers (like high expedited shipping costs on low-value items) that are quietly draining profits.
* **Target Visual/Query:** Shipping Mode Profitability, Order Priority Leakage query, Decomposition Tree on Executive Overview.

---

### Question 8: Strategic Customer Segmentation & Prioritization
* **Question:** Which customer segments (Corporate, Consumer, Home Office) should we prioritize to optimize revenue-to-profit conversion?
* **Business Purpose:** Align sales and marketing incentives to focus on segments with the highest net margin conversion rather than raw volume.
* **Target Visual/Query:** Segment Margin Contribution query, Segment performance breakdown, Executive Summary page.
