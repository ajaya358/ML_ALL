"""
Run once to create sample RAW files in data/raw/

Creates: Excel, PDF, images, video (.mp4), audio (.wav)
Video/audio: tries small web samples first, then YouTube (if yt-dlp installed)
"""
import math
import shutil
import struct
import subprocess
import wave
from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd

RAW = Path("data/raw")

# Small free sample files (English)
WEB_VIDEO_EN = "https://download.samplelib.com/mp4/sample-5s.mp4"
WEB_VIDEO_TE = "https://www.w3schools.com/html/mov_bbb.mp4"  # second small sample
WEB_AUDIO_EN = "https://download.samplelib.com/mp3/sample-3s.mp3"

# Optional YouTube samples — needs: pip install yt-dlp
# Short clips only (10 seconds). Change URLs if you want.
YOUTUBE_SAMPLES = {
    "sample_english_yt.mp4": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
    "sample_telugu_yt.mp4": "https://www.youtube.com/watch?v=8jPQjjsBbIc",
}
YOUTUBE_CLIP = "*0:00-0:15"  # only first 15 seconds (keeps file small)


def has_ffmpeg():
    """YouTube clips need ffmpeg installed on your PC."""
    return shutil.which("ffmpeg") is not None


def download_file(url, path):
    """Download file from internet. Returns True if OK."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        print(f"   Downloading: {url}")
        urlretrieve(url, path)
        print(f"[OK] {path}")
        return True
    except Exception as e:
        print(f"[FAIL] {url} -> {e}")
        return False


def try_youtube_video(url, out_path):
    """Download short video clip from YouTube (optional, needs yt-dlp + ffmpeg)."""
    if out_path.exists():
        print(f"[OK] {out_path} (already exists)")
        return True
    if not has_ffmpeg():
        print("[SKIP] YouTube video: ffmpeg not installed")
        print("       Install: winget install ffmpeg")
        return False
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "yt-dlp",
            "-f", "mp4[height<=360]/best[ext=mp4]/best",
            "--download-sections", YOUTUBE_CLIP,
            "-o", str(out_path),
            url,
        ]
        print(f"   YouTube: {url}")
        subprocess.run(cmd, check=False)
        if out_path.exists() and out_path.stat().st_size > 1000:
            print(f"[OK] {out_path}")
            return True
        print("[SKIP] YouTube video: download failed")
        return False
    except Exception as e:
        print(f"[SKIP] YouTube video: {e}")
        return False


def try_youtube_audio(url, out_path):
    """Download short audio clip from YouTube (optional, needs yt-dlp + ffmpeg)."""
    if out_path.exists() and out_path.stat().st_size > 1000:
        print(f"[OK] {out_path} (already exists)")
        return True
    if not has_ffmpeg():
        print("[SKIP] YouTube audio: ffmpeg not installed")
        print("       Install: winget install ffmpeg")
        print("       Using sample_telugu.wav tone file instead (already created)")
        return False
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        before = {p.name for p in out_path.parent.glob("*.wav")}
        temp = out_path.with_suffix(".%(ext)s")
        cmd = [
            "yt-dlp",
            "-x",
            "--audio-format", "wav",
            "--download-sections", YOUTUBE_CLIP,
            "-o", str(temp),
            url,
        ]
        print(f"   YouTube audio: {url}")
        subprocess.run(cmd, check=False)
        if out_path.exists() and out_path.stat().st_size > 1000:
            print(f"[OK] {out_path}")
            return True
        # only accept NEW wav files from this download (do not rename old samples)
        new_files = [p for p in out_path.parent.glob("*.wav") if p.name not in before]
        if new_files:
            new_files[0].rename(out_path)
            print(f"[OK] {out_path}")
            return True
        print("[SKIP] YouTube audio: download failed (need ffmpeg)")
        return False
    except Exception as e:
        print(f"[SKIP] YouTube audio: {e}")
        return False


def create_wav(path, seconds=2, freq=440):
    """Create a small temporary .wav file (offline fallback)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rate = 16000
    with wave.open(str(path), "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        for i in range(int(rate * seconds)):
            value = int(32767 * 0.3 * math.sin(2 * math.pi * freq * i / rate))
            f.writeframes(struct.pack("<h", value))
    print(f"[OK] {path} (temporary tone — replace with real audio later)")


def create_excel():
    path = RAW / "excel_data" / "inventory_report.xlsx"
    path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame({
        "Product_ID": ["P001", "P002", "P002", "P003", "P004"],
        "Product_Name": ["Item1", "Item2", "Item2", "Item3", "Item4"],
        "Stock": [100, 50, 50, None, 30],
        "Price": [500, 1200, 1200, 800, None],
        "Supplier": ["Supp1", "Supp2", "Supp2", "Supp3", "Supp4"],
    })
    df.to_excel(path, index=False)
    print(f"[OK] {path}")


def create_pdf():
    path = RAW / "pdf_data" / "sample_notes.pdf"
    path.parent.mkdir(parents=True, exist_ok=True)
    from fpdf import FPDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    for line in [
        "Product return policy notes",
        "",
        "Items can be returned within 30 days.",
        "Items can be returned within 30 days.",
        "Receipt is required for refund.",
    ]:
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(path))
    print(f"[OK] {path}")


def create_images():
    from PIL import Image
    for folder, color in [("cats", (255, 180, 100)), ("dogs", (100, 180, 255))]:
        out_dir = RAW / "images" / folder
        out_dir.mkdir(parents=True, exist_ok=True)
        for i in range(1, 3):
            img = Image.new("RGB", (64, 64), color)
            out = out_dir / f"{folder[:-1]}_{i}.png"
            img.save(out)
            print(f"[OK] {out}")


def create_video():
    """Download small sample videos (English + Telugu label)."""
    print("\n--- VIDEO samples ---")
    out_dir = RAW / "video"
    out_dir.mkdir(parents=True, exist_ok=True)

    samples = {
        "sample_english.mp4": WEB_VIDEO_EN,
        "sample_telugu.mp4": WEB_VIDEO_TE,
    }
    created = []
    for name, url in samples.items():
        path = out_dir / name
        if download_file(url, path):
            created.append(name)

    # Optional: YouTube samples (Telugu / English)
    for name, url in YOUTUBE_SAMPLES.items():
        path = out_dir / name
        if not path.exists():
            try_youtube_video(url, path)
        if path.exists():
            created.append(name)

    # Messy file list for cleaning practice (duplicates + bad names)
    list_path = out_dir / "file_list.txt"
    lines = created + created[:1] + ["", "bad_file.xyz", "not_a_video.txt"]
    list_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] {list_path}")


def create_audio():
    """Download or create sample audio (English + Telugu label)."""
    print("\n--- AUDIO samples ---")
    out_dir = RAW / "audio"
    out_dir.mkdir(parents=True, exist_ok=True)
    created = []

    # Try web MP3 -> save as sample_english.mp3, also make wav fallback
    mp3_path = out_dir / "sample_english.mp3"
    if download_file(WEB_AUDIO_EN, mp3_path):
        created.append(mp3_path.name)

    wav_en = out_dir / "sample_english.wav"
    if not wav_en.exists():
        create_wav(wav_en, seconds=2, freq=440)
    created.append(wav_en.name)

    wav_te = out_dir / "sample_telugu.wav"
    if not wav_te.exists():
        create_wav(wav_te, seconds=2, freq=330)
    created.append(wav_te.name)

    # Optional: YouTube audio
    yt_te = out_dir / "sample_telugu_yt.wav"
    if not yt_te.exists():
        url = YOUTUBE_SAMPLES.get("sample_telugu_yt.mp4")
        if url:
            try_youtube_audio(url, yt_te)
    if yt_te.exists():
        created.append(yt_te.name)

    list_path = out_dir / "file_list.txt"
    lines = created + created[:1] + ["", "broken.mp3", "bad_file.txt"]
    list_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] {list_path}")


if __name__ == "__main__":
    create_excel()
    create_pdf()
    create_images()
    create_video()
    create_audio()
    print("\nDone. Now run: python all_data_cleaning.py")
    if not has_ffmpeg():
        print("\nNote: YouTube clips skipped — install ffmpeg:")
        print("  winget install ffmpeg")
    else:
        print("Tip: YouTube samples need yt-dlp + ffmpeg")
