#!/usr/bin/env python3
"""
Konversi foto (JPG/PNG/HEIC*/WEBP) menjadi WebP siap pakai untuk website.

Cara pakai:
  1. Simpan foto-foto dari Instagram ke folder  foto-asli/  (di root project).
     - Foto bernama  logo.*  akan dijadikan  assets/img/logo.webp
     - Foto lain diurutkan berdasarkan nama file:
         foto ke-1  -> assets/img/hero.webp       (foto utama / banner)
         foto ke-2  -> assets/img/tubing-01.webp
         ...
         foto ke-13 -> assets/img/tubing-12.webp
       Tips: beri nama 01.jpg, 02.jpg, ... agar urutannya sesuai keinginan.
  2. Jalankan:  python3 tools/convert_to_webp.py
     (butuh Pillow:  pip3 install pillow)

*HEIC butuh paket tambahan pillow-heif.
"""
from pathlib import Path
import sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow belum terpasang. Jalankan: pip3 install pillow")

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "foto-asli"
OUT = ROOT / "assets" / "img"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".bmp", ".tiff"}

try:  # optional HEIC support
    from pillow_heif import register_heif_opener  # type: ignore
    register_heif_opener()
except Exception:
    pass


def save_webp(src: Path, dst: Path, max_side: int, quality: int = 80) -> None:
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        im.thumbnail((max_side, max_side), Image.LANCZOS)
        im.save(dst, "WEBP", quality=quality, method=6)
    print(f"  {src.name:30s} -> {dst.relative_to(ROOT)}  ({dst.stat().st_size // 1024} KB)")


def main() -> None:
    if not SRC.exists():
        sys.exit(f"Folder {SRC} tidak ditemukan. Buat folder itu dan isi dengan foto.")
    OUT.mkdir(parents=True, exist_ok=True)

    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() in EXT)
    logo = next((p for p in files if p.stem.lower() == "logo"), None)
    photos = [p for p in files if p is not logo]

    if not files:
        sys.exit("Tidak ada foto di folder sumber.")

    print(f"Mengonversi {len(files)} foto dari {SRC} ...")
    if logo:
        save_webp(logo, OUT / "logo.webp", 256, 85)

    names = ["hero"] + [f"tubing-{i:02d}" for i in range(1, 13)]
    for i, p in enumerate(photos):
        name = names[i] if i < len(names) else f"extra-{i - len(names) + 1:02d}"
        save_webp(p, OUT / f"{name}.webp", 1920 if name == "hero" else 1400)

    if len(photos) < len(names):
        print(f"\nCatatan: website memakai {len(names)} foto; baru {len(photos)} yang diganti.")
    print("Selesai ✔")


if __name__ == "__main__":
    main()
