# Prediction — Quick Notes

**Script:** `05_make_prediction.py`  
**Model:** `models/customer_prediction_model.pkl`  
**Pairs with:** `02_train_model.py`

---

## Flow

```
train & save .pkl  →  load .pkl  →  new data  →  predict YES/NO
```

---

## Run order

```powershell
python 02_train_model.py
python 05_make_prediction.py
```

Script will **ask you to type** name, age, gender, income, purchase, loyalty.

| Input | Used for prediction? |
|-------|----------------------|
| Name | Display only |
| Age, gender, income, purchase, loyalty | YES — model uses these |

---

## Key words

| Word | Meaning |
|------|---------|
| `joblib.load` | Open saved model |
| `predict` | Get answer (0 or 1) |
| `predict_proba` | Confidence % |

---

**Next:** `06_predict_all_models.py` (all 9 types)
