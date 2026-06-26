-- ==========================================
-- Schema DDL: Revenue Performance Analytics (Star Schema)
-- Database Engine: SQLite / ANSI SQL Standard
-- ==========================================

-- 1. Dimension: Dim_Customers
-- Stores unique customer profiles and segments.
CREATE TABLE Dim_Customers (
    Customer_Key INTEGER PRIMARY KEY AUTOINCREMENT,
    Customer_ID VARCHAR(15) UNIQUE NOT NULL,
    Customer_Name VARCHAR(100) NOT NULL,
    Segment VARCHAR(25) NOT NULL
);

-- 2. Dimension: Dim_Products
-- Stores product classifications and inventory groupings.
CREATE TABLE Dim_Products (
    Product_Key INTEGER PRIMARY KEY AUTOINCREMENT,
    Product_ID VARCHAR(20) NOT NULL,
    Product_Name VARCHAR(250) NOT NULL,
    Category VARCHAR(30) NOT NULL,
    Sub_Category VARCHAR(30) NOT NULL
);

-- 3. Dimension: Dim_Regions
-- Stores geographical mappings and Regional Account Managers / Sales Representatives.
CREATE TABLE Dim_Regions (
    Region_Key INTEGER PRIMARY KEY AUTOINCREMENT,
    City VARCHAR(50) NOT NULL,
    State VARCHAR(50) NOT NULL,
    Region VARCHAR(10) NOT NULL,
    Regional_Manager VARCHAR(50) NOT NULL
);

-- 4. Dimension: Dim_Calendar
-- Standard date dimension table to enable time-intelligence queries.
CREATE TABLE Dim_Calendar (
    Calendar_Key INTEGER PRIMARY KEY, -- Format: YYYYMMDD
    Date TEXT NOT NULL,               -- Format: YYYY-MM-DD
    Day INTEGER NOT NULL,             -- 1 to 31
    Month INTEGER NOT NULL,           -- 1 to 12
    Month_Name VARCHAR(15) NOT NULL,  -- January, February, etc.
    Quarter INTEGER NOT NULL,         -- 1 to 4
    Year INTEGER NOT NULL             -- 2014, 2017, etc.
);

-- 5. Fact Table: Fact_Orders
-- Stores individual line-item transactions with foreign key relationships to all dimensions.
CREATE TABLE Fact_Orders (
    Order_Line_ID INTEGER PRIMARY KEY, -- Unique row transaction ID (Row ID)
    Order_ID VARCHAR(25) NOT NULL,
    Order_Date_Key INTEGER NOT NULL,
    Customer_Key INTEGER NOT NULL,
    Product_Key INTEGER NOT NULL,
    Region_Key INTEGER NOT NULL,
    Sales DECIMAL(10,2) NOT NULL CHECK(Sales >= 0),
    Quantity INTEGER NOT NULL CHECK(Quantity > 0),
    Discount DECIMAL(4,2) NOT NULL CHECK(Discount >= 0.0 AND Discount <= 1.0),
    Profit DECIMAL(10,2) NOT NULL,
    Shipping_Mode VARCHAR(20) NOT NULL,
    Order_Priority VARCHAR(15) NOT NULL,
    FOREIGN KEY (Order_Date_Key) REFERENCES Dim_Calendar(Calendar_Key),
    FOREIGN KEY (Customer_Key) REFERENCES Dim_Customers(Customer_Key),
    FOREIGN KEY (Product_Key) REFERENCES Dim_Products(Product_Key),
    FOREIGN KEY (Region_Key) REFERENCES Dim_Regions(Region_Key)
);

-- Indexes for performance optimization on key fields
CREATE INDEX idx_fact_order_date ON Fact_Orders(Order_Date_Key);
CREATE INDEX idx_fact_customer ON Fact_Orders(Customer_Key);
CREATE INDEX idx_fact_product ON Fact_Orders(Product_Key);
CREATE INDEX idx_fact_region ON Fact_Orders(Region_Key);
CREATE INDEX idx_prod_category ON Dim_Products(Category, Sub_Category);
CREATE INDEX idx_regions_lookup ON Dim_Regions(Region, State, City);
