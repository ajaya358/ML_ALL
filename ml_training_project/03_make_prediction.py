import joblib
import pandas as pd

print("=" * 50)
print("PREDICTION SCRIPT")
print("=" * 50)

# Load the trained model
print("\nLoading trained model...")
model = joblib.load('models/customer_prediction_model.pkl')
print("✓ Model loaded successfully!")

# New customer data for prediction
new_customers = pd.DataFrame({
    'age': [30, 55, 23],
    'income': [70000, 95000, 35000],
    'purchase_amount': [28000, 40000, 6000],
    'loyalty_years': [4, 9, 1]
})

print("\n" + "=" * 50)
print("NEW CUSTOMER DATA:")
print("=" * 50)
print(new_customers)

# Make predictions
predictions = model.predict(new_customers)
probabilities = model.predict_proba(new_customers)

print("\n" + "=" * 50)
print("PREDICTIONS:")
print("=" * 50)

for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
    print(f"\nCustomer {i+1}:")
    print(f"  Age: {new_customers.iloc[i]['age']}")
    print(f"  Income: ₹{new_customers.iloc[i]['income']:,}")
    print(f"  Purchase: ₹{new_customers.iloc[i]['purchase_amount']:,}")
    print(f"  Loyalty: {new_customers.iloc[i]['loyalty_years']} years")
    print(f"  → Prediction: {'Will Buy Again ✓' if pred == 1 else 'Will NOT Buy ✗'}")
    print(f"  → Confidence: {max(prob) * 100:.1f}%")

print("\n" + "=" * 50)
