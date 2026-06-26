# Data Quality Report
## Project: Revenue Performance Analytics & Business Intelligence

**Author:** Senior Business Intelligence Analyst  
**Date:** June 26, 2026  
**Dataset:** Tableau Sample Superstore (Orders Sheet)  
**Total Records:** 9,994 rows  
**Total Fields:** 21 columns  

---

## 1. Column Profiling Overview
The raw dataset was profiled programmatically to examine data types, null frequencies, and unique value cardinalities:

| Field Name | Raw Data Type | Non-Null Count | Null % | Unique Values | Role / Semantic Meaning |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Row ID** | `int64` | 9,994 | 0.0% | 9,994 | Row index (Primary Key candidates: None, internal index) |
| **Order ID** | `object` (string) | 9,994 | 0.0% | 5,009 | Transaction order identifier (can have duplicate rows for multi-product orders) |
| **Order Date** | `object` (string) | 9,994 | 0.0% | 1,237 | Transaction date (requires conversion to Datetime) |
| **Ship Date** | `object` (string) | 9,994 | 0.0% | 1,334 | Shipping date (requires conversion to Datetime) |
| **Ship Mode** | `object` (string) | 9,994 | 0.0% | 4 | Shipping method (Standard Class, Second Class, First Class, Same Day) |
| **Customer ID** | `object` (string) | 9,994 | 0.0% | 793 | Unique customer identifier |
| **Customer Name**| `object` (string) | 9,994 | 0.0% | 793 | Customer name |
| **Segment** | `object` (string) | 9,994 | 0.0% | 3 | Customer market segment (Consumer, Corporate, Home Office) |
| **Country** | `object` (string) | 9,994 | 0.0% | 1 | Country of sale (Constant: United States) |
| **City** | `object` (string) | 9,994 | 0.0% | 531 | Transaction city |
| **State** | `object` (string) | 9,994 | 0.0% | 49 | Transaction state |
| **Postal Code** | `int64` | 9,994 | 0.0% | 631 | Zip code (should be stored as string to avoid leading zero loss) |
| **Region** | `object` (string) | 9,994 | 0.0% | 4 | Geographic region (West, East, Central, South) |
| **Product ID** | `object` (string) | 9,994 | 0.0% | 1,862 | Product identifier |
| **Category** | `object` (string) | 9,994 | 0.0% | 3 | High-level product category (Furniture, Office Supplies, Technology) |
| **Sub-Category** | `object` (string) | 9,994 | 0.0% | 17 | Product sub-category |
| **Product Name** | `object` (string) | 9,994 | 0.0% | 1,850 | Detailed name of the product |
| **Sales** | `float64` | 9,994 | 0.0% | 5,825 | Gross revenue before discounts |
| **Quantity** | `int64` | 9,994 | 0.0% | 14 | Quantity of items purchased |
| **Discount** | `float64` | 9,994 | 0.0% | 12 | Discount percentage applied (0.00 to 0.80) |
| **Profit** | `float64` | 9,994 | 0.0% | 7,287 | Net profit or loss (negative values allowed) |

---

## 2. Key Findings & Data Quality Issues

### 2.1. Missing & Duplicate Values
* **Null Check:** Excellent. There are 0 missing values across all columns. No imputation or null-replacement is needed.
* **Duplicate Rows:** There are 0 duplicate rows in the dataset. Every record represents a unique item in an order.

### 2.2. Date Integrity Check
* **Format:** Order Date and Ship Date are read as strings. They must be parsed into proper date format.
* **Date Bounds:** 
  * `Order Date` ranges from **January 3, 2014** to **December 30, 2017**.
  * `Ship Date` ranges from **January 7, 2014** to **January 5, 2018**.
* **Sequence Validation:** In all records, `Ship Date >= Order Date`. There are no negative shipping durations.

### 2.3. Transactional Integrity Anomaly (Profitability Issue)
* **Negative Profit (Losses):** 1,871 transactions (18.72% of the dataset) have negative profits. The losses range from **-$0.01** to **-$6,599.98**.
* **Zero Profit:** 65 transactions have exactly $0.00 profit.
* *Business Insight:* The fact that nearly 19% of all line-item transactions result in a loss directly points to a significant business issue (likely deep discounting or high shipping costs relative to sales).

### 2.4. Statistical Outliers
We calculated outliers using the IQR (Interquartile Range) method ($Q1 - 1.5 \times IQR$ to $Q3 + 1.5 \times IQR$):
* **Sales Outliers:** 1,167 records (11.68%) exceed $498.93. The maximum sales value is $22,638.48. These represent high-value enterprise sales.
* **Profit Outliers:** 1,881 records (18.82%) fall outside the standard range of [-$39.72, $70.82]. This indicates highly profitable (up to $8,399.98) or highly unprofitable (down to -$6,599.98) transactions.
* **Discount Outliers:** 856 records (8.57%) exceed a 50% discount rate. The maximum discount is 80%.

---

## 3. Data Cleaning & Engineering Requirements
Based on this assessment, the preprocessing script (`preprocess.py`) will execute the following corrections and feature additions:
1. **Type Conversions:** Convert `Order Date` and `Ship Date` to DateTime. Convert `Postal Code` and `Row ID` to String types.
2. **Geographic Standardization:** Drop `Country` as it is constant (USA) to keep dimensions lean. Map a new "Sales Representative" to each Region:
   - *West:* Anna Andreadi
   - *East:* Chuck Magee
   - *Central:* Kelly Williams
   - *South:* Cassandra Brandow
3. **Outlier Treatment:** Do not delete outliers in Sales or Profit, as high-value orders and losses represent real revenue behavior which is critical for profitability analysis. However, create categorical brackets (e.g., Discount Bands) to group these behaviors.
4. **Metrics Layer Engineering:** Add calculated business metrics and executive KPIs to facilitate reporting:
   - *ASP* (Average Selling Price) = `Sales` / `Quantity`
   - *Profit Margin %* = `Profit` / `Sales`
   - *Discount Band* (No Discount, Low: 1-20%, Medium: 21-40%, High: >40%)
   - *Customer Lifetime Revenue* (Cumulative sales grouped by `Customer ID`)
   - *Repeat Customer* flag (based on order count > 1)
