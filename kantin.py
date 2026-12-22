# Sumber: disusun sendiri, berangkat dari jawaban Claude Sonnet 5.6 untuk prompt Langkah 2.
# Perubahan: porsi dan harga dipisah ke variabel, menu tertinggi dicari di perulangan yang sama, encoding utf-8
# ISI SENDIRI: ketik program versi akhir di bawah
%%writefile kantin.py
# Sumber: disusun sendiri, berangkat dari jawaban Claude Sonnet 5.6 untuk prompt Langkah 2.
# Perubahan: porsi dan harga dipisah ke variabel, menu tertinggi dicari di perulangan yang sama, encoding utf-8.
import csv
import json

daftar = []
total = 0
tertinggi = {"pendapatan": 0}

with open("kantin.csv", "r", newline="", encoding="utf-8") as f:
    for baris in csv.DictReader(f):
        porsi = int(baris["porsi_terjual"])
        harga = int(baris["harga"])
        pendapatan = porsi * harga
        total = total + pendapatan
        item = {"kode": baris["kode"], "menu": baris["menu"], "pendapatan": pendapatan}
        daftar.append(item)
        if pendapatan > tertinggi["pendapatan"]:
            tertinggi = item
        print(item["kode"], item["menu"], pendapatan)

print("Total pendapatan:", total)

ringkasan = {"total_pendapatan": total, "menu_tertinggi": tertinggi, "rincian": daftar}

with open("ringkasan.json", "w", encoding="utf-8") as f:
    json.dump(ringkasan, f, indent=2, ensure_ascii=False)
