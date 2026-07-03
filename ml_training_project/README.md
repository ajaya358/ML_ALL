# ML Training Project

Complete Machine Learning project structure with sample data.

## Project Structure

```
ml_training_project/
├── data/
│   ├── raw/                    # Original data (DON'T MODIFY)
│   │   ├── csv_data/          # CSV files
│   │   ├── excel_data/        # Excel files
│   │   ├── json_data/         # JSON files
│   │   ├── images/            # Image datasets
│   │   │   ├── cats/
│   │   │   └── dogs/
│   │   ├── audio/             # Audio files
│   │   └── video/             # Video files
│   │
│   └── processed/             # Cleaned data ready for training
│
├── models/                    # Trained models saved here
├── notebooks/                 # Jupyter notebooks for experiments
└── scripts/                   # Training and processing scripts
```

## Workflow

### 1. Data Collection
Put your raw data in `data/raw/` folders based on type

### 2. Data Cleaning
- Remove null values
- Handle duplicates
- Normalize/standardize
- Save to `data/processed/`

### 3. Model Training
- Load processed data
- Train ML model
- Save model to `models/`

### 4. Prediction
- Load trained model
- Make predictions on new data

## Sample Data Included

- **CSV**: sales_data.csv, customer_data.csv
- **JSON**: products.json, user_activity.json
- **Images**: Placeholder folders for cats/dogs
- **Audio/Video**: Placeholder folders with instructions

## Next Steps

1. Install required libraries: `pip install pandas numpy scikit-learn matplotlib`
2. Run data cleaning scripts
3. Train your first model
4. Make predictions!
