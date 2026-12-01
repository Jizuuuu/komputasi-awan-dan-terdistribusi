# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Menggunakan Nginx sebagai Load Balancer dengan metode Round Robin.
- Mengonfigurasi upstream untuk menghubungkan Nginx dengan instance app1, app2, dan app3.
- Menambahkan app4 untuk simulasi scale-up horizontal.
- Kendala saat konfigurasi upstream: Pada awalnya konfigurasi docker-compose.yml masih menggunakan konfigurasi vertical scaling sehingga container yang berjalan hanya satu instance. Kendala diperbaiki dengan mengganti konfigurasi menjadi empat instance dan menyesuaikan nginx.conf.
- Setelah konfigurasi diperbaiki, seluruh empat instance dan Nginx berhasil berjalan.

## Hasil Load Test Horizontal (3 instance)
- Total request: 300.
- Concurrency: 30.
- Distribusi request per instance:
  - App1: 100 request (33,33%).
  - App2: 100 request (33,33%).
  - App3: 100 request (33,33%).
- Request berhasil: 300.
- Request gagal: 0.
- Total waktu pengujian: 1,11 detik.
- Rata-rata latensi: 104,19 ms.
- Latensi P95: 144,59 ms.

## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: ...

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
