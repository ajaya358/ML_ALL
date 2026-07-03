import pandas as pd  # tables: CSV, Excel
import json          # JSON files
import os            # folders and paths
import shutil        # copy image files
from pathlib import Path

# --- folders ---
RAW = Path("data/raw")
PROCESSED = Path("data/processed")


def ensure_folders():
    for name in ["csv", "excel", "json", "txt", "pdf", "images", "video", "audio"]:
        (PROCESSED / name).mkdir(parents=True, exist_ok=True)


# 1. CSV — table: remove duplicate rows + empty cells
def clean_csv():
    print("\n[1] CSV")
    for filename in ["customer_data.csv", "sales_data.csv"]:
        raw_path = RAW / "csv_data" / filename
        df = pd.read_csv(raw_path)
        before = len(df)
        df = df.drop_duplicates().dropna()
        out = PROCESSED / "csv" / f"cleaned_{filename}"
        df.to_csv(out, index=False)
        print(f"   {filename}: {before} -> {len(df)} rows -> {out}")


# 2. EXCEL — same as CSV (table data)
def clean_excel():
    print("\n[2] EXCEL")
    raw_path = RAW / "excel_data" / "inventory_report.xlsx"
    if not raw_path.exists():
        print("   [SKIP] inventory_report.xlsx not found — run setup_raw_samples.py first")
        return
    df = pd.read_excel(raw_path)
    before = len(df)
    df = df.drop_duplicates().dropna()
    out = PROCESSED / "excel" / "cleaned_inventory.csv"
    df.to_csv(out, index=False)
    print(f"   inventory: {before} -> {len(df)} rows -> {out}")


# 3. JSON — remove duplicate records + rows with null price
def clean_json():
    print("\n[3] JSON")
    raw_path = RAW / "json_data" / "products.json"
    with open(raw_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    df = pd.DataFrame(data["products"])
    before = len(df)
    df = df.drop_duplicates().dropna(subset=["price"])
    out = PROCESSED / "json" / "cleaned_products.csv"
    df.to_csv(out, index=False)
    print(f"   products: {before} -> {len(df)} rows -> {out}")


# 4. TXT — remove blank lines + extra spaces
def clean_txt():
    print("\n[4] TXT")
    raw_path = RAW / "txt_data" / "notes.txt"
    lines = raw_path.read_text(encoding="utf-8").splitlines()
    before = len(lines)
    cleaned = []
    seen = set()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line in seen:
            continue
        seen.add(line)
        cleaned.append(line)
    out = PROCESSED / "txt" / "cleaned_notes.txt"
    out.write_text("\n".join(cleaned) + "\n", encoding="utf-8")
    print(f"   notes: {before} lines -> {len(cleaned)} lines -> {out}")


# 5. PDF — extract text, then clean like TXT
def clean_pdf():
    print("\n[5] PDF")
    raw_path = RAW / "pdf_data" / "sample_notes.pdf"
    if not raw_path.exists():
        print("   [SKIP] sample_notes.pdf not found — run setup_raw_samples.py first")
        return
    try:
        from pypdf import PdfReader
    except ImportError:
        print("   [SKIP] install pypdf: pip install pypdf")
        return
    reader = PdfReader(str(raw_path))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    out = PROCESSED / "pdf" / "extracted_notes.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"   pdf text -> {len(lines)} lines -> {out}")


# 6. IMAGES — copy valid images + save manifest CSV
def clean_images():
    print("\n[6] IMAGES")
    valid_ext = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
    rows = []
    out_dir = PROCESSED / "images"
    for folder in ["cats", "dogs"]:
        src_dir = RAW / "images" / folder
        if not src_dir.exists():
            continue
        (out_dir / folder).mkdir(parents=True, exist_ok=True)
        for file in src_dir.iterdir():
            if file.suffix.lower() not in valid_ext:
                continue
            dest = out_dir / folder / file.name
            shutil.copy2(file, dest)
            rows.append({"folder": folder, "file": file.name, "status": "ok"})
    df = pd.DataFrame(rows)
    out = PROCESSED / "images" / "image_manifest.csv"
    df.to_csv(out, index=False)
    print(f"   images: {len(df)} files -> {out}")


# 7. VIDEO — copy valid .mp4 files + clean file_list.txt
def clean_video():
    print("\n[7] VIDEO")
    src_dir = RAW / "video"
    out_dir = PROCESSED / "video"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    seen = set()

    # real video files in raw/video/
    for file in sorted(src_dir.glob("*.mp4")):
        if file.name in seen:
            continue
        seen.add(file.name)
        dest = out_dir / file.name
        shutil.copy2(file, dest)
        lang = "telugu" if "telugu" in file.name.lower() else "english"
        rows.append({"video_file": file.name, "language": lang, "status": "ok"})

    # also read messy file_list.txt
    list_path = src_dir / "file_list.txt"
    if list_path.exists():
        for name in list_path.read_text(encoding="utf-8").splitlines():
            name = name.strip()
            if not name.endswith(".mp4") or name in seen:
                continue
            seen.add(name)
            src = src_dir / name
            if src.exists():
                shutil.copy2(src, out_dir / name)
            lang = "telugu" if "telugu" in name.lower() else "english"
            rows.append({"video_file": name, "language": lang, "status": "ok" if src.exists() else "missing"})

    df = pd.DataFrame(rows)
    out = out_dir / "video_manifest.csv"
    df.to_csv(out, index=False)
    print(f"   videos: {len(df)} listed -> {out}")


# 8. AUDIO — copy valid .wav files + clean file_list.txt
def clean_audio():
    print("\n[8] AUDIO")
    src_dir = RAW / "audio"
    out_dir = PROCESSED / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    seen = set()

    for file in sorted(src_dir.glob("*.wav")):
        if file.name in seen:
            continue
        seen.add(file.name)
        dest = out_dir / file.name
        shutil.copy2(file, dest)
        lang = "telugu" if "telugu" in file.name.lower() else "english"
        rows.append({"audio_file": file.name, "language": lang, "status": "ok"})

    list_path = src_dir / "file_list.txt"
    if list_path.exists():
        for name in list_path.read_text(encoding="utf-8").splitlines():
            name = name.strip()
            if not name.endswith(".wav") or name in seen:
                continue
            seen.add(name)
            src = src_dir / name
            if src.exists():
                shutil.copy2(src, out_dir / name)
            lang = "telugu" if "telugu" in name.lower() else "english"
            rows.append({"audio_file": name, "language": lang, "status": "ok" if src.exists() else "missing"})

    df = pd.DataFrame(rows)
    out = out_dir / "audio_manifest.csv"
    df.to_csv(out, index=False)
    print(f"   audio: {len(df)} listed -> {out}")


if __name__ == "__main__":
    print("=" * 50)
    print("DATA CLEANING — ALL TYPES")
    print("=" * 50)
    ensure_folders()
    clean_csv()
    clean_excel()
    clean_json()
    clean_txt()
    clean_pdf()
    clean_images()
    clean_video()
    clean_audio()
    print("\n" + "=" * 50)
    print("ALL CLEANING DONE — check data/processed/")
    print("Next: train model on CSV customer data (02_train_model.py)")
    print("=" * 50)
