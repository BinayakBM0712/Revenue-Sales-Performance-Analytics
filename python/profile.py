import os
import pandas as pd
import numpy as np

def profile_data():
    raw_path = os.path.join("data", "raw", "Sample_Superstore.csv")
    if not os.path.exists(raw_path):
        print(f"Error: Raw file not found at {raw_path}")
        return
        
    print(f"Loading dataset from: {raw_path}")
    # Tableau Superstore CSV is usually Windows-1252 encoded due to curly quotes or special characters
    try:
        df = pd.read_csv(raw_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(raw_path, encoding='windows-1252')
        
    print("\n=== Dataset Overview ===")
    rows, cols = df.shape
    print(f"Total Rows: {rows}")
    print(f"Total Columns: {cols}")
    
    print("\n=== Column Types and Missing Values ===")
    missing_report = []
    for col in df.columns:
        null_count = df[col].isnull().sum()
        null_pct = (null_count / rows) * 100
        dtype = df[col].dtype
        unique_count = df[col].nunique()
        print(f"Column: {col:<20} | Type: {str(dtype):<8} | Nulls: {null_count:<5} ({null_pct:.2f}%) | Unique: {unique_count}")
        missing_report.append({
            "Column": col,
            "Type": str(dtype),
            "Nulls": int(null_count),
            "NullPct": float(null_pct),
            "Unique": int(unique_count)
        })
        
    # Duplicates check
    duplicates = df.duplicated().sum()
    print(f"\nDuplicate Records: {duplicates}")
    
    # Check date formats
    print("\n=== Date Validation ===")
    date_cols = ['Order Date', 'Ship Date']
    for date_col in date_cols:
        if date_col in df.columns:
            try:
                # Try parsing dates
                temp_dates = pd.to_datetime(df[date_col], errors='coerce')
                nat_count = temp_dates.isna().sum()
                min_date = temp_dates.min()
                max_date = temp_dates.max()
                print(f"Date Column: {date_col:<12} | Min: {min_date} | Max: {max_date} | Unparseable: {nat_count}")
            except Exception as e:
                print(f"Error parsing dates in {date_col}: {e}")
                
    # Numerical validation (Sales, Profit, Quantity, Discount)
    print("\n=== Numerical Statistics and Integrity Checks ===")
    num_cols = ['Sales', 'Quantity', 'Discount', 'Profit']
    for col in num_cols:
        if col in df.columns:
            stats = df[col].describe()
            negative_count = (df[col] < 0).sum()
            zero_count = (df[col] == 0).sum()
            print(f"\nField: {col}")
            print(f"  Mean: {stats['mean']:.4f} | Min: {stats['min']:.4f} | Max: {stats['max']:.4f}")
            print(f"  Zeros: {zero_count} | Negatives: {negative_count}")
            
            # Outlier check using IQR method
            q1 = stats['25%']
            q3 = stats['75%']
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
            print(f"  Outliers (beyond [{lower_bound:.2f}, {upper_bound:.2f}]): {outliers} ({outliers/rows*100:.2f}%)")

if __name__ == "__main__":
    profile_data()
