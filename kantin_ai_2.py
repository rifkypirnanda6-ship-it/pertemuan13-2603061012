# Sumber: jawaban Claude Sonnet 5.6 untuk prompt Langkah 2, tanpa perubahan
# ISI SENDIRI: tempel kode jawaban AI di bawah

import csv
import json

daftar = []
total = 0

with open("kantin.csv", newline="", encoding="utf-8-sig") as f:
    for baris in csv.DictReader(f):
        pendapatan = int(baris["porsi_terjual"]) * int(baris["harga"])
        total = total + pendapatan
        daftar.append({"kode": baris["kode"], "menu": baris["menu"],
                       "pendapatan": pendapatan})

tertinggi = daftar[0]
for item in daftar:
    if item["pendapatan"] > tertinggi["pendapatan"]:
        tertinggi = item

ringkasan = {"jumlah_menu": len(daftar), "total_pendapatan": total,
             "menu_tertinggi": tertinggi, "rincian": daftar}

with open("ringkasan.json", "w", encoding="utf-8") as f:
    json.dump(ringkasan, f, indent=2, ensure_ascii=False)

for item in daftar:
    print(item["kode"], item["menu"], item["pendapatan"])
print("Total pendapatan:", total)
print("Menu tertinggi:", tertinggi["menu"])
