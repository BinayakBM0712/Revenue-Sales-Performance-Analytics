-- =====================================================================
-- SQL Analytics Codebase: Revenue & Profitability Performance
-- Database: SQLite / ANSI SQL Standard
-- Mapped to business questions and metrics layer
-- =====================================================================

-- =====================================================================
-- CATEGORY 1: BASELINE CORPORATE PERFORMANCE METRICS
-- =====================================================================

-- Query 1: Overall Corporate Revenue, Net Profit, and Profit Margin %
-- Business Interpretation: Understand overall health of the business to set a benchmark.
SELECT 
    ROUND(SUM(Sales), 2) AS Total_Revenue,
    ROUND(SUM(Profit), 2) AS Net_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct,
    SUM(Quantity) AS Total_Units_Sold,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM Fact_Orders;

-- Query 2: Performance by Customer Market Segment
-- Business Interpretation: Identify which segment converts sales volume to profit most efficiently.
SELECT 
    c.Segment,
    ROUND(SUM(f.Sales), 2) AS Segment_Revenue,
    ROUND(SUM(f.Profit), 2) AS Segment_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct,
    SUM(f.Quantity) AS Units_Sold
FROM Fact_Orders f
JOIN Dim_Customers c ON f.Customer_Key = c.Customer_Key
GROUP BY c.Segment
ORDER BY Segment_Profit DESC;

-- Query 3: Shipping Mode Profitability Analysis
-- Business Interpretation: Evaluate if expedited shipping options (Same Day, First Class) are eroding profits.
SELECT 
    Shipping_Mode,
    COUNT(Order_ID) AS Total_Shipments,
    ROUND(SUM(Sales), 2) AS Shipping_Revenue,
    ROUND(SUM(Profit), 2) AS Shipping_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders
GROUP BY Shipping_Mode
ORDER BY Profit_Margin_Pct DESC;

-- Query 4: Order Priority Cost and Profit Analysis
-- Business Interpretation: Assess how shipping priority levels relate to overall profitability.
SELECT 
    Order_Priority,
    COUNT(Order_Line_ID) AS Line_Items,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders
GROUP BY Order_Priority
ORDER BY Total_Profit DESC;


-- =====================================================================
-- CATEGORY 2: PRODUCT CATEGORY & SUBCATEGORY PROFITABILITY
-- =====================================================================

-- Query 5: Product Category Margin Breakdown
-- Business Interpretation: Isolate major product categories to find where margins are lagging.
SELECT 
    p.Category,
    ROUND(SUM(f.Sales), 2) AS Category_Sales,
    ROUND(SUM(f.Profit), 2) AS Category_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct,
    SUM(f.Quantity) AS Quantity_Sold
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Category
ORDER BY Category_Sales DESC;

-- Query 6: Product Sub-Category Profitability Rankings
-- Business Interpretation: Detailed view to identify sub-categories driving high revenue but low or negative margins.
SELECT 
    p.Sub_Category,
    ROUND(SUM(f.Sales), 2) AS SubCategory_Sales,
    ROUND(SUM(f.Profit), 2) AS SubCategory_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct,
    SUM(f.Quantity) AS Quantity_Sold
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Sub_Category
ORDER BY SubCategory_Profit DESC;

-- Query 7: Identifying Unprofitable Sub-Categories (Margin < 5%)
-- Business Interpretation: Highlight product groups that are operational risks due to poor margin conversion.
SELECT 
    p.Sub_Category,
    ROUND(SUM(f.Sales), 2) AS Sales,
    ROUND(SUM(f.Profit), 2) AS Net_Loss,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Sub_Category
HAVING Profit_Margin_Pct < 5.0
ORDER BY Profit_Margin_Pct ASC;

-- Query 8: Top 10 Most Profitable Individual Products
-- Business Interpretation: List products driving bottom-line profits to focus marketing efforts on high-margin winners.
SELECT 
    p.Product_ID,
    p.Product_Name,
    p.Category,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Product_ID, p.Product_Name, p.Category
ORDER BY Total_Profit DESC
LIMIT 10;

-- Query 9: Bottom 10 Profit-Draining Products (Top Loss-Makers)
-- Business Interpretation: Highlight individual SKUs destroying capital, requiring pricing or vendor changes.
SELECT 
    p.Product_ID,
    p.Product_Name,
    p.Category,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Loss,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Product_ID, p.Product_Name, p.Category
ORDER BY Total_Loss ASC
LIMIT 10;


-- =====================================================================
-- CATEGORY 3: PRICING AND DISCOUNT IMPACT ANALYSIS
-- =====================================================================

-- Query 10: Performance Across Engineered Discount Bands
-- Business Interpretation: Quantify how increasing discount levels directly correlates with margin erosion.
WITH Discount_Bands AS (
    SELECT 
        Sales,
        Profit,
        CASE 
            WHEN Discount = 0.0 THEN 'No Discount (0%)'
            WHEN Discount <= 0.20 THEN 'Low (1-20%)'
            WHEN Discount <= 0.40 THEN 'Medium (21-40%)'
            ELSE 'High (>40%)'
        END AS Discount_Band
    FROM Fact_Orders
)
SELECT 
    Discount_Band,
    COUNT(*) AS Transaction_Count,
    ROUND(SUM(Sales), 2) AS Band_Sales,
    ROUND(SUM(Profit), 2) AS Band_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Discount_Bands
GROUP BY Discount_Band
ORDER BY Band_Profit DESC;

-- Query 11: Deep Discount Margin Erosion threshold (Average profit margin by discount steps)
-- Business Interpretation: Pinpoint the exact discount rate where transactions flip from profitable to unprofitable.
SELECT 
    Discount,
    COUNT(*) AS Transactions,
    ROUND(SUM(Sales), 2) AS Sales,
    ROUND(SUM(Profit), 2) AS Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders
GROUP BY Discount
ORDER BY Discount ASC;

-- Query 12: Revenue Leakage from Deep Discounting (>40% discount)
-- Business Interpretation: Aggregate the total revenue and profit lost due to steep pricing promotions.
SELECT 
    COUNT(*) AS Leakage_Transactions,
    ROUND(SUM(Sales), 2) AS Leaked_Sales,
    ROUND(SUM(Profit), 2) AS Direct_Net_Loss,
    ROUND(AVG(Discount) * 100, 2) AS Avg_Discount_Pct
FROM Fact_Orders
WHERE Discount > 0.40;

-- Query 13: Average Selling Price (ASP) vs. Unit Cost by Category
-- Business Interpretation: Identify categories with narrow margin buffers (low average pricing power).
SELECT 
    p.Category,
    ROUND(SUM(f.Sales) / SUM(f.Quantity), 2) AS Avg_Selling_Price,
    ROUND((SUM(f.Sales) - SUM(f.Profit)) / SUM(f.Quantity), 2) AS Avg_Estimated_Unit_Cost,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
GROUP BY p.Category;


-- =====================================================================
-- CATEGORY 4: GEOGRAPHICAL AND REPRESENTATIVE PERFORMANCE
-- =====================================================================

-- Query 14: Regional Revenue and Profit Performance
-- Business Interpretation: Gauge territorial success and efficiency.
SELECT 
    r.Region,
    ROUND(SUM(f.Sales), 2) AS Regional_Sales,
    ROUND(SUM(f.Profit), 2) AS Regional_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct,
    COUNT(DISTINCT f.Order_ID) AS Unique_Orders
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
GROUP BY r.Region
ORDER BY Regional_Profit DESC;

-- Query 15: Regional Manager (Salesperson) Performance Scorecard
-- Business Interpretation: Rank Regional Managers by net margin contribution to align executive incentives.
SELECT 
    r.Regional_Manager,
    r.Region,
    ROUND(SUM(f.Sales), 2) AS Total_Sales,
    ROUND(SUM(f.Profit), 2) AS Total_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Margin_Converted_Pct,
    ROUND(AVG(f.Discount) * 100, 2) AS Avg_Discount_Given_Pct
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
GROUP BY r.Regional_Manager, r.Region
ORDER BY Total_Profit DESC;

-- Query 16: Top 10 Most Profitable States
-- Business Interpretation: Identify core regional strongholds.
SELECT 
    r.State,
    ROUND(SUM(f.Sales), 2) AS Sales,
    ROUND(SUM(f.Profit), 2) AS Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
GROUP BY r.State
ORDER BY Profit DESC
LIMIT 10;

-- Query 17: Bottom 10 Profit-Draining States (Loss-Makers)
-- Business Interpretation: Identify geographical regions draining corporate margin.
SELECT 
    r.State,
    ROUND(SUM(f.Sales), 2) AS Sales,
    ROUND(SUM(f.Profit), 2) AS Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
GROUP BY r.State
ORDER BY Profit ASC
LIMIT 10;

-- Query 18: Top 15 Profit-Draining Cities
-- Business Interpretation: Pinpoint local urban centers with high shipping costs or local pricing failures.
SELECT 
    r.City,
    r.State,
    ROUND(SUM(f.Sales), 2) AS Sales,
    ROUND(SUM(f.Profit), 2) AS Losses,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
GROUP BY r.City, r.State
ORDER BY Losses ASC
LIMIT 15;


-- =====================================================================
-- CATEGORY 5: CUSTOMER BEHAVIOR AND RETENTION ANALYTICS
-- =====================================================================

-- Query 19: Top 10 Highest-Value Customers (Lifetime Revenue)
-- Business Interpretation: Identify accounts generating the highest volume for VIP campaigns.
SELECT 
    c.Customer_ID,
    c.Customer_Name,
    c.Segment,
    ROUND(SUM(f.Sales), 2) AS Lifetime_Sales,
    ROUND(SUM(f.Profit), 2) AS Lifetime_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Customers c ON f.Customer_Key = c.Customer_Key
GROUP BY c.Customer_ID, c.Customer_Name, c.Segment
ORDER BY Lifetime_Sales DESC
LIMIT 10;

-- Query 20: Top 10 Most Profitable Customers (Lifetime Profit)
-- Business Interpretation: Identify key accounts generating real economic profit (loyalty targets).
SELECT 
    c.Customer_ID,
    c.Customer_Name,
    c.Segment,
    ROUND(SUM(f.Sales), 2) AS Lifetime_Sales,
    ROUND(SUM(f.Profit), 2) AS Lifetime_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Customers c ON f.Customer_Key = c.Customer_Key
GROUP BY c.Customer_ID, c.Customer_Name, c.Segment
ORDER BY Lifetime_Profit DESC
LIMIT 10;

-- Query 21: Customer Concentration (Pareto Check - Sales driven by top 20% customers)
-- Business Interpretation: Quantify corporate reliance on a small base of premium buyers.
WITH Customer_Sales AS (
    SELECT 
        Customer_Key,
        SUM(Sales) AS Cust_Sales
    FROM Fact_Orders
    GROUP BY Customer_Key
),
Customer_Ranked AS (
    SELECT 
        Customer_Key,
        Cust_Sales,
        ROW_NUMBER() OVER (ORDER BY Cust_Sales DESC) AS Cust_Rank,
        (SELECT COUNT(*) FROM Customer_Sales) AS Total_Customers
    FROM Customer_Sales
)
SELECT 
    SUM(CASE WHEN Cust_Rank <= CAST(Total_Customers * 0.20 AS INT) THEN Cust_Sales ELSE 0 END) AS Top_20pct_Cust_Sales,
    SUM(Cust_Sales) AS Total_Sales,
    ROUND((SUM(CASE WHEN Cust_Rank <= CAST(Total_Customers * 0.20 AS INT) THEN Cust_Sales ELSE 0 END) / SUM(Cust_Sales)) * 100, 2) AS Pareto_Contribution_Pct
FROM Customer_Ranked;

-- Query 22: Repeat Purchase Ratio
-- Business Interpretation: Check what proportion of transactions come from returning buyers (operational stability).
SELECT 
    COUNT(DISTINCT CASE WHEN f.Is_Repeat = 1 THEN f.Customer_Key END) AS Repeat_Customers,
    COUNT(DISTINCT f.Customer_Key) AS Total_Customers,
    ROUND((CAST(COUNT(DISTINCT CASE WHEN f.Is_Repeat = 1 THEN f.Customer_Key END) AS FLOAT) / COUNT(DISTINCT f.Customer_Key)) * 100, 2) AS Repeat_Customer_Rate
FROM (
    SELECT 
        Customer_Key,
        COUNT(DISTINCT Order_ID) AS Order_Count,
        CASE WHEN COUNT(DISTINCT Order_ID) > 1 THEN 1 ELSE 0 END AS Is_Repeat
    FROM Fact_Orders
    GROUP BY Customer_Key
) f;

-- Query 23: Annual Customer Cohort Retention (2015 to 2016 Cohort check)
-- Business Interpretation: Measure cohort retention rates to assess long-term customer franchise health.
WITH Active_2015 AS (
    SELECT DISTINCT Customer_Key 
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    WHERE d.Year = 2015
),
Active_2016 AS (
    SELECT DISTINCT Customer_Key 
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    WHERE d.Year = 2016
)
SELECT 
    (SELECT COUNT(*) FROM Active_2015) AS Customers_Active_2015,
    COUNT(a16.Customer_Key) AS Retained_Customers_2016,
    ROUND((CAST(COUNT(a16.Customer_Key) AS FLOAT) / (SELECT COUNT(*) FROM Active_2015)) * 100, 2) AS Cohort_Retention_Rate_Pct
FROM Active_2015 a15
LEFT JOIN Active_2016 a16 ON a15.Customer_Key = a16.Customer_Key;


-- =====================================================================
-- CATEGORY 6: TIME-SERIES AND GROWTH TRENDS
-- =====================================================================

-- Query 24: Monthly Sales and Profit Progression (Time-Series)
-- Business Interpretation: Chart overall corporate growth over time to detect anomalies or baseline shifts.
SELECT 
    d.Year,
    d.Month,
    d.Month_Name,
    ROUND(SUM(f.Sales), 2) AS Monthly_Revenue,
    ROUND(SUM(f.Profit), 2) AS Monthly_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
GROUP BY d.Year, d.Month, d.Month_Name
ORDER BY d.Year, d.Month;

-- Query 25: Quarterly Performance Analysis (QoQ Analysis)
-- Business Interpretation: Track quarterly progress to report to executive board.
SELECT 
    d.Year,
    d.Quarter,
    ROUND(SUM(f.Sales), 2) AS Quarterly_Revenue,
    ROUND(SUM(f.Profit), 2) AS Quarterly_Profit,
    ROUND((SUM(f.Profit) / SUM(f.Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders f
JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
GROUP BY d.Year, d.Quarter
ORDER BY d.Year, d.Quarter;

-- Query 26: Year-over-Year (YoY) Sales and Profit Growth
-- Business Interpretation: Measure top-line and bottom-line scaling speeds.
WITH Annual_KPIs AS (
    SELECT 
        d.Year,
        SUM(f.Sales) AS Revenue,
        SUM(f.Profit) AS Profit
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    GROUP BY d.Year
)
SELECT 
    curr.Year,
    ROUND(curr.Revenue, 2) AS Revenue,
    ROUND(curr.Profit, 2) AS Profit,
    ROUND(((curr.Revenue - prev.Revenue) / prev.Revenue) * 100, 2) AS Sales_YoY_Growth_Pct,
    ROUND(((curr.Profit - prev.Profit) / prev.Profit) * 100, 2) AS Profit_YoY_Growth_Pct
FROM Annual_KPIs curr
LEFT JOIN Annual_KPIs prev ON curr.Year = prev.Year + 1
ORDER BY curr.Year;


-- =====================================================================
-- CATEGORY 7: ADVANCED WINDOW FUNCTIONS & CTES (METRICS LAYER INTERVIEW WINNERS)
-- =====================================================================

-- Query 27: Running Total of Revenue and Profit (Cumulative)
-- Business Interpretation: Observe real-time pacing of revenue accumulation across years.
SELECT 
    d.Date,
    ROUND(SUM(f.Sales), 2) AS Daily_Sales,
    ROUND(SUM(SUM(f.Sales)) OVER (ORDER BY d.Date), 2) AS Cumulative_Sales,
    ROUND(SUM(f.Profit), 2) AS Daily_Profit,
    ROUND(SUM(SUM(f.Profit)) OVER (ORDER BY d.Date), 2) AS Cumulative_Profit
FROM Fact_Orders f
JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
GROUP BY d.Date
ORDER BY d.Date
LIMIT 100;

-- Query 28: 3-Month Rolling Average Revenue Trend
-- Business Interpretation: Smooth seasonal fluctuations to check underlying revenue trajectory.
WITH Monthly_Revenue AS (
    SELECT 
        d.Year,
        d.Month,
        SUM(f.Sales) AS Monthly_Sales
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    GROUP BY d.Year, d.Month
)
SELECT 
    Year,
    Month,
    ROUND(Monthly_Sales, 2) AS Monthly_Sales,
    ROUND(AVG(Monthly_Sales) OVER (
        ORDER BY Year, Month 
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS Rolling_3Month_Avg_Sales
FROM Monthly_Revenue
ORDER BY Year, Month;

-- Query 29: Product Sales Rankings within Product Category (using DENSE_RANK)
-- Business Interpretation: Identify the top 3 selling products per category (helps in shelf and stock allocation).
WITH Ranked_Products AS (
    SELECT 
        p.Category,
        p.Product_Name,
        ROUND(SUM(f.Sales), 2) AS Total_Sales,
        DENSE_RANK() OVER (PARTITION BY p.Category ORDER BY SUM(f.Sales) DESC) AS Sales_Rank
    FROM Fact_Orders f
    JOIN Dim_Products p ON f.Product_Key = p.Product_Key
    GROUP BY p.Category, p.Product_Name
)
SELECT * 
FROM Ranked_Products 
WHERE Sales_Rank <= 3;

-- Query 30: Product Sub-Category Revenue Contribution % of parent Category
-- Business Interpretation: Analyze sub-category share of wallet inside categories.
WITH Subcategory_Sales AS (
    SELECT 
        p.Category,
        p.Sub_Category,
        SUM(f.Sales) AS Sub_Sales
    FROM Fact_Orders f
    JOIN Dim_Products p ON f.Product_Key = p.Product_Key
    GROUP BY p.Category, p.Sub_Category
)
SELECT 
    Category,
    Sub_Category,
    ROUND(Sub_Sales, 2) AS SubCategory_Sales,
    ROUND(SUM(Sub_Sales) OVER (PARTITION BY Category), 2) AS Parent_Category_Sales,
    ROUND((Sub_Sales / SUM(Sub_Sales) OVER (PARTITION BY Category)) * 100, 2) AS Contribution_Pct
FROM Subcategory_Sales
ORDER BY Category, Contribution_Pct DESC;

-- Query 31: Customer Segment Sales Contribution % of each Region
-- Business Interpretation: Determine if certain regions depend excessively on consumer vs corporate client profiles.
WITH Segment_Region_Sales AS (
    SELECT 
        r.Region,
        c.Segment,
        SUM(f.Sales) AS Sales
    FROM Fact_Orders f
    JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
    JOIN Dim_Customers c ON f.Customer_Key = c.Customer_Key
    GROUP BY r.Region, c.Segment
)
SELECT 
    Region,
    Segment,
    ROUND(Sales, 2) AS Segment_Sales,
    ROUND(SUM(Sales) OVER (PARTITION BY Region), 2) AS Total_Regional_Sales,
    ROUND((Sales / SUM(Sales) OVER (PARTITION BY Region)) * 100, 2) AS Contribution_Pct
FROM Segment_Region_Sales
ORDER BY Region, Contribution_Pct DESC;

-- Query 32: Month-over-Month (MoM) Revenue Growth Rate (using LAG)
-- Business Interpretation: Detect immediate short-term sales contraction or deceleration.
WITH Monthly_KPIs AS (
    SELECT 
        d.Year,
        d.Month,
        d.Month_Name,
        SUM(f.Sales) AS Sales
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    GROUP BY d.Year, d.Month, d.Month_Name
)
SELECT 
    Year,
    Month_Name,
    ROUND(Sales, 2) AS Revenue,
    ROUND(LAG(Sales, 1) OVER (ORDER BY Year, Month), 2) AS Prev_Month_Revenue,
    ROUND(((Sales - LAG(Sales, 1) OVER (ORDER BY Year, Month)) / LAG(Sales, 1) OVER (ORDER BY Year, Month)) * 100, 2) AS MoM_Growth_Pct
FROM Monthly_KPIs
ORDER BY Year, Month;

-- Query 33: Month-over-Month (MoM) Net Profit Growth Rate (using LAG)
-- Business Interpretation: Analyze profit fluctuations to check if cost increases precede sales dips.
WITH Monthly_KPIs AS (
    SELECT 
        d.Year,
        d.Month,
        d.Month_Name,
        SUM(f.Profit) AS Profit
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
    GROUP BY d.Year, d.Month, d.Month_Name
)
SELECT 
    Year,
    Month_Name,
    ROUND(Profit, 2) AS Net_Profit,
    ROUND(LAG(Profit, 1) OVER (ORDER BY Year, Month), 2) AS Prev_Month_Profit,
    ROUND(((Profit - LAG(Profit, 1) OVER (ORDER BY Year, Month)) / ABS(LAG(Profit, 1) OVER (ORDER BY Year, Month))) * 100, 2) AS MoM_Profit_Growth_Pct
FROM Monthly_KPIs
ORDER BY Year, Month;

-- Query 34: Customer Purchase Intervals (Average days between successive orders per customer using LEAD)
-- Business Interpretation: Check order cycle length to coordinate re-marketing cycles.
WITH Customer_Orders AS (
    SELECT DISTINCT
        Customer_Key,
        Order_ID,
        Date(d.Date) AS Order_Date
    FROM Fact_Orders f
    JOIN Dim_Calendar d ON f.Order_Date_Key = d.Calendar_Key
),
Next_Orders AS (
    SELECT 
        Customer_Key,
        Order_ID,
        Order_Date,
        LEAD(Order_Date, 1) OVER (PARTITION BY Customer_Key ORDER BY Order_Date) AS Next_Order_Date
    FROM Customer_Orders
),
Order_Gaps AS (
    SELECT 
        Customer_Key,
        (JulianDay(Next_Order_Date) - JulianDay(Order_Date)) AS Days_Between
    FROM Next_Orders
    WHERE Next_Order_Date IS NOT NULL
)
SELECT 
    c.Segment,
    ROUND(AVG(g.Days_Between), 1) AS Avg_Days_Between_Orders,
    COUNT(g.Days_Between) AS Total_Reorders_Analyzed
FROM Order_Gaps g
JOIN Dim_Customers c ON g.Customer_Key = c.Customer_Key
GROUP BY c.Segment;

-- Query 35: Revenue Leakage: Unprofitable Transactions Breakdown by Region and Product Category
-- Business Interpretation: Identify the intersection of geography and inventory where cost containment failed.
SELECT 
    r.Region,
    p.Category,
    COUNT(*) AS Loss_Transactions,
    ROUND(SUM(f.Sales), 2) AS Revenue_at_Loss,
    ROUND(SUM(f.Profit), 2) AS Net_Loss_Value,
    ROUND(AVG(f.Discount) * 100, 2) AS Avg_Discount_Applied_Pct
FROM Fact_Orders f
JOIN Dim_Regions r ON f.Region_Key = r.Region_Key
JOIN Dim_Products p ON f.Product_Key = p.Product_Key
WHERE f.Profit < 0
GROUP BY r.Region, p.Category
ORDER BY Net_Loss_Value ASC;

-- Query 36: Deep Discounting Leakage (Impact of Discounts > 50%)
-- Business Interpretation: Audit sales team behaviors. Check how discounting beyond 50% impacts margin.
SELECT 
    Discount * 100 AS Discount_Percent,
    COUNT(*) AS Transactions,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Net_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders
WHERE Discount >= 0.50
GROUP BY Discount
ORDER BY Discount DESC;

-- Query 37: High shipping priority expedited leakage
-- Business Interpretation: Isolate Same-Day and First-Class shipping on low-value items where costs caused losses.
SELECT 
    Shipping_Mode,
    Order_Priority,
    COUNT(*) AS Ship_Count,
    ROUND(SUM(Sales), 2) AS Sales,
    ROUND(SUM(Profit), 2) AS Net_Profit_Loss,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Pct
FROM Fact_Orders
WHERE Profit < 0 AND Shipping_Mode IN ('Same Day', 'First Class')
GROUP BY Shipping_Mode, Order_Priority
ORDER BY Net_Profit_Loss ASC;
