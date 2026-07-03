import joblib
import pandas as pd

SAMPLE_FILE = "data/sample_customers_for_prediction.csv"
FEATURES = ["age", "gender_encoded", "income", "purchase_amount", "loyalty_years"]


def ask_number(prompt, as_int=True):
    while True:
        value = input(prompt).strip()
        try:
            return int(value) if as_int else float(value)
        except ValueError:
            print("   Please enter a valid number.")


def ask_gender():
    while True:
        gender = input("  Gender (Male/Female): ").strip().capitalize()
        if gender in ("Male", "Female"):
            return gender
        print("   Type Male or Female only.")


def load_sample_data():
    df = pd.read_csv(SAMPLE_FILE)
    return df.to_dict("records")


def show_sample_table(samples):
    print("\n--- Sample customers (copy any row) ---")
    for i, row in enumerate(samples, start=1):
        print(
            f"  {i}. {row['name']} | age {row['age']} | {row['gender']} | "
            f"income {row['income']} | purchase {row['purchase_amount']} | "
            f"loyalty {row['loyalty_years']} | ({row.get('note', '')})"
        )


def get_customer_from_input():
    print("\n--- Enter customer details ---")
    name = input("  Name: ").strip() or "Customer"
    age = ask_number("  Age: ")
    gender = ask_gender()
    income = ask_number("  Income: ")
    purchase = ask_number("  Purchase amount: ")
    loyalty = ask_number("  Loyalty years: ")
    return {
        "name": name,
        "age": age,
        "gender": gender,
        "income": income,
        "purchase_amount": purchase,
        "loyalty_years": loyalty,
    }


def predict_customers(model, customers):
    df = pd.DataFrame(customers)
    df["gender_encoded"] = df["gender"].map({"Male": 0, "Female": 1})
    X_new = df[FEATURES]
    predictions = model.predict(X_new)
    probabilities = model.predict_proba(X_new)

    print("\n" + "=" * 50)
    print("RESULTS")
    print("=" * 50)
    for i in range(len(df)):
        pred = predictions[i]
        conf = max(probabilities[i]) * 100
        print(f"\n{df.iloc[i]['name']}:")
        print(f"  Age: {df.iloc[i]['age']}")
        print(f"  Gender: {df.iloc[i]['gender']}")
        print(f"  Income: {df.iloc[i]['income']:,}")
        print(f"  Purchase: {df.iloc[i]['purchase_amount']:,}")
        print(f"  Loyalty: {df.iloc[i]['loyalty_years']} years")
        print(f"  -> Will Buy Again: {'YES' if pred == 1 else 'NO'}")
        print(f"  -> Confidence: {conf:.1f}%")


def choose_input_mode(samples):
    print("\nHow to enter data?")
    print("  1 = Type manually")
    print("  2 = Use ALL sample data")
    print("  3 = Pick ONE from sample list")
    while True:
        mode = input("Choose 1, 2, or 3: ").strip()
        if mode == "1":
            customers = []
            count = ask_number("\nHow many customers to predict? ", as_int=True)
            for n in range(count):
                print(f"\nCustomer {n + 1} of {count}")
                customers.append(get_customer_from_input())
            return customers
        if mode == "2":
            print(f"\n[OK] Loaded {len(samples)} sample customers from CSV")
            return samples
        if mode == "3":
            show_sample_table(samples)
            pick = ask_number("\nPick sample number: ", as_int=True)
            if 1 <= pick <= len(samples):
                return [samples[pick - 1]]
            print("   Invalid number.")
        print("   Choose 1, 2, or 3 only.")


print("=" * 50)
print("STEP 5: MAKE PREDICTION (CUSTOMER)")
print("=" * 50)

print("\n1. Loading model...")
model = joblib.load("models/customer_prediction_model.pkl")
print("   [OK] Model loaded")

samples = load_sample_data()
show_sample_table(samples)

customers = choose_input_mode(samples)

print("\n2. Data for prediction:")
print(pd.DataFrame(customers))

print("\n3. Running prediction...")
predict_customers(model, customers)

while input("\nPredict again? (y/n): ").strip().lower() == "y":
    customers = choose_input_mode(samples)
    predict_customers(model, customers)

print("\n" + "=" * 50)
print("PREDICTION DONE!")
print("=" * 50)
