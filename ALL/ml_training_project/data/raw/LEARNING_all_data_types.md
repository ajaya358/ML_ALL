# All data types — clean before train

| Step | Type | Raw folder | Process | Clean output |
|------|------|------------|---------|--------------|
| 1 | CSV | `csv_data/` | drop duplicates + empty rows | `processed/csv/` |
| 2 | Excel | `excel_data/` | same as table data | `processed/excel/` |
| 3 | JSON | `json_data/` | remove dupes + null fields | `processed/json/` |
| 4 | TXT | `txt_data/` | remove blank lines + trim spaces | `processed/txt/` |
| 5 | PDF | `pdf_data/` | extract text from PDF | `processed/pdf/` |
| 6 | Images | `images/` | keep valid images + manifest list | `processed/images/` |
| 7 | Video | `video/` | valid names only (manifest) | `processed/video/` |
| 8 | Audio | `audio/` | valid names only (manifest) | `processed/audio/` |

## Rule

```
raw/  →  clean script  →  processed/<type>/  →  then train model
```

## Run

```powershell
cd d:\Jayaram\jai\ML_ALL\ALL\ml_training_project
python 01_data_cleaning.py
```

**After all types are clean → Step 10: train model (CSV customer data)**
