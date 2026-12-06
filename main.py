"""One Perfect Dish: Soto Ayam Lamongan.

Writes the exact recipe entry to /output/entry.txt (UTF-8).
Stdlib only, no network, no dynamic code.
"""

import os

RECIPE_TEXT = """Soto Ayam Lamongan (Jawa Timur)
Bahan: 1 ayam kampung (1 kg), 2 L air, 7 bawang merah, 5 bawang putih, 3 cm kunyit bakar, 4 kemiri sangrai, 1 sdt ketumbar, 1/2 sdt merica, 2 cm jahe, 2 batang sereh, 3 lembar daun jeruk, 2 lembar daun salam, garam. Pelengkap: suwun, koya, taoge, telur rebus, jeruk nipis, kecap manis.
1) Rebus ayam 30 menit api sedang hingga matang; sisihkan 2 L kaldu, goreng ayam hingga kering, lalu suwir.
2) Tumis bumbu halus bersama sereh, daun jeruk, dan daun salam 5 menit api sedang sampai wangi dan kunyit tidak lagi menyengat.
3) Tuang bumbu ke kaldu, didihkan 15 menit api kecil, bumbui garam.
4) Tata suwun, taoge, ayam suwir, dan telur di mangkuk; siram kuah panas, taburi koya, beri kecap dan perasan jeruk nipis.
Kuahnya kuning keemasan, beraroma kunyit dan kemiri sangrai; suwun kenyal bertemu koya yang gurih berpasir, semangkuk hangat yang memaksa nambah."""

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write the recipe text to path as UTF-8 with a trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, RECIPE_TEXT)


if __name__ == "__main__":
    main()
