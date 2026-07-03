# Learning Notes — Data Cleaning (`01_data_cleaning.py`)

> **Location:** This file lives in `data/raw/` because cleaning starts from raw data.  
> **Script:** `../../01_data_cleaning.py`  
> **Raw file:** `csv_data/customer_data.csv`  
> **Clean output:** `../processed/cleaned_customer_data.csv`

---

## Raw vs Processed — Correct way

| Folder | What goes here | Edit? |
|--------|----------------|-------|
| `data/raw/` | Original messy data (duplicates, empty cells) | **Never edit** after collection |
| `data/processed/` | Clean data ready for ML training | Created by script |

```
raw/customer_data.csv  →  01_data_cleaning.py  →  processed/cleaned_customer_data.csv
     (messy)                    (Python)                    (clean)
```

**Why keep messy data in raw?**  
In real projects, raw data has problems. You always keep the original and clean with code so you can repeat the same steps tomorrow.

---

## Messy data in your `customer_data.csv`

| Problem | Example in your file |
|---------|----------------------|
| Duplicate row | Customer `2` appears twice |
| Empty income | Customer `6` — income is blank |
| Empty age | Customer `7` — age is blank |

After cleaning you should see:

```
Started with:                8 rows
After removing duplicates:   7 rows
After removing empty values: 5 rows
```

---

## What is `df`?

**`df`** = **DataFrame** = a table in Python memory (like Excel).

| Place | Meaning |
|-------|---------|
| `data/raw/csv_data/customer_data.csv` | File on disk — messy |
| `df` | Table in Python — you clean here |
| `data/processed/cleaned_customer_data.csv` | File on disk — clean |

---

## 3 main steps in the script

```
STEP 1 — READ   →  df = pd.read_csv(...)
STEP 2 — CLEAN  →  drop_duplicates() + dropna()
STEP 3 — SAVE   →  df.to_csv(...)
```

---

## Line-by-line (logic lines only — not print)

| Line | Code | What it does |
|------|------|----------------|
| 1 | `import pandas as pd` | Load **pandas** library to work with CSV tables |
| 5 | `df = pd.read_csv(...)` | Read raw CSV into table named **`df`** |
| 11 | `before = len(df)` | Save row count **before** cleaning |
| 12 | `df.drop_duplicates()` | Remove **duplicate** rows |
| 13 | `after_duplicates = len(df)` | Row count after duplicate removal |
| 14 | `df.dropna()` | Remove rows with **empty/missing** values |
| 15 | `after_clean = len(df)` | Final row count after cleaning |
| 22 | `output_path = "..."` | Where clean CSV will be saved |
| 23 | `df.to_csv(..., index=False)` | Write clean table to file; `index=False` = no extra row number column |

---

## Important functions

### `pd.read_csv(path)`
- Reads a `.csv` file from disk
- Returns a DataFrame (`df`)

### `df.drop_duplicates()`
- Removes rows that are exactly the same
- Example: customer 2 listed twice → one row removed

### `df.dropna()`
- **na** = Not Available (empty/missing)
- Removes any row that has at least one empty cell

### `df.to_csv(path, index=False)`
- Saves the table back to a CSV file
- `index=False` → do not add an extra column for row numbers (0, 1, 2...)

### `len(df)`
- Returns how many **rows** are in the table

---

## How to practice

1. Open `csv_data/customer_data.csv` — add one duplicate or empty cell
2. Run from project folder:
   ```powershell
   cd d:\Jayaram\jai\ML_ALL\ALL\ml_training_project
   python 01_data_cleaning.py
   ```
3. Compare:
   - `data/raw/csv_data/customer_data.csv` (before)
   - `data/processed/cleaned_customer_data.csv` (after)
4. Read the row counts printed in terminal

---

## Next step in roadmap

When ready, say **"next"** → build `02_train_model.py` (train model on **processed** data only).

---

## Quick reference (Telugu + English)

| English | Simple meaning |
|---------|----------------|
| raw data | original data — problems allowed |
| processed data | clean data — ready for model |
| DataFrame (`df`) | table in Python |
| drop_duplicates | same row remove cheyadam |
| dropna | empty values unna rows remove cheyadam |
| to_csv | clean table ni file ga save cheyadam |

**Rule to remember:** Model always trains on `processed/` — never on messy `raw/` directly.
