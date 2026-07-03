# Train Model — Quick Notes

**Script:** `02_train_model.py`  
**Input:** `data/processed/csv/cleaned_customer_data.csv`  
**Output:** `models/customer_prediction_model.pkl`

---

## Flow

```
cleaned CSV  →  X + y  →  train  →  test  →  save .pkl
```

---

## Key words

| Word | Meaning |
|------|---------|
| **X** | Features — what model looks at (age, income, ...) |
| **y** | Target — what we predict (`will_buy_again`) |
| **train** | Model learns from most rows |
| **test** | Check model on rows it never saw |
| **accuracy** | How many predictions were correct |
| **.pkl** | Saved trained model file |

---

## Run

```powershell
python 02_train_model.py
```

---

## After training

Say **"next"** → `03_make_prediction.py` (test on new customers)
