# Sumber: jawaban CLAUDE AI untuk prompt Langkah 1
# ISI SENDIRI: tempel kode jawaban AI di bawah
import csv

nama_file = "kantin.csv"

try:
    with open(nama_file, newline="", encoding="utf-8-sig") as f:
        pembaca = csv.DictReader(f)  # baris pertama dianggap judul kolom
        data = list(pembaca)

    print("Kolom:", ", ".join(pembaca.fieldnames or []))
    for nomor, baris in enumerate(data, start=1):
        print(nomor, baris)
    print("Jumlah data:", len(data))

except FileNotFoundError:
    print(f"File '{nama_file}' tidak ditemukan.")
