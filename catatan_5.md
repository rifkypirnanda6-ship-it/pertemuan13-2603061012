# Refleksi

1. Apa beda jawaban AI untuk prompt singkat (Langkah 1) dan prompt lengkap (Langkah 2)?
   Bagian prompt mana yang paling mengubah jawabannya?

2. Kekurangan apa pada kode AI yang tidak akan ketahuan tanpa membaca Modul 12 dan
   tanpa menjalankan percobaan di Langkah 3?

Jawaban nya :

1. Kode dari prompt singkat meminta nama berkas lewat input() dan hanya menampilkan data.
   Kode itu belum menghitung pendapatan dan belum membuat ringkasan.json.
   Kode dari prompt lengkap menghitung pendapatan, total, dan menu tertinggi, lalu menyimpannya.
   Bagian yang paling mengubah jawabannya adalah Tugas, karena hasil yang diinginkan disebut dengan jelas.
   
2. Kode AI Langkah 2 sudah memenuhi lima butir daftar periksa, tetapi tidak menangani berkas yang hilang atau data kosong.
   Kalau kantin.csv hanya berisi judul, baris daftar[0] akan menimbulkan error.
   Tanpa percobaan, saya tidak tahu mengapa modul csv, encoding, dan ensure_ascii=False penting.
   Kesalahan seperti itu bisa membuat data salah tanpa memunculkan error.
