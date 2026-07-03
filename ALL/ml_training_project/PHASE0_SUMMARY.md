# Phase 0 — Complete Summary

## Full pipeline

```
setup_raw_samples.py
        ↓
01_data_cleaning.py          (one CSV)
02_train_model.py
05_make_prediction.py
        ↓
03_all_data_cleaning.py      (all types)
04_train_all_models.py
06_predict_all_models.py
```

---

## All commands (copy-paste)

```powershell
cd d:\Jayaram\jai\ML_ALL\ALL\ml_training_project

pip install -r requirements.txt

python setup_raw_samples.py
python 01_data_cleaning.py
python 02_train_model.py
python 05_make_prediction.py

python 03_all_data_cleaning.py
python 04_train_all_models.py
python 06_predict_all_models.py
```

---

## All scripts

| File | Job |
|------|-----|
| `setup_raw_samples.py` | Create Excel, PDF, images, video, audio in raw/ |
| `01_data_cleaning.py` | Clean one CSV |
| `02_train_model.py` | Train customer model |
| `03_all_data_cleaning.py` | Clean all 8 types |
| `04_train_all_models.py` | Train all 9 models |
| `05_make_prediction.py` | Predict customer (type or sample data) |
| `06_predict_all_models.py` | Predict all 9 models |

---

## All models saved

| Model file | Predicts |
|------------|----------|
| `customer_prediction_model.pkl` | Will buy again? |
| `sales_revenue_model.pkl` | Revenue |
| `inventory_price_model.pkl` | Price |
| `products_stock_model.pkl` | In stock? |
| `txt_feedback_model.pkl` | Positive feedback? |
| `pdf_policy_model.pkl` | Policy line? |
| `image_cat_dog_model.pkl` | Cat or dog |
| `video_language_model.pkl` | English or Telugu |
| `audio_language_model.pkl` | English or Telugu |

---

## Sample data for prediction

**File:** `data/sample_customers_for_prediction.csv`  
**8 customers** — use in `05_make_prediction.py` option 2 or 3

---

## Learning notes

| File | Topic |
|------|--------|
| `data/raw/LEARNING_01_data_cleaning.md` | CSV cleaning |
| `data/raw/LEARNING_all_data_types.md` | All data types |
| `data/LEARNING_sample_prediction_data.md` | Sample customers |
| `models/LEARNING_02_train_model.md` | Training |
| `models/LEARNING_05_prediction.md` | Single predict |
| `models/LEARNING_06_predict_all.md` | Predict all |

---

## Key words

| Word | Meaning |
|------|---------|
| raw | Original messy data |
| processed | Clean data |
| X | Features (inputs) |
| y | Target (output) |
| train | Model learns |
| predict | Model answers |
| .pkl | Saved model file |

---

## Phase 0 status

**DONE** — raw → clean → train → predict (all 9 types)

---

## Next: Phase 1 (ROADMAP Week 1)

- pandas deep dive
- Jupyter notebook
- matplotlib plots
- Explore `customer_data.csv` manually

Say in chat: **"Start Phase 1"**
