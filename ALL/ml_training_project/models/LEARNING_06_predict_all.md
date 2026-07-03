# Predict All Models — Quick Notes

**Script:** `06_predict_all_models.py`  
**Pairs with:** `04_train_all_models.py`

---

## Run order

```powershell
python 04_train_all_models.py
python 06_predict_all_models.py
```

---

## What it tests

| # | Model | Sample input |
|---|-------|--------------|
| 1 | customer | age, income, purchase... |
| 2 | sales | price + quantity |
| 3 | inventory | stock + supplier |
| 4 | products | price |
| 5 | txt | text line |
| 6 | pdf | policy text |
| 7 | images | cat/dog image |
| 8 | video | file features |
| 9 | audio | wav file |

---

**Phase 0 complete after this step.**
