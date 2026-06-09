"""
ETL Pipeline — Orders Data
Author: Tanushree Mishra
Description: CSV se data extract karo, clean karo, aur summary report banao.
"""

import pandas as pd
import os
from datetime import datetime

# ============================================================
# STEP 1: EXTRACT — CSV se data load karo
# ============================================================

def extract(file_path):
    """
    Source file se raw data load karna.
    Real world mein yeh database ya API se bhi aa sakta hai.
    """
    print("=" * 50)
    print("STEP 1: EXTRACT")
    print("=" * 50)
    
    df = pd.read_csv(file_path)
    
    print(f"Total rows loaded : {len(df)}")
    print(f"Total columns     : {len(df.columns)}")
    print(f"Columns           : {list(df.columns)}")
    print(f"\nRaw Data Sample:")
    print(df.head())
    print(f"\nNULL values per column:")
    print(df.isnull().sum())
    
    return df


# ============================================================
# STEP 2: TRANSFORM — Data clean aur process karo
# ============================================================

def transform(df):
    """
    Raw data ko clean karna aur business rules apply karna.
    """
    print("\n" + "=" * 50)
    print("STEP 2: TRANSFORM")
    print("=" * 50)
    
    original_count = len(df)
    
    # 2a. NULL rows hatao jahan customer_name missing hai
    df = df.dropna(subset=['customer_name'])
    print(f"NULL customer names removed : {original_count - len(df)} rows")
    
    # 2b. Amount NULL hai toh 0 se fill karo
    df['amount'] = df['amount'].fillna(0)
    print(f"NULL amounts filled with 0")
    
    # 2c. Amount ko number mein convert karo
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce').fillna(0)
    
    # 2d. order_date ko proper date format mein convert karo
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # 2e. City aur status ko uppercase karo — consistency ke liye
    df['city'] = df['city'].str.strip().str.title()
    df['status'] = df['status'].str.strip().str.lower()
    
    # 2f. New column — order month
    df['order_month'] = df['order_date'].dt.to_period('M').astype(str)
    
    # 2g. New column — amount category
    df['amount_category'] = pd.cut(
        df['amount'],
        bins=[0, 10000, 50000, 100000],
        labels=['Low', 'Medium', 'High']
    )
    
    # 2h. Sirf completed orders ke liye revenue calculate karo
    df['revenue'] = df.apply(
        lambda row: row['amount'] if row['status'] == 'completed' else 0,
        axis=1
    )
    
    print(f"\nData after transform:")
    print(f"Total rows        : {len(df)}")
    print(f"\nStatus distribution:")
    print(df['status'].value_counts())
    print(f"\nCity distribution:")
    print(df['city'].value_counts())
    
    return df


# ============================================================
# STEP 3: LOAD — Processed data save karo
# ============================================================

def load(df, output_folder):
    """
    Transformed data ko output files mein save karna.
    Real world mein yeh Snowflake/Redshift mein jaata hai.
    """
    print("\n" + "=" * 50)
    print("STEP 3: LOAD")
    print("=" * 50)
    
    os.makedirs(output_folder, exist_ok=True)
    
    # 3a. Clean data save karo
    clean_path = os.path.join(output_folder, 'orders_clean.csv')
    df.to_csv(clean_path, index=False)
    print(f"Clean data saved  : {clean_path}")
    
    # 3b. City wise summary
    city_summary = df.groupby('city').agg(
        total_orders=('order_id', 'count'),
        total_revenue=('revenue', 'sum'),
        avg_order_value=('amount', 'mean')
    ).round(2).reset_index()
    
    city_path = os.path.join(output_folder, 'city_summary.csv')
    city_summary.to_csv(city_path, index=False)
    print(f"City summary saved: {city_path}")
    
    # 3c. Product wise summary
    product_summary = df.groupby('product').agg(
        total_orders=('order_id', 'count'),
        total_revenue=('revenue', 'sum'),
        avg_price=('amount', 'mean')
    ).round(2).reset_index()
    
    product_path = os.path.join(output_folder, 'product_summary.csv')
    product_summary.to_csv(product_path, index=False)
    print(f"Product summary   : {product_path}")
    
    print(f"\nCity-wise Revenue Report:")
    print(city_summary.to_string(index=False))
    
    print(f"\nProduct-wise Revenue Report:")
    print(product_summary.to_string(index=False))
    
    return city_summary, product_summary


# ============================================================
# MAIN — Pipeline Run Karo
# ============================================================

def run_pipeline():
    print("\n" + "=" * 50)
    print("ETL PIPELINE STARTED")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # File paths
    input_file  = 'sample_data.csv'
    output_dir  = 'output'
    
    try:
        # Run all 3 steps
        raw_df       = extract(input_file)
        clean_df     = transform(raw_df)
        city_s, prod_s = load(clean_df, output_dir)
        
        print("\n" + "=" * 50)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print(f"Input rows        : {len(raw_df)}")
        print(f"Output rows       : {len(clean_df)}")
        print(f"Total Revenue     : Rs {clean_df['revenue'].sum():,.0f}")
        print("=" * 50)
        
    except FileNotFoundError:
        print(f"ERROR: File '{input_file}' nahi mili!")
    except Exception as e:
        print(f"ERROR: {e}")


if __name__ == "__main__":
    run_pipeline()
