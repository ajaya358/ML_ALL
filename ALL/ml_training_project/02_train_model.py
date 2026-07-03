import pandas as pd  # read cleaned CSV table
from sklearn.model_selection import train_test_split  # split data for train + test
from sklearn.ensemble import RandomForestClassifier  # ML model (many trees vote)
from sklearn.metrics import accuracy_score, classification_report  # check how good model is
import joblib  # save and load trained model
import os  # create models folder

print("=" * 50)
print("STEP 10: TRAIN MODEL")
print("=" * 50)

# 1. Load CLEANED data (never use raw/)
print("\n1. Loading cleaned data...")
df = pd.read_csv("data/processed/csv/cleaned_customer_data.csv")
print(f"   Rows: {len(df)}")
print(df)

# 2. Features (X) = inputs | Target (y) = what we predict
print("\n2. Preparing X and y...")
df["gender_encoded"] = df["gender"].map({"Male": 0, "Female": 1})  # text -> number for ML
X = df[["age", "gender_encoded", "income", "purchase_amount", "loyalty_years"]]  # features
y = df["will_buy_again"]  # target: 1 = will buy, 0 = will not buy
print(f"   Features (X): {list(X.columns)}")
print(f"   Target (y): will_buy_again")

# 3. Split: 80% train, 20% test (no stratify — only 5 rows, too small)
print("\n3. Splitting train / test...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"   Train rows: {len(X_train)}")
print(f"   Test rows:  {len(X_test)}")

# 4. Train model
print("\n4. Training Random Forest...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)  # model learns patterns from train data
print("   [OK] Model trained")

# 5. Test accuracy
print("\n5. Testing model...")
y_pred = model.predict(X_test)  # predict on test rows model never saw
accuracy = accuracy_score(y_test, y_pred)
print(f"   Accuracy: {accuracy * 100:.1f}%")
print(classification_report(
    y_test, y_pred,
    labels=[0, 1],
    target_names=["Will NOT Buy", "Will Buy"],
    zero_division=0
))

# 6. Save model to models/ folder
print("\n6. Saving model...")
os.makedirs("models", exist_ok=True)
model_path = "models/customer_prediction_model.pkl"
joblib.dump(model, model_path)  # save trained brain to file
print(f"   [OK] Saved: {model_path}")

print("\n" + "=" * 50)
print("TRAINING DONE!")
print("=" * 50)
print("\nNext: run 05_make_prediction.py to test new customers")
