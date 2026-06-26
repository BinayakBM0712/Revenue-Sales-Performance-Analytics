import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def run_eda():
    processed_path = os.path.join("data", "processed", "Clean_Superstore_Engineered.csv")
    images_dir = os.path.join("reports", "images")
    os.makedirs(images_dir, exist_ok=True)
    
    if not os.path.exists(processed_path):
        print(f"Error: Processed data not found at {processed_path}")
        return
        
    print(f"Loading engineered dataset from {processed_path}...")
    df = pd.read_csv(processed_path)
    
    # Set plotting style matching our corporate palette
    sns.set_theme(style="whitegrid")
    primary_color = '#1f4e79'
    accent_color = '#2f5597'
    loss_color = '#c00000'
    profit_color = '#385723'
    
    # -------------------------------------------------------------
    # 1. UNIVARIATE ANALYSIS: Sales & Profit Distributions
    # -------------------------------------------------------------
    print("Generating Univariate Distribution charts...")
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Log-Sales distribution to handle extreme range skewness
    sns.histplot(np.log1p(df['Sales']), kde=True, ax=axes[0], color=primary_color)
    axes[0].set_title("Distribution of Log-transformed Sales", fontsize=12, weight='bold', color=primary_color)
    axes[0].set_xlabel("Log(Sales + 1)")
    axes[0].set_ylabel("Count")
    
    # Profit distribution (clipped to show bulk of data)
    clipped_profit = df['Profit'].clip(lower=-200, upper=200)
    sns.histplot(clipped_profit, kde=True, ax=axes[1], color=accent_color)
    axes[1].set_title("Distribution of Net Profit (Clipped at -$200 to $200)", fontsize=12, weight='bold', color=primary_color)
    axes[1].set_xlabel("Net Profit ($)")
    axes[1].set_ylabel("Count")
    
    plt.tight_layout()
    fig_path = os.path.join(images_dir, "univariate_distributions.png")
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # -------------------------------------------------------------
    # 2. BIVARIATE ANALYSIS: Sales vs. Profit by Category
    # -------------------------------------------------------------
    print("Generating Bivariate Category scatter plot...")
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=df, 
        x='Sales', 
        y='Profit', 
        hue='Category', 
        alpha=0.7, 
        palette={'Furniture': '#d95f02', 'Office Supplies': '#7570b3', 'Technology': '#1b9e77'}
    )
    plt.title("Sales vs. Profit by Product Category", fontsize=13, weight='bold', color=primary_color)
    plt.xlabel("Sales Revenue ($)")
    plt.ylabel("Net Profit/Loss ($)")
    plt.axhline(0, color='red', linestyle='--', linewidth=1)  # Loss threshold
    plt.xscale('log') # Log scale due to high outlier range
    plt.tight_layout()
    fig_path = os.path.join(images_dir, "sales_vs_profit_scatter.png")
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()

    # -------------------------------------------------------------
    # 3. DISCOUNT VS PROFIT MARGIN EROSION
    # -------------------------------------------------------------
    print("Generating Discount Erosion analysis chart...")
    plt.figure(figsize=(10, 5))
    # Aggregate profit margin by discount levels
    discount_perf = df.groupby('Discount')['Profit_Margin_Pct'].mean().reset_index()
    discount_perf['Profit_Margin_Pct'] = discount_perf['Profit_Margin_Pct'] * 100
    
    # Color bars based on profit vs loss
    colors = [profit_color if val >= 0 else loss_color for val in discount_perf['Profit_Margin_Pct']]
    
    sns.barplot(data=discount_perf, x='Discount', y='Profit_Margin_Pct', palette=colors, hue='Discount', legend=False)
    plt.title("Average Profit Margin % by Discount Level", fontsize=13, weight='bold', color=primary_color)
    plt.xlabel("Discount Applied (Percent)")
    plt.ylabel("Average Net Profit Margin (%)")
    plt.axhline(0, color='black', linewidth=1.2)
    # Convert discount levels to actual percentage values on x-axis
    plt.xticks(ticks=range(len(discount_perf)), labels=[f"{int(d*100)}%" for d in discount_perf['Discount']])
    plt.tight_layout()
    fig_path = os.path.join(images_dir, "discount_vs_profit_margin.png")
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()

    # -------------------------------------------------------------
    # 4. TREND & SEASONALITY: Monthly Trajectory
    # -------------------------------------------------------------
    print("Generating Monthly Sales & Profit Trend chart...")
    # Group by year-month for chronologic trends
    df_trend = df.groupby(['Order_Year', 'Order_Month'])[['Sales', 'Profit']].sum().reset_index()
    df_trend['Date'] = pd.to_datetime(df_trend['Order_Year'].astype(str) + '-' + df_trend['Order_Month'].astype(str) + '-01')
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    
    # Sales line
    ax1.plot(df_trend['Date'], df_trend['Sales'], color=primary_color, marker='o', linewidth=2.5, label='Monthly Revenue')
    ax1.set_xlabel("Order Date (Chronological)")
    ax1.set_ylabel("Monthly Revenue ($)", color=primary_color, weight='bold')
    ax1.tick_params(axis='y', labelcolor=primary_color)
    
    # Create second axis for profit
    ax2 = ax1.twinx()
    ax2.plot(df_trend['Date'], df_trend['Profit'], color='#ed7d31', marker='s', linewidth=2, linestyle='--', label='Monthly Profit')
    ax2.set_ylabel("Monthly Net Profit ($)", color='#ed7d31', weight='bold')
    ax2.tick_params(axis='y', labelcolor='#ed7d31')
    
    plt.title("Monthly Sales and Profit Trends (2014 - 2017)", fontsize=13, weight='bold', color=primary_color)
    plt.tight_layout()
    fig_path = os.path.join(images_dir, "monthly_sales_profit_trends.png")
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()

    # -------------------------------------------------------------
    # 5. CORRELATION ANALYSIS
    # -------------------------------------------------------------
    print("Generating Correlation Heatmap...")
    plt.figure(figsize=(8, 6))
    corr_cols = ['Sales', 'Quantity', 'Discount', 'Profit', 'ASP', 'Profit_Margin_Pct', 'Ship_Days']
    corr_matrix = df[corr_cols].corr()
    
    sns.heatmap(
        corr_matrix, 
        annot=True, 
        cmap='coolwarm', 
        vmin=-1, 
        vmax=1, 
        fmt='.2f', 
        linewidths=0.5,
        cbar_kws={"shrink": 0.8}
    )
    plt.title("Correlation Matrix of Transaction Metrics", fontsize=13, weight='bold', color=primary_color)
    plt.tight_layout()
    fig_path = os.path.join(images_dir, "correlation_heatmap.png")
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"EDA visual generation completed. 5 charts saved to: {images_dir}")

if __name__ == "__main__":
    run_eda()
