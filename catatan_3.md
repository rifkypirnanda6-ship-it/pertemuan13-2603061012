# Catatan Langkah 3

Angka K02, K04, dan total cocok dengan hitungan tangan?
Ya, cocok. K02 = 648000, K04 = 560000, total = 2630000.

Nama menu K03 di ringkasan.json utuh?
Ya, tertulis "Es Teh – Jumbo", sama seperti di kantin.csv.

Daftar periksa (ada atau tidak ada, baris berapa)
- Berkas dibuka dengan with: ada, baris 10 dan 25
- encoding="utf-8" saat membaca dan menulis: ada, baris 10 (utf-8-sig) dan 25 (utf-8)
- Modul csv, bukan split(","): ada, baris 4 dan 11
- Porsi dan harga diubah dengan int(): ada, baris 12
- ensure_ascii=False pada json.dump: ada, baris 26
