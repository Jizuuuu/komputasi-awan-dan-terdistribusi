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
- Total request: 300.
- Concurrency: 30.
- Distribusi request per instance:
  - App1: 75 request (25%).
  - App2: 75 request (25%).
  - App3: 75 request (25%).
  - App4: 75 request (25%).
- Request berhasil: 300.
- Request gagal: 0.
- Total waktu pengujian: 1,00 detik.
- Rata-rata latensi: 93,63 ms.
- Latensi P95: 174,44 ms.

## Hasil Vertical Scaling (1 instance besar)

- Jumlah instance: 1.
- Batas CPU: 2 CPU.
- Batas memori: 1 GB.
- Total request: 300.
- Request berhasil: 300.
- Request gagal: 0.
- Total waktu pengujian: 0,65 detik.
- Rata-rata latensi: 60,32 ms.
- Latensi P95: 76,65 ms.

Perbandingan:
- Vertical scaling menghasilkan waktu pengujian lebih cepat dibandingkan horizontal scaling pada eksperimen ini.
- Namun, seluruh request pada vertical scaling ditangani oleh satu instance sehingga memiliki ketergantungan pada satu container.
- Horizontal scaling membagi beban ke beberapa instance sehingga lebih memungkinkan untuk mempertahankan layanan ketika salah satu instance mengalami gangguan.

## Pengujian Ketika Satu Instance Dimatikan

- Container yang dimatikan: app2.
- Perintah: docker stop ticketgo-app2.
- Total request: 300.
- Concurrency: 30.
- Distribusi request:
  - App1: 99 request (33%).
  - App2: 0 request.
  - App3: 100 request (33,33%).
  - App4: 100 request (33,33%).
- Request berhasil: 299.
- Request gagal: 1.
- Total waktu pengujian: 15,42 detik.
- Rata-rata latensi: 1.487,05 ms.
- Latensi P95: 14.312,10 ms.

Hasil menunjukkan bahwa ketika app2 dimatikan, Nginx masih dapat melayani sebagian besar request melalui instance lainnya. Namun, terdapat satu request gagal dan peningkatan latensi selama pengujian.

## Log Penggunaan AI (Level 2)

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 29 November 2026 | ChatGPT | Meminta penjelasan konsep horizontal scaling, vertical scaling, dan load balancing. | Memahami perbedaan metode scaling dan fungsi load balancer. | Digunakan untuk memahami konsep sebelum melakukan implementasi dan pengujian. |
| 29 November 2026 | ChatGPT | Meminta bantuan memahami hasil pengujian distribusi request dan kegagalan instance. | Mendapatkan arahan untuk membaca distribusi request, latensi, dan request gagal. | Hasil eksperimen diperoleh sendiri melalui Docker dan load_test.py, kemudian dianalisis berdasarkan hasil terminal. |
