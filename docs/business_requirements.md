# Business Requirements Document (BRD)
## Project: Revenue Performance Analytics & Business Intelligence
**Author:** Senior Business Intelligence Analyst  
**Version:** 1.0  
**Target Roles:** Data Analyst, Business Intelligence Analyst, Revenue Analyst, Performance Management & Data Analysis (PMDA)

---

## 1. Business Background & Problem Statement
Our retail company has achieved year-over-year increases in sales transaction volumes. However, during the same period, revenue growth has slowed significantly and overall profit margins have contracted. 

Executive leadership is concerned that the sales team's focus on volume-driven discounting is eroding product margins and driving profit leakage across customer segments and regions. The Business Intelligence (BI) team has been tasked with analyzing historical sales transactions, pricing structures, discount distributions, customer behaviors, and regional operational performance to identify root causes and deliver evidence-based recommendations.

---

## 2. Business Objectives
- **Identify Profitability Drivers:** Determine the exact factors leading to revenue slowing despite increasing transaction volumes (e.g., specific sub-categories, deep discounting, unprofitable shipping modes, or low-margin regions).
- **Optimize Pricing & Discounts:** Identify the threshold where discounting shifts from driving incremental volume to eroding margin, and recommend optimal discount ranges.
- **Segment Customer Value:** Segment customers by value contribution to isolate high-value/repeat customer behaviors and highlight margin-leakage areas.
- **Provide Actionable Executive Insights:** Deliver a unified relational database, structured BI dashboard, and polished management reports to guide the leadership team in executing strategic adjustments.

---

## 3. Key Stakeholders
- **Chief Executive Officer (CEO):** Requires high-level visibility into corporate performance, overall margin trends, and strategic direction.
- **Chief Financial Officer (CFO):** Focuses on margin leakage, cost optimization (shipping), profitability, and discount effectiveness.
- **VP of Sales:** Needs regional, salesperson, and product-specific performance metrics to realign sales quotas and sales incentives.
- **VP of Marketing:** Wants customer segmentation insights (RFM) to drive highly targeted and profitable acquisition and retention campaigns.
- **Operations & Logistics Manager:** Focuses on shipping efficiency, delivery modes, and regional logistical performance.

---

## 4. Success Criteria
The project will be deemed successful when the final deliverables enable stakeholders to:
1. **Reduce Profit Leakage:** Pinpoint products or regions operating with negative or near-zero profit margins.
2. **Optimize Discounting Policies:** Establish clear discount thresholds by product sub-category.
3. **Enhance Customer Profitability:** Segment and target customer clusters to improve average order value (AOV) by 5-10% without increasing discounting.
4. **Deploy Enterprise BI Pipeline:** Complete a scalable, self-contained relational database, documented SQL analysis, interactive Power BI dashboard, and polished slide decks.

---

## 5. Scope
### In Scope:
- Ingesting, profiling, cleaning, and modeling historical transaction data (Tableau Sample Superstore).
- Engineering a robust **Metrics Layer** classifying standard Business Metrics and Executive KPIs.
- Creating a normalized **Star Schema** database in SQLite.
- Writing **35+ SQL queries** covering operational, transactional, and advanced trend analyses.
- Performing Python-based **Exploratory Data Analysis (EDA)** with statistical visual charts.
- Designing an **8-page executive Power BI dashboard** specification.
- Delivering polished PDF reports and a PowerPoint slide presentation for management.

### Out of Scope:
- Direct CRM database integration or real-time streaming data pipelines (batch-mode historical analysis is sufficient).
- Automated price execution or dynamic pricing algorithms (recommendations will be static and strategic).

---

## 6. Assumptions & Risks
### Assumptions:
- Historical transactions contain accurate representations of cost, selling price, discounts, and margins.
- A regional manager can be mapped to each region as a "Sales Representative/Account Manager" for salesperson performance analysis.
- The business continues under standard retail operating models (no sudden structural shifts in supply chains).

### Risks & Mitigations:
- **Risk:** Missing values or invalid data points (e.g., negative profit, extreme discounts) may distort pricing metrics.
- **Mitigation:** Execute a detailed pre-cleaning profiling phase (`profile.py`) to systematically identify and handle data anomalies (e.g., capping outliers, validating dates, treating null values) before analysis.
- **Risk:** Standard Power BI models can become sluggish when handling complex DAX logic over large datasets.
- **Mitigation:** Perform the heavy calculations and schema modeling at the database layer (SQLite DDL and pre-aggregated views) to keep the Power BI model lean.

---

## 7. BI Analyst Methodology & Approach
A professional BI Analyst approaches this project through the following multi-phased pipeline to ensure clean execution and data reliability:

```
+-----------------------------------------------------------+
|      Phase 1: Business Requirements & Questions Mapping   |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 2: Data Engineering & Quality Assessment       |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 3: Relational Data Modeling Star Schema        |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 4: SQLite Database Ingestion                   |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 5: SQL Analytics & Business Logic Validation   |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 6: Python EDA & Visual Insights                |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 7: Power BI Modeling & DAX Formulation         |
+----------------------------+------------------------------+
                             |
                             v
+----------------------------+------------------------------+
|      Phase 8: Executive Reporting & PPTX Presentation     |
+-----------------------------------------------------------+
```

1. **Requirements Gathering:** Map business needs directly to 8 specific analytical questions.
2. **Data Profiling (Quality Assessment):** Inspect raw data to establish data types, check null frequencies, evaluate date boundaries, and detect statistical outliers.
3. **Data Cleaning & Feature Engineering:** Correct structural errors, handle nulls/duplicates, and construct the Metrics Layer (pre-calculating margins, customer status, ASP, and discount bands).
4. **Relational Modeling (Star Schema):** Standardize the database by separating entity domains into clean dimensions and facts to optimize query speed and model maintenance.
5. **SQL and Visual Analytics:** Execute core analytics using SQL (for data extraction, growth calculations, and structural queries) and Python/Power BI (for trends, maps, and predictive modeling).
6. **Executive Communication:** Distill analytical findings into polished, executive-level reports and presentations using the **Observation-Evidence-Impact-Recommendation** framework.
