"""
Predict using ALL trained models (pairs with 04_train_all_models.py)
Run first: python 04_train_all_models.py
"""
import wave
from pathlib import Path

import joblib
import pandas as pd
from PIL import Image

MODELS = Path("models")
PROCESSED = Path("data/processed")
RAW = Path("data/raw")


def load_model(name):
    path = MODELS / name
    if not path.exists():
        print(f"   [SKIP] {name} not found — run 04_train_all_models.py")
        return None
    return joblib.load(path)


def find_media(folder, filename):
    for base in [PROCESSED / folder, RAW / folder]:
        p = base / filename
        if p.exists():
            return p
    return None


def image_features(img_path):
    img = Image.open(img_path).convert("RGB")
    w, h = img.size
    pixels = list(img.resize((8, 8)).getdata())
    return pd.DataFrame([{
        "width": w, "height": h,
        "mean_r": sum(p[0] for p in pixels) / len(pixels),
        "mean_g": sum(p[1] for p in pixels) / len(pixels),
        "mean_b": sum(p[2] for p in pixels) / len(pixels),
    }])


print("=" * 50)
print("STEP 6: PREDICT ALL MODELS")
print("=" * 50)

# [1] CUSTOMER
print("\n[1] CUSTOMER")
model = load_model("customer_prediction_model.pkl")
if model:
    row = pd.DataFrame([{
        "age": 30, "gender_encoded": 0, "income": 70000,
        "purchase_amount": 28000, "loyalty_years": 4,
    }])
    pred = model.predict(row)[0]
    conf = max(model.predict_proba(row)[0]) * 100
    print("   Sample: Rahul, age 30, income 70000")
    print(f"   -> Will Buy Again: {'YES' if pred == 1 else 'NO'} ({conf:.0f}%)")

# [2] SALES
print("\n[2] SALES")
model = load_model("sales_revenue_model.pkl")
if model:
    row = pd.DataFrame([{"price": 1000, "quantity_sold": 25}])
    rev = model.predict(row)[0]
    print("   Sample: price 1000, quantity 25")
    print(f"   -> Predicted revenue: {rev:,.0f}")

# [3] INVENTORY
print("\n[3] INVENTORY")
model = load_model("inventory_price_model.pkl")
if model:
    row = pd.DataFrame([{"Stock": 80, "supplier_code": 1}])
    price = model.predict(row)[0]
    print("   Sample: stock 80, supplier_code 1")
    print(f"   -> Predicted price: {price:,.0f}")

# [4] PRODUCTS
print("\n[4] PRODUCTS")
model = load_model("products_stock_model.pkl")
if model:
    row = pd.DataFrame([{"price": 5000}])
    pred = model.predict(row)[0]
    print("   Sample: price 5000")
    print(f"   -> In stock: {'YES' if pred == 1 else 'NO'}")

# [5] TXT
print("\n[5] TXT")
bundle = load_model("txt_feedback_model.pkl")
if bundle:
    text = "Customer likes fast delivery very much"
    X = bundle["vectorizer"].transform([text])
    pred = bundle["model"].predict(X)[0]
    print(f"   Sample text: {text}")
    print(f"   -> Positive feedback: {'YES' if pred == 1 else 'NO'}")

# [6] PDF
print("\n[6] PDF")
bundle = load_model("pdf_policy_model.pkl")
if bundle:
    text = "Receipt is required for refund"
    X = bundle["vectorizer"].transform([text])
    pred = bundle["model"].predict(X)[0]
    print(f"   Sample text: {text}")
    print(f"   -> Policy line: {'YES' if pred == 1 else 'NO'}")

# [7] IMAGES
print("\n[7] IMAGES")
model = load_model("image_cat_dog_model.pkl")
if model:
    img_path = find_media("images/cats", "cat_1.png") or find_media("images/dogs", "dog_1.png")
    if img_path:
        X = image_features(img_path)
        pred = model.predict(X)[0]
        print(f"   Sample image: {img_path.name}")
        print(f"   -> Cat(0) or Dog(1): {'DOG' if pred == 1 else 'CAT'}")
    else:
        print("   [SKIP] no sample image — run setup_raw_samples.py")

# [8] VIDEO
print("\n[8] VIDEO")
model = load_model("video_language_model.pkl")
if model:
    row = pd.DataFrame([{"size_kb": 500, "name_len": 18, "has_yt": 0}])
    pred = model.predict(row)[0]
    print("   Sample: english-style video file")
    print(f"   -> Language: {'TELUGU' if pred == 1 else 'ENGLISH'}")

# [9] AUDIO
print("\n[9] AUDIO")
model = load_model("audio_language_model.pkl")
if model:
    wav = find_media("audio", "sample_english.wav")
    if wav and wav.suffix.lower() == ".wav":
        with wave.open(str(wav), "r") as w:
            row = pd.DataFrame([{
                "duration_sec": w.getnframes() / w.getframerate(),
                "sample_rate": w.getframerate(),
                "channels": w.getnchannels(),
            }])
        pred = model.predict(row)[0]
        print(f"   Sample audio: {wav.name}")
        print(f"   -> Language: {'TELUGU' if pred == 1 else 'ENGLISH'}")
    else:
        print("   [SKIP] no sample wav — run setup_raw_samples.py")

print("\n" + "=" * 50)
print("ALL PREDICTIONS DONE!")
print("=" * 50)
print("\nPhase 0 complete: raw -> clean -> train -> predict")
