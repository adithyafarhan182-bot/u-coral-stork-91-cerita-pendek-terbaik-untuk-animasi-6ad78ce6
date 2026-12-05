#!/usr/bin/env python3
"""Entry make.fun: satu cerita pendek Bahasa Indonesia untuk animasi AI.

Menulis cerita ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Cerita: 1-1000 karakter UTF-8, sesuai gate bounty.
"""
import os

STORY = """Botol Hujan Terakhir

Di rumah panggung tepi sawah retak, Kakek Samin menyimpan hujan dalam botol kaca berlabel tahun, tiap botol berpendar beda warna: biru hujan pernikahannya, hijau hujan panen pertama, emas hujan saat istrinya, Laras, tertawa menari di pematang.

Delapan bulan langit kosong. Sumur kering, padi menguning, dan cucunya, Nia, berbaju merah berkepang dua, berhenti bertanya kapan hujan turun. Malam itu Kakek mengambil botol emas, yang tak pernah dibuka sejak Laras meninggal.

Tutup gabus terlepas. Hujan tidak jatuh, melainkan naik seperti kunang-kunang, memenuhi rumah cahaya emas. Di antara tetes bercahaya, Laras muda menari, roknya berputar, tangannya meraih tangan Kakek. Ia ikut menari; kaki rentanya kembali ringan.

Kakek membuka semua jendela. Hujan emas mengalir keluar membasahi sawah, tunas hijau bermunculan mengikuti jejak tetesnya. Nia berlari di pematang tertawa, persis tawa Laras dulu.

Botol itu kosong kini. Tetapi tiap Nia tertawa, Kakek mendengar hujan.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"panjang cerita {len(text)} di luar 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
