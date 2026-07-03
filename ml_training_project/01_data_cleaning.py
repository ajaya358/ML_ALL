import pandas as pd
import json
import os

print("=" * 50)
print("DATA CLEANING SCRIPT")
print("=" * 50)

# 1. CLEAN CSV DATA
print("\n1. Cleaning CSV files...")
try:
    # Load sales data
    sales_df = pd.read_csv('data/raw/csv_data/sales_data.csv')
    print(f"   Loaded sales_data.csv: {sales_df.shape[0]} rows")
    
    # Remove duplicates
    sales_df = sales_df.drop_duplicates()
    
    # Remove null values
    sales_df = sales_df.dropna()
    
    # Save cleaned data
    sales_df.to_csv('data/processed/cleaned_sales_data.csv', index=False)
    print("   ✓ Saved cleaned_sales_data.csv")
    
    # Load customer data
    customer_df = pd.read_csv('data/raw/csv_data/customer_data.csv')
    print(f"   Loaded customer_data.csv: {customer_df.shape[0]} rows")
    
    # Clean and save
    customer_df = customer_df.drop_duplicates().dropna()
    customer_df.to_csv('data/processed/cleaned_customer_data.csv', index=False)
    print("   ✓ Saved cleaned_customer_data.csv")
    
except Exception as e:
    print(f"   ✗ Error cleaning CSV: {e}")

# 2. CLEAN JSON DATA
print("\n2. Cleaning JSON files...")
try:
    # Load products JSON
    with open('data/raw/json_data/products.json', 'r') as f:
        products_data = json.load(f)
    
    # Convert to DataFrame
    products_df = pd.DataFrame(products_data['products'])
    print(f"   Loaded products.json: {len(products_df)} records")
    
    # Clean and save
    products_df.to_csv('data/processed/cleaned_products.csv', index=False)
    print("   ✓ Saved cleaned_products.csv")
    
    # Load user activity JSON
    with open('data/raw/json_data/user_activity.json', 'r') as f:
        activity_data = json.load(f)
    
    activity_df = pd.DataFrame(activity_data)
    print(f"   Loaded user_activity.json: {len(activity_df)} records")
    
    # Clean and save
    activity_df.to_csv('data/processed/cleaned_user_activity.csv', index=False)
    print("   ✓ Saved cleaned_user_activity.csv")
    
except Exception as e:
    print(f"   ✗ Error cleaning JSON: {e}")

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED!")
print("=" * 50)
print("\nCleaned files are in: data/processed/")
print("\nNext step: Run 02_train_model.py")
