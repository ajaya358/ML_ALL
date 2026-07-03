import pandas as pd  # load pandas library; we call it "pd" to read and clean CSV tables

# 1. Read raw CSV
print("\n1. Reading raw data...")
df = pd.read_csv("data/raw/csv_data/customer_data.csv")  # read raw CSV file into a table (DataFrame) named df
print(f"   Rows loaded: {len(df)}")
print(df)  # show full table in terminal so you can see raw data

# 2. Clean data
print("\n2. Cleaning data...")
before = len(df)  # save row count before cleaning (to compare later)
df = df.drop_duplicates()  # remove rows that are exactly the same (duplicate customers)
after_duplicates = len(df)  # row count after duplicate removal
df = df.dropna()  # remove rows with empty/missing values (NaN cells)
after_clean = len(df)  # final row count after all cleaning
print(f"   Started with: {before} rows")
print(f"   After removing duplicates: {after_duplicates} rows")
print(f"   After removing empty values: {after_clean} rows")

# 3. Save to processed folder
print("\n3. Saving cleaned data...")
output_path = "data/processed/cleaned_customer_data.csv"  # path where clean file will be saved
df.to_csv(output_path, index=False)  # write cleaned table to CSV; index=False = no extra row numbers
print(f"   [OK] Saved to: {output_path}")

print("\n" + "=" * 50)
print("CLEANING DONE!")
print("=" * 50)
print("\nNext step: Run this file, then say 'next' for Step 9.")
