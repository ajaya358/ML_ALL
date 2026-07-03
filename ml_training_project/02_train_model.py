import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

print("=" * 50)
print("MODEL TRAINING SCRIPT")
print("=" * 50)

# Load cleaned customer data
print("\nLoading cleaned customer data...")
df = pd.read_csv('data/processed/cleaned_customer_data.csv')
print(f"Data shape: {df.shape}")
print(f"\nColumns: {list(df.columns)}")

# Prepare data for training
print("\nPreparing data for training...")

# Features (X) and Target (y)
X = df[['age', 'income', 'purchase_amount', 'loyalty_years']]
y = df['will_buy_again']

# Handle gender encoding if needed
if 'gender' in df.columns:
    df['gender_encoded'] = df['gender'].map({'Male': 0, 'Female': 1})
    X = df[['age', 'gender_encoded', 'income', 'purchase_amount', 'loyalty_years']]

print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")

# Split data: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\nTraining set: {X_train.shape[0]} samples")
print(f"Testing set: {X_test.shape[0]} samples")

# Train model
print("\nTraining Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("✓ Model trained successfully!")

# Make predictions
print("\nEvaluating model...")
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Will Not Buy', 'Will Buy']))

# Save the trained model
print("\nSaving model...")
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/customer_prediction_model.pkl')
print("✓ Model saved to: models/customer_prediction_model.pkl")

# Feature importance
print("\nFeature Importance:")
for feature, importance in zip(X.columns, model.feature_importances_):
    print(f"  {feature}: {importance:.4f}")

print("\n" + "=" * 50)
print("TRAINING COMPLETED!")
print("=" * 50)
print("\nNext step: Use the model to make predictions!")
print("Load model with: model = joblib.load('models/customer_prediction_model.pkl')")
