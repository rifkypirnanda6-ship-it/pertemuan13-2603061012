# Catatan Langkah 1

Alat AI dan versinya: Claude Sonnet 5.6

Hitungan tangan
- Pendapatan K02: 36 x 18000 = 648000
- Pendapatan K04: 28 x 20000 = 560000
- Total kelima menu: 2630000

Nama kolom yang dipakai AI, dan dari mana asalnya:
AI tidak menulis nama kolom di kodenya. Kolom kode, menu, 
porsi_terjual, dan harga dibaca otomatis oleh csv.DictReader dari baris pertama kantin.csv.

Yang terjadi saat kode AI dijalankan pada kantin.csv:
Program awalnya meminta nama file lewat input(), lalu saya ganti dengan nama file langsung. 
Sempat muncul pesan file tidak ditemukan karena titik dua dan spasi masih ikut di nama file. 
Setelah dihapus, program menampilkan nama kolom, 5 baris data, dan jumlah data 5. 
Program belum menghitung pendapatan dan belum membuat ringkasan.json.
