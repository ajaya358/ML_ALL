"""
Run ONE file → train models for ALL processed data types.
Saves each model to models/

Level: beginner — uses RandomForest + simple features (not deep learning)
"""
import os
import wave
from pathlib import Path

import joblib
import pandas as pd
from PIL import Image
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

MODELS_DIR = Path("models")
PROCESSED = Path("data/processed")
RAW = Path("data/raw")
MODELS_DIR.mkdir(exist_ok=True)


def save_model(obj, filename):
    path = MODELS_DIR / filename
    joblib.dump(obj, path)
    print(f"   [OK] Saved: {path}")


def split_or_use_all(X, y, min_rows=5):
    if len(X) < min_rows:
        return X, X.iloc[:0], y, y.iloc[:0]
    return train_test_split(X, y, test_size=0.2, random_state=42)


def find_media_file(folder, filename):
    """Look in processed first, then raw."""
    for base in [PROCESSED / folder, RAW / folder]:
        path = base / filename
        if path.exists():
            return path
    return None


# --- 1. CUSTOMER (CSV) ---
def train_customer():
    print("\n[1] CUSTOMER (CSV)")
    df = pd.read_csv(PROCESSED / "csv/cleaned_customer_data.csv")
    df["gender_encoded"] = df["gender"].map({"Male": 0, "Female": 1})
    X = df[["age", "gender_encoded", "income", "purchase_amount", "loyalty_years"]]
    y = df["will_buy_again"]
    X_train, X_test, y_train, y_test = split_or_use_all(X, y)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    if len(X_test) > 0:
        print(f"   Accuracy: {accuracy_score(y_test, model.predict(X_test)) * 100:.1f}%")
    else:
        print(f"   Trained on {len(X_train)} rows")
    save_model(model, "customer_prediction_model.pkl")


# --- 2. SALES (CSV) ---
def train_sales():
    print("\n[2] SALES (CSV)")
    df = pd.read_csv(PROCESSED / "csv/cleaned_sales_data.csv")
    if len(df) < 2:
        print("   [SKIP] not enough rows")
        return
    X = df[["price", "quantity_sold"]]
    y = df["revenue"]
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(df)} rows — predicts revenue")
    save_model(model, "sales_revenue_model.pkl")


# --- 3. INVENTORY (EXCEL) ---
def train_inventory():
    print("\n[3] INVENTORY (EXCEL)")
    df = pd.read_csv(PROCESSED / "excel/cleaned_inventory.csv")
    if len(df) < 2:
        print("   [SKIP] not enough rows")
        return
    df["supplier_code"] = df["Supplier"].astype("category").cat.codes
    X = df[["Stock", "supplier_code"]]
    y = df["Price"]
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(df)} rows — predicts price")
    save_model(model, "inventory_price_model.pkl")


# --- 4. PRODUCTS (JSON) ---
def train_products():
    print("\n[4] PRODUCTS (JSON)")
    df = pd.read_csv(PROCESSED / "json/cleaned_products.csv")
    if len(df) < 2:
        print("   [SKIP] not enough rows")
        return
    X = df[["price"]]
    y = df["in_stock"].map({True: 1, False: 0, "True": 1, "False": 0})
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(df)} rows — predicts in_stock")
    save_model(model, "products_stock_model.pkl")


# --- 5. TXT — text lines → positive/negative feedback ---
def train_txt():
    print("\n[5] TXT (text classifier)")
    path = PROCESSED / "txt/cleaned_notes.txt"
    if not path.exists():
        print("   [SKIP] file not found")
        return
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(lines) < 2:
        print("   [SKIP] not enough lines")
        return
    # label: 1 = positive feedback, 0 = other
    y = pd.Series([1 if any(w in t.lower() for w in ["likes", "buy again"]) else 0 for t in lines])
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(lines)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(lines)} text lines — predicts positive feedback")
    save_model({"model": model, "vectorizer": vectorizer}, "txt_feedback_model.pkl")


# --- 6. PDF — extracted text → policy line or not ---
def train_pdf():
    print("\n[6] PDF (text classifier)")
    path = PROCESSED / "pdf/extracted_notes.txt"
    if not path.exists():
        print("   [SKIP] file not found")
        return
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(lines) < 2:
        print("   [SKIP] not enough lines")
        return
    y = pd.Series([1 if any(w in t.lower() for w in ["return", "refund"]) else 0 for t in lines])
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(lines)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(lines)} text lines — predicts policy line")
    save_model({"model": model, "vectorizer": vectorizer}, "pdf_policy_model.pkl")


# --- 7. IMAGES — simple pixel features → cats vs dogs ---
def train_images():
    print("\n[7] IMAGES (cats vs dogs)")
    manifest = PROCESSED / "images/image_manifest.csv"
    if not manifest.exists():
        print("   [SKIP] manifest not found — run all_data_cleaning.py")
        return

    df = pd.read_csv(manifest)
    rows, labels = [], []
    for _, row in df.iterrows():
        img_path = find_media_file(f"images/{row['folder']}", row["file"])
        if img_path is None:
            img_path = RAW / "images" / row["folder"] / row["file"]
        if not img_path.exists():
            continue
        img = Image.open(img_path).convert("RGB")
        w, h = img.size
        pixels = list(img.resize((8, 8)).getdata())
        mean_r = sum(p[0] for p in pixels) / len(pixels)
        mean_g = sum(p[1] for p in pixels) / len(pixels)
        mean_b = sum(p[2] for p in pixels) / len(pixels)
        rows.append({"width": w, "height": h, "mean_r": mean_r, "mean_g": mean_g, "mean_b": mean_b})
        labels.append(0 if row["folder"] == "cats" else 1)

    if len(rows) < 2:
        print("   [SKIP] no image files found — run setup_raw_samples.py")
        return

    X = pd.DataFrame(rows)
    y = pd.Series(labels)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(rows)} images — predicts cats(0) vs dogs(1)")
    save_model(model, "image_cat_dog_model.pkl")


# --- 8. VIDEO — file features → english vs telugu ---
def train_video():
    print("\n[8] VIDEO (language from file)")
    manifest = PROCESSED / "video/video_manifest.csv"
    if not manifest.exists():
        print("   [SKIP] manifest not found")
        return

    df = pd.read_csv(manifest)
    rows, labels = [], []
    for _, row in df.iterrows():
        fpath = find_media_file("video", row["video_file"])
        size_kb = fpath.stat().st_size / 1024 if fpath else 0
        name = row["video_file"]
        rows.append({
            "size_kb": size_kb,
            "name_len": len(name),
            "has_yt": int("yt" in name.lower()),
        })
        labels.append(0 if row["language"] == "english" else 1)

    if len(rows) < 2:
        print("   [SKIP] not enough video rows")
        return

    X = pd.DataFrame(rows)
    y = pd.Series(labels)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(rows)} videos — predicts english(0) vs telugu(1)")
    save_model(model, "video_language_model.pkl")


# --- 9. AUDIO — wav features → english vs telugu ---
def train_audio():
    print("\n[9] AUDIO (language from file)")
    manifest = PROCESSED / "audio/audio_manifest.csv"
    if not manifest.exists():
        print("   [SKIP] manifest not found")
        return

    df = pd.read_csv(manifest)
    rows, labels = [], []
    for _, row in df.iterrows():
        if row.get("status") == "missing":
            continue
        fpath = find_media_file("audio", row["audio_file"])
        if fpath and fpath.suffix.lower() == ".wav":
            with wave.open(str(fpath), "r") as w:
                duration = w.getnframes() / w.getframerate()
                rows.append({
                    "duration_sec": duration,
                    "sample_rate": w.getframerate(),
                    "channels": w.getnchannels(),
                })
                labels.append(0 if row["language"] == "english" else 1)
        elif fpath:
            rows.append({
                "duration_sec": 0,
                "sample_rate": 0,
                "channels": 0,
                "size_kb": fpath.stat().st_size / 1024,
            })
            labels.append(0 if row["language"] == "english" else 1)

    if len(rows) < 2:
        print("   [SKIP] not enough audio files — run setup_raw_samples.py")
        return

    X = pd.DataFrame(rows)
    y = pd.Series(labels)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    print(f"   Trained on {len(rows)} audio files — predicts english(0) vs telugu(1)")
    save_model(model, "audio_language_model.pkl")


if __name__ == "__main__":
    print("=" * 50)
    print("TRAIN ALL MODELS — ALL 9 TYPES")
    print("=" * 50)

    train_customer()
    train_sales()
    train_inventory()
    train_products()
    train_txt()
    train_pdf()
    train_images()
    train_video()
    train_audio()

    print("\n" + "=" * 50)
    print("ALL TRAINING DONE!")
    print("=" * 50)
    print("\nModels saved:")
    for f in sorted(MODELS_DIR.glob("*.pkl")):
        print(f"   - {f.name}")
    print("\nNext: run 06_predict_all_models.py")
