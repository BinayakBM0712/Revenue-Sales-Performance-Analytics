import os
import pandas as pd
import numpy as np
import sqlite3

def run_data_pipeline():
    raw_path = os.path.join("data", "raw", "Sample_Superstore.csv")
    processed_dir = os.path.join("data", "processed")
    os.makedirs(processed_dir, exist_ok=True)
    db_path = os.path.join(processed_dir, "revenue_analytics.db")
    
    print(f"Loading data from {raw_path}...")
    try:
        df = pd.read_csv(raw_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(raw_path, encoding='windows-1252')
    
    # --- STEP 1: DATA CLEANING ---
    print("\n--- Step 1: Data Cleaning ---")
    
    # Strip spaces from column names and string columns
    df.columns = [col.strip().replace(" ", "_").replace("-", "_") for col in df.columns]
    
    # Strip spaces from string fields
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
        
    # Convert dates to DateTime
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['Ship_Date'] = pd.to_datetime(df['Ship_Date'])
    
    # Validate date logical order (Ship Date must be >= Order Date)
    date_anomaly = df[df['Ship_Date'] < df['Order_Date']]
    if not date_anomaly.empty:
        print(f"Found {len(date_anomaly)} date anomalies! Adjusting ship date to order date.")
        df.loc[df['Ship_Date'] < df['Order_Date'], 'Ship_Date'] = df['Order_Date']
    else:
        print("Date logical validation: PASSED.")
        
    # Ensure postal code is clean string with leading zeros
    df['Postal_Code'] = df['Postal_Code'].fillna(0).astype(float).astype(int).astype(str).str.zfill(5)
    
    # Deduplicate raw data
    initial_rows = len(df)
    df = df.drop_duplicates()
    final_rows = len(df)
    print(f"Deduplication: Removed {initial_rows - final_rows} rows. Current Row Count: {final_rows}")

    # Map Ship Mode to Order Priority (required field)
    priority_map = {
        'Same Day': 'Critical',
        'First Class': 'High',
        'Second Class': 'Medium',
        'Standard Class': 'Low'
    }
    df['Order_Priority'] = df['Ship_Mode'].map(priority_map)
    print("Order_Priority engineered from Ship_Mode mapping: PASSED.")

    # --- STEP 2: FEATURE ENGINEERING (METRICS LAYER) ---
    print("\n--- Step 2: Feature Engineering (Metrics Layer) ---")
    
    # ASP (Average Selling Price)
    df['ASP'] = df['Sales'] / df['Quantity']
    
    # Profit Margin %
    df['Profit_Margin_Pct'] = np.where(df['Sales'] > 0, df['Profit'] / df['Sales'], 0.0)
    
    # Discount Band
    def get_discount_band(disc):
        if disc == 0.0:
            return 'No Discount'
        elif disc <= 0.20:
            return 'Low (1-20%)'
        elif disc <= 0.40:
            return 'Medium (21-40%)'
        else:
            return 'High (>40%)'
    df['Discount_Band'] = df['Discount'].apply(get_discount_band)
    
    # Date Parts
    df['Order_Year'] = df['Order_Date'].dt.year
    df['Order_Quarter'] = df['Order_Date'].dt.quarter
    df['Order_Month'] = df['Order_Date'].dt.month
    df['Order_Month_Name'] = df['Order_Date'].dt.strftime('%B')
    
    # Shipping duration in days
    df['Ship_Days'] = (df['Ship_Date'] - df['Order_Date']).dt.days
    
    # Customer Level Running Metrics
    # Sort by Customer ID and Order Date to compute correct running totals and repeat status
    df = df.sort_values(by=['Customer_ID', 'Order_Date']).reset_index(drop=True)
    
    # Repeat Customer: customer order sequence number
    customer_orders = df.groupby(['Customer_ID', 'Order_ID'])['Order_Date'].first().reset_index()
    customer_orders = customer_orders.sort_values(by=['Customer_ID', 'Order_Date'])
    customer_orders['Order_Seq'] = customer_orders.groupby('Customer_ID').cumcount() + 1
    
    df = df.merge(customer_orders[['Customer_ID', 'Order_ID', 'Order_Seq']], on=['Customer_ID', 'Order_ID'], how='left')
    df['Is_Repeat_Customer'] = np.where(df['Order_Seq'] > 1, 1, 0)
    
    # Customer Lifetime Revenue (Cumulative sales per customer up to that transaction)
    df['Customer_Lifetime_Revenue'] = df.groupby('Customer_ID')['Sales'].cumsum()
    
    # Order Frequency (Total orders per customer)
    freq_map = df.groupby('Customer_ID')['Order_ID'].nunique().to_dict()
    df['Order_Frequency'] = df['Customer_ID'].map(freq_map)
    
    # Revenue Category (Transaction classification)
    df['Revenue_Category'] = pd.cut(
        df['Sales'], 
        bins=[-np.inf, 100, 1000, np.inf], 
        labels=['Low (<$100)', 'Medium ($100-$1000)', 'High (>$1000)']
    ).astype(str)
    
    print("Metrics Layer features created successfully.")
    
    # --- STEP 3: DIMENSIONAL MODELING (STAR SCHEMA) ---
    print("\n--- Step 3: Dimensional Modeling (Star Schema) ---")
    
    # 1. Dim_Customers
    dim_customers = df[['Customer_ID', 'Customer_Name', 'Segment']].drop_duplicates(subset=['Customer_ID']).copy()
    dim_customers = dim_customers.sort_values(by='Customer_ID').reset_index(drop=True)
    dim_customers.insert(0, 'Customer_Key', dim_customers.index + 1)
    
    # 2. Dim_Products
    # Group by Product ID and take the first product name/category to ensure unique Product ID
    dim_products = df.groupby('Product_ID').first().reset_index()[['Product_ID', 'Product_Name', 'Category', 'Sub_Category']]
    dim_products = dim_products.sort_values(by='Product_ID').reset_index(drop=True)
    dim_products.insert(0, 'Product_Key', dim_products.index + 1)
    
    # 3. Dim_Regions
    # Regional manager mapping
    manager_map = {
        'West': 'Anna Andreadi',
        'East': 'Chuck Magee',
        'Central': 'Kelly Williams',
        'South': 'Cassandra Brandow'
    }
    dim_regions = df[['City', 'State', 'Region']].drop_duplicates().copy()
    dim_regions['Regional_Manager'] = dim_regions['Region'].map(manager_map)
    dim_regions = dim_regions.sort_values(by=['Region', 'State', 'City']).reset_index(drop=True)
    dim_regions.insert(0, 'Region_Key', dim_regions.index + 1)
    
    # 4. Dim_Calendar
    min_date = df['Order_Date'].min()
    max_date = df['Order_Date'].max()
    all_dates = pd.date_range(start=min_date, end=max_date)
    dim_calendar = pd.DataFrame({'Date': all_dates})
    dim_calendar['Calendar_Key'] = dim_calendar['Date'].dt.strftime('%Y%m%d').astype(int)
    dim_calendar['Day'] = dim_calendar['Date'].dt.day
    dim_calendar['Month'] = dim_calendar['Date'].dt.month
    dim_calendar['Month_Name'] = dim_calendar['Date'].dt.strftime('%B')
    dim_calendar['Quarter'] = dim_calendar['Date'].dt.quarter
    dim_calendar['Year'] = dim_calendar['Date'].dt.year
    # Convert Date column to string YYYY-MM-DD for SQLite storage
    dim_calendar['Date'] = dim_calendar['Date'].dt.strftime('%Y-%m-%d')
    
    # Re-map Fact Table Keys
    fact_orders_temp = df.copy()
    
    fact_orders_temp = fact_orders_temp.merge(dim_customers[['Customer_Key', 'Customer_ID']], on='Customer_ID', how='left')
    fact_orders_temp = fact_orders_temp.merge(dim_products[['Product_Key', 'Product_ID']], on='Product_ID', how='left')
    fact_orders_temp = fact_orders_temp.merge(dim_regions[['Region_Key', 'City', 'State', 'Region']], on=['City', 'State', 'Region'], how='left')
    
    fact_orders_temp['Order_Date_Key'] = fact_orders_temp['Order_Date'].dt.strftime('%Y%m%d').astype(int)
    
    # Select Fact Columns
    fact_orders = fact_orders_temp[[
        'Row_ID', 'Order_ID', 'Order_Date_Key', 'Customer_Key', 'Product_Key', 'Region_Key',
        'Sales', 'Quantity', 'Discount', 'Profit', 'Ship_Mode', 'Order_Priority'
    ]].copy()
    fact_orders.columns = [
        'Order_Line_ID', 'Order_ID', 'Order_Date_Key', 'Customer_Key', 'Product_Key', 'Region_Key',
        'Sales', 'Quantity', 'Discount', 'Profit', 'Shipping_Mode', 'Order_Priority'
    ]
    fact_orders = fact_orders.sort_values(by='Order_Line_ID').reset_index(drop=True)
    
    print(f"Dimension Customers: {len(dim_customers)} rows")
    print(f"Dimension Products: {len(dim_products)} rows")
    print(f"Dimension Regions: {len(dim_regions)} rows")
    print(f"Dimension Calendar: {len(dim_calendar)} rows")
    print(f"Fact Orders: {len(fact_orders)} rows")
    
    # --- STEP 4: SQLITE DATABASE LOAD ---
    print("\n--- Step 4: Loading SQLite Database ---")
    if os.path.exists(db_path):
        os.remove(db_path) # reset DB
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables DDL
    print("Creating tables...")
    cursor.execute("""
        CREATE TABLE Dim_Customers (
            Customer_Key INTEGER PRIMARY KEY,
            Customer_ID VARCHAR(15) UNIQUE,
            Customer_Name VARCHAR(100),
            Segment VARCHAR(25)
        );
    """)
    
    cursor.execute("""
        CREATE TABLE Dim_Products (
            Product_Key INTEGER PRIMARY KEY,
            Product_ID VARCHAR(20),
            Product_Name VARCHAR(250),
            Category VARCHAR(30),
            Sub_Category VARCHAR(30)
        );
    """)
    
    cursor.execute("""
        CREATE TABLE Dim_Regions (
            Region_Key INTEGER PRIMARY KEY,
            City VARCHAR(50),
            State VARCHAR(50),
            Region VARCHAR(10),
            Regional_Manager VARCHAR(50)
        );
    """)
    
    cursor.execute("""
        CREATE TABLE Dim_Calendar (
            Calendar_Key INTEGER PRIMARY KEY,
            Date TEXT,
            Day INTEGER,
            Month INTEGER,
            Month_Name VARCHAR(15),
            Quarter INTEGER,
            Year INTEGER
        );
    """)
    
    cursor.execute("""
        CREATE TABLE Fact_Orders (
            Order_Line_ID INTEGER PRIMARY KEY,
            Order_ID VARCHAR(25),
            Order_Date_Key INTEGER,
            Customer_Key INTEGER,
            Product_Key INTEGER,
            Region_Key INTEGER,
            Sales DECIMAL(10,2),
            Quantity INTEGER,
            Discount DECIMAL(4,2),
            Profit DECIMAL(10,2),
            Shipping_Mode VARCHAR(20),
            Order_Priority VARCHAR(15),
            FOREIGN KEY (Order_Date_Key) REFERENCES Dim_Calendar(Calendar_Key),
            FOREIGN KEY (Customer_Key) REFERENCES Dim_Customers(Customer_Key),
            FOREIGN KEY (Product_Key) REFERENCES Dim_Products(Product_Key),
            FOREIGN KEY (Region_Key) REFERENCES Dim_Regions(Region_Key)
        );
    """)
    
    # Load into tables
    print("Loading data...")
    dim_customers.to_sql('Dim_Customers', conn, if_exists='append', index=False)
    dim_products.to_sql('Dim_Products', conn, if_exists='append', index=False)
    dim_regions.to_sql('Dim_Regions', conn, if_exists='append', index=False)
    dim_calendar.to_sql('Dim_Calendar', conn, if_exists='append', index=False)
    fact_orders.to_sql('Fact_Orders', conn, if_exists='append', index=False)
    
    conn.commit()
    
    # Verify counts
    print("\nVerification counts in SQLite:")
    for table in ['Dim_Customers', 'Dim_Products', 'Dim_Regions', 'Dim_Calendar', 'Fact_Orders']:
        count = cursor.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"  Table {table:<15}: {count} records loaded.")
        
    conn.close()
    print(f"\nDatabase pipeline completed! Database saved to: {db_path}")
    
    # Save clean datasets to processed directory for direct Power BI consumption if needed
    dim_customers.to_csv(os.path.join(processed_dir, "Dim_Customers.csv"), index=False)
    dim_products.to_csv(os.path.join(processed_dir, "Dim_Products.csv"), index=False)
    dim_regions.to_csv(os.path.join(processed_dir, "Dim_Regions.csv"), index=False)
    dim_calendar.to_csv(os.path.join(processed_dir, "Dim_Calendar.csv"), index=False)
    fact_orders.to_csv(os.path.join(processed_dir, "Fact_Orders.csv"), index=False)
    # Save the merged engineered dataset for flat analysis
    df.to_csv(os.path.join(processed_dir, "Clean_Superstore_Engineered.csv"), index=False)
    print("Processed CSV files saved.")

if __name__ == "__main__":
    run_data_pipeline()
