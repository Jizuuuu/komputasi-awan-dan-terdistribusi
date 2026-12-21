# Jurnal Proses — Tugas 13

## Proses audit

Pada tahap pemeriksaan awal terhadap file bad_app.py, ditemukan beberapa pelanggaran prinsip Twelve-Factor App.

Pelanggaran yang ditemukan meliputi:
- Penggunaan library requests yang belum dideklarasikan dalam file dependency.
- Kredensial database (DATABASE_URL) ditulis langsung di dalam kode.
- Payment API Key (PAYMENT_API_KEY) ditulis secara hardcoded.
- URL payment gateway ditulis langsung di dalam fungsi pengiriman request.
- Penggunaan path lokal /Users/developer-a/foodgo/logs/app.log yang bergantung pada lingkungan komputer developer.

Setelah dilakukan pemeriksaan dan pembahasan ulang, temuan tersebut dikelompokkan berdasarkan tiga faktor utama, yaitu Codebase, Dependencies, dan Config. Selain itu, dipahami bahwa Factor I berkaitan dengan pengelolaan codebase melalui version control dan bukan hanya permasalahan yang terlihat pada isi file Python.

## Proses perbaikan

Dalam proses pembuatan fixed_app.py, terdapat beberapa kendala yang dihadapi, antara lain:

1. Menentukan cara memindahkan konfigurasi database, API Key, dan URL payment gateway dari kode program ke environment variable.
2. Memastikan seluruh konfigurasi wajib tersedia sebelum aplikasi dijalankan.
3. Mengganti pencatatan log yang sebelumnya menggunakan path lokal dengan modul logging yang mengirimkan output ke standard output.
4. Menentukan dependency yang harus dicantumkan dalam requirements.txt beserta versi yang terkunci.
5. Mengatasi kesalahan saat instalasi dependency karena perintah awal dijalankan dari direktori yang tidak sesuai.
6. Menguji validasi konfigurasi dengan menghapus environment variable PAYMENT_API_KEY dan memastikan aplikasi menampilkan pesan kesalahan yang sesuai.

Setelah dilakukan perbaikan dan pengujian, aplikasi berhasil dijalankan ketika seluruh environment variable tersedia. Ketika salah satu konfigurasi wajib dihapus, aplikasi berhasil mendeteksi konfigurasi yang belum diatur melalui pesan ValueError.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 20 Desember 2026 | ChatGPT | Meminta bantuan memahami pengerjaan Tugas 13 dan langkah audit Twelve-Factor App. | Memberikan arahan mengenai tiga faktor yang harus diperiksa dan tahapan pengerjaan. | Mempelajari kembali instruksi dosen dan mencocokkan temuan dengan kode bad_app.py. |
| 20 Desember 2026 | ChatGPT | Meminta panduan perbaikan fixed_app.py dan requirements.txt. | Memberikan contoh penggunaan environment variable, logging, validasi konfigurasi, dan dependency terkunci. | Menerapkan dan menyesuaikan kode pada VS Code, kemudian melakukan pengujian secara mandiri. |
| 20 Desember 2026 | ChatGPT | Meminta bantuan mengatasi error instalasi dependency dan validasi konfigurasi. | Memberikan arahan perbaikan direktori perintah dan cara menguji environment variable. | Menjalankan perintah melalui terminal PowerShell dan memeriksa hasil pengujian. |
