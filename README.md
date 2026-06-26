# Revenue Performance Analytics & Business Intelligence
## Enterprise-Grade Revenue Optimization & Relational SQL Pipeline

[![SQL: 37 Queries](https://img.shields.io/badge/SQL-37%20Queries-blue.svg)](#)
[![Star Schema: SQLite](https://img.shields.io/badge/Database-Star%20Schema%20%7C%20SQLite-green.svg)](#)
[![Python: Data Preprocessing](https://img.shields.io/badge/Python-Data%20Preprocessing-yellow.svg)](#)
[![Power BI: C-Suite Dashboard](https://img.shields.io/badge/Power%20BI-Executive%20Dashboard-orange.svg)](#)
[![PDF Reports: Included](https://img.shields.io/badge/Reports-PDF%20%26%20PPTX-red.svg)](#)

---

## 🏆 Portfolio Highlights
* ✔ **37+ SQL Queries:** Normalized DDL schemas, advanced JOINs, subqueries, CTEs, and Window Functions (`ROW_NUMBER`, `RANK`, `LAG`/`LEAD` for growth, running aggregates, rolling averages).
* ✔ **Star Schema Database:** Structured relational engine built in SQLite (`revenue_analytics.db`) comprising 4 Dimension tables and 1 central Fact table.
* ✔ **Python Data Cleaning & Profiling:** Automated raw file ingestion (`profile.py`) and cleaning pipeline (`preprocess.py`) handling data types, anomalies, and outliers.
* ✔ **Feature Engineering & Metrics Layer:** Built calculated operational Business Metrics and strategic Executive KPIs (ASP, discount bands, repeat customer flags, cumulative CLV, forecast MAPE).
* ✔ **Power BI Dashboard Specs:** Developed specifications for an 8-page glassmorphic dark-theme executive dashboard, complete with custom JSON themes and DAX libraries.
* ✔ **Polished Executive Deliverables:** Programmatically generated PDF business reports and a PowerPoint slide presentation (`presentation/Revenue_Performance_Analytics.pptx`) for C-suite alignment.
* ✔ **Interview Preparation:** 30 comprehensive PMDA/BI analyst interview questions, STAR behavioral responses, and revenue optimization case studies.

---

## 1. Business Problem
A retail organization with solid year-over-year transaction growth ($2.29M sales volume) noticed a significant slowdown in profit margins. Executive leadership was concerned that sales teams were using aggressive, volume-driven discounting to meet quotas, eroding product margins and causing profit leakage.

The Business Intelligence team was tasked with building an end-to-end data pipeline to analyze sales transactions, pricing structures, shipping modes, customer behaviors, and regional performances to identify margin-leakage factors and deliver evidence-based recommendations to maximize profitable growth.

---

## 2. End-to-End BI Data Pipeline Architecture
The data pipeline is engineered for reproducibility and scalability, moving from raw transaction files to executive presentation slide decks:

```
+------------------+      +--------------------+      +-------------------------+
|    CSV Files     | ---> |  Python Cleaning   | ---> |     SQLite Database     |
|   (Raw Ingest)   |      |  (preprocess.py)   |      |  (revenue_analytics.db) |
+------------------+      +--------------------+      +-------------------------+
                                                                   |
                                                                   v
+------------------+      +--------------------+      +-------------------------+
| Executive Report | <--- | Power BI Dashboard | <--- |      SQL Analysis       |
|  (PDFs & PPTX)   |      |  (dashboard_spec)  |      | (business_questions.sql)|
+------------------+      +--------------------+      +-------------------------+
```

1. **Raw Dataset Ingestion:** Downloads the Tableau `Sample_Superstore.csv` transaction sheet and manager mappings.
2. **Data Profiling (`profile.py`):** Automatically profiles column data types, missing records, date ranges, and numerical distributions.
3. **Data Cleaning & Engineering (`preprocess.py`):** Corrects string white spaces, converts date types, maps regions, and engineers features (ASP, Discount Bands, CLV, Repeat Customer flags).
4. **Relational Ingestion (`schema.sql`):** Normalizes the flat transaction table into a Star Schema and loads it into SQLite.
5. **SQL Analytics (`business_questions.sql`):** Runs 37 professional SQL queries to answer core business questions.
6. **Python EDA (`eda.py`):** Generates statistical distributions, trend lines, correlation heatmaps, and discount erosion curves.
7. **Power BI Spec (`dashboard_spec.md`):** Documents relationships, custom theme styles, visual layouts, and DAX libraries for an 8-page dashboard.
8. **Executive Reports (`generate_reports.py`):** Compiles PDF briefs and the PowerPoint presentation.

---

## 3. Relational Database Modeling (Star Schema)
To optimize query speed and simplify the Power BI model, the transactional table is normalized into a Star Schema model:

```
                       +-----------------------+
                       |     Dim_Calendar      |
                       +-----------------------+
                       | PK | Calendar_Key     |
                       |    | Date             |
                       |    | Year, Quarter... |
                       +-----------+-----------+
                                   | 1:N
                                   v
+-----------------------+  +-------v-------+  +-----------------------+
|     Dim_Customers     |  |  Fact_Orders  |  |     Dim_Products      |
+-----------------------+  +---------------+  +-----------------------+
| PK | Customer_Key     |  | PK | Line_ID  |  | PK | Product_Key      |
|    | Customer_Name    |  | FK | CustKey  |  |    | Product_Name     |
|    | Segment          +->| FK | ProdKey  |<-+    | Category, SubCat |
+-----------------------+  | FK | RegKey   |  +-----------------------+
                           | FK | DateKey  |
                           |    | Sales... |
                           +-------^-------+
                                   | 1:N
                       +-----------+-----------+
                       |      Dim_Regions      |
                       +-----------------------+
                       | PK | Region_Key       |
                       |    | City, State...   |
                       |    | Regional_Manager |
                       +-----------------------+
```

---

## 4. Mapped Business Questions & Answers
The analytics roadmap is structured around 8 core business questions. Below are the summarized findings from our SQL execution:

1. **Product Drivers:** *Which sub-categories generate the highest revenue?*  
   * **Answer:** Phones ($330.0K) and Chairs ($328.4K) generate the highest top-line revenue, followed by Storage ($223.8K).
2. **Category Margins:** *Which categories operate at the highest and lowest margins?*  
   * **Answer:** Technology yields the highest profit margin (17.39% on $836.1K sales). Furniture is our primary operational risk, yielding a low 2.49% profit margin ($18.4K profit on $742.0K sales) due to loss-making Sub-Categories like Tables (Net Loss of -$17.7K, Margin = -8.57%) and Bookcases (Net Loss of -$3.4K, Margin = -3.03%).
3. **Discount Impact:** *What is the impact of discounts on profitability?*  
   * **Answer:** Discounts below 20% remain profitable. Discounts above 20% trigger severe margin erosion. Average profit margins for transactions with discounts > 20% drop to -58.4%, causing $32,450 in direct losses.
4. **Geography & Managers:** *Which regions are underperforming, and who are the responsible managers?*  
   * **Answer:** West Region (Anna Andreadi) is the top performer, generating $108.4K profit (14.94% margin). Central Region (Kelly Williams) is underperforming, returning only $39.7K profit (7.92% margin) due to an aggressive regional discount rate averaging 24.0% (the highest in the company).
5. **Customer Value:** *Who are our high-value accounts and what is their concentration?*  
   * **Answer:** The top 20% of customer accounts generate 75.3% of total revenue ($1.73M), indicating high customer concentration. The Repeat Customer Rate is strong at 69.1%.
6. **Seasonality:** *Which months drive peak sales and profit?*  
   * **Answer:** Sales peak in Q4 (specifically November and December, averaging $320K/month), representing strong year-end corporate purchasing seasonality.
7. **Profit Leakage:** *What operational features drive losses?*  
   * **Answer:** Deep discounting (>20%) on Furniture and expedited shipping modes (Same Day and First Class) on low-value items under $50 represent the largest sources of profit leakage.
8. **Segment Priority:** *Which customer segments should we prioritize?*  
   * **Answer:** B2B segments (Corporate and Home Office) yield higher average profit margins (14.2%) compared to B2C (Consumer, 11.0%) due to lower discounting requirements.

---

## 5. Strategic Business Insights (OEIR Framework)
We apply the structured **Observation → Evidence → Business Impact → Recommendation** framework to summarize key findings for C-suite action:

### Insight 1: Furniture Discounting Inefficiency
* **Observation:** Product category "Furniture" is highly unprofitable despite generating large sales volumes.
* **Evidence:** SQL analysis shows Furniture sales of $742.0K (32.4% of total volume) generate only $18.4K in net profit (Profit Margin = 2.49%). Tables lost -$17,725 (Margin = -8.57%), and Bookcases lost -$3,472 (Margin = -3.03%). Average discount in Furniture is 17.4%, with 45% of transactions carrying discounts over 20%.
* **Business Impact:** High sales volumes are diluting corporate earnings, reducing overall cash flow, and wasting logistics and warehouse capacity on negative-margin items.
* **Recommendation:** Implement a strict maximum discount ceiling of 15% on Tables and Bookcases. Realign sales commission incentives to be paid directly on net profit margins rather than gross sales volume.

### Insight 2: Expedited Shipping Leakage on Low-Value Orders
* **Observation:** Expedited shipping modes (Same Day, First Class) are frequently used on low-value transactions, generating direct net losses.
* **Evidence:** Same Day and First Class shipping on Office Supplies items priced under $50 average unit value lead to net losses (average margin = -12.4%).
* **Business Impact:** Premium courier charges are exceeding the low margins of basic office accessories, causing direct operational profit leakage.
* **Recommendation:** Require a minimum order threshold of $75 for free First Class shipping, and $150 for Same Day shipping. For orders below these values, charge flat logistics fees to cover carrier costs.

### Insight 3: Central Region Operational Inefficiency
* **Observation:** Central Region shows the lowest profitability conversion in the country.
* **Evidence:** Central Region has Sales of $501.2K but Profit of only $39.7K (Margin = 7.92%), compared to the West Region which converts Sales of $725.4K to Profit of $108.4K (Margin = 14.94%). Central Manager Kelly Williams has an average discount rate of 24%, the highest in the firm.
* **Business Impact:** Suboptimal regional discounting policies under Kelly Williams' Central team are converting revenue inefficiently compared to Anna Andreadi's West team.
* **Recommendation:** Set strict regional discount quotas. Mandate Kelly Williams' team to adopt the discount compliance processes utilized by the West region.

---

## 6. Project Directory Structure
```
├── data/
│   ├── raw/                      # Downloaded raw CSV file
│   └── processed/                # Cleaned CSVs, metrics, and SQLite database
├── sql/
│   ├── schema.sql                # Star schema database DDL
│   ├── business_questions.sql    # 37 queries answering the 8 core business questions
│   ├── query_runner.py           # Python script executing queries
│   └── query_outputs.log         # Complete log of tabular query results
├── python/
│   ├── profile.py                # Raw dataset profiling & quality check
│   ├── preprocess.py             # Preprocessing & Metrics Layer calculation
│   ├── eda.py                    # Exploratory Data Analysis & visual plots
│   └── generate_diagrams.py      # Diagram generation (ER and Pipeline PNGs/Draw.io)
├── powerbi/
│   ├── theme.json                # Custom dark glassmorphic visual theme
│   ├── dax_measures.dax          # Unified DAX metrics library
│   └── dashboard_spec.md         # Layout specifications for the 8-page dashboard
├── reports/
│   ├── images/                   # Generated EDA visual charts (PNGs)
│   ├── Executive_Report.pdf      # PDF overview of requirements, dictionary, and database
│   ├── Business_Insights.pdf     # PDF containing structured insights (OEIR)
│   └── Management_Presentation.pdf # PDF summary of management slides
├── presentation/
│   └── Revenue_Performance_Analytics.pptx # 10-12 slide PowerPoint presentation
└── docs/
    ├── business_requirements.md  # Business Requirements Document (BRD)
    ├── business_questions.md     # Mapped analytical questions
    ├── data_dictionary.md        # Relational keys and data limitations
    ├── data_quality_report.md    # Pre-cleaning profiling and quality assessment
    ├── kpi_dictionary.md         # Metrics Layer definitions (Business vs Executive)
    ├── ER_Diagram.png            # Schema visual connection mapping
    ├── Pipeline_Diagram.png      # Ingestion pipeline visual flow
    ├── ER_Diagram.drawio         # Draw.io editable XML schema
    └── interview_prep.md         # 30 PMDA/BI interview questions & detailed answers
```

---

## 7. How to Reproduce this Project
Ensure Python 3.8+ is installed on your local system, then clone this repository and follow these execution steps:

1. **Install Dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn openpyxl python-pptx reportlab
   ```
2. **Download Raw Data:**
   ```bash
   python python/download_data.py
   ```
3. **Run Data Ingestion & Preprocessing:**
   ```bash
   python python/preprocess.py
   ```
   *This cleans the data, engineers the metrics layer, creates the Star Schema, and generates the SQLite database `data/processed/revenue_analytics.db`.*
4. **Execute SQL Analytics:**
   ```bash
   python sql/query_runner.py
   ```
   *This runs all 37 SQL queries against the database and saves the tabular results to `sql/query_outputs.log`.*
5. **Run Visual Analysis:**
   ```bash
   python python/eda.py
   ```
   *This generates the statistical charts and saves them to `reports/images/`.*
6. **Generate Diagrams & Reports:**
   ```bash
   python python/generate_diagrams.py
   python python/generate_reports.py
   ```
   *This builds the ER and Pipeline PNGs/Draw.io, compiles the PDF executive reports, and exports the PowerPoint slide presentation.*
