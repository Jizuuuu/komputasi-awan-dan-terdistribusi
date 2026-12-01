# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

## 1. Studi Kasus

Situs penjualan tiket konser TicketGo mengalami gangguan ketika terjadi lonjakan hingga 1 juta pengguna dalam 1 menit. Kondisi ini dikenal sebagai *thundering herd*, yaitu ketika banyak pengguna mengakses sistem secara bersamaan sehingga server mengalami kelebihan beban.

Pada proyek ini dilakukan simulasi arsitektur cloud yang skalabel menggunakan Docker Compose dan Nginx sebagai Load Balancer. Nginx bertugas mendistribusikan request ke beberapa instance aplikasi agar beban tidak hanya ditangani oleh satu server.

## 2. Implementasi Arsitektur

Arsitektur sistem menggunakan Nginx sebagai Load Balancer yang berada di depan beberapa instance aplikasi.

**Alur sistem:**

Client → Nginx Load Balancer → App Instance → Response ke Client

Setiap instance memiliki ID berbeda yang dikembalikan melalui response aplikasi. Dengan demikian, distribusi request dapat diamati melalui hasil load test.

Teknologi yang digunakan:

| Teknologi | Fungsi |
|---|---|
| Python | Membuat server HTTP dan load test |
| Docker | Menjalankan aplikasi dalam container |
| Docker Compose | Mengelola beberapa container |
| Nginx | Load Balancer |
| ThreadPoolExecutor | Mengirim request secara konkuren |

## 3. Konfigurasi Pengujian

Parameter pengujian yang digunakan:

| Parameter | Nilai |
|---|---:|
| Target URL | http://localhost:8080/ |
| Total request | 300 |
| Concurrency | 30 |
| Waktu pemrosesan aplikasi | 50 ms |
| CPU vertical scaling | 2 core |
| RAM vertical scaling | 1 GB |

## 4. Hasil Pengujian Horizontal Scaling

### 4.1 Horizontal Scaling – 3 Instance

Pada pengujian pertama, aplikasi dijalankan menggunakan tiga instance, yaitu App1, App2, dan App3. Nginx mendistribusikan request ke ketiga instance tersebut.

**Distribusi request:**

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| App1 | 100 | 33,33% |
| App2 | 100 | 33,33% |
| App3 | 100 | 33,33% |
| **Total** | **300** | **100%** |

**Hasil load test:**

| Metrik | Hasil |
|---|---:|
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu pengujian | 1,11 detik |
| Rata-rata latensi | 104,19 ms |
| P95 | 144,59 ms |

**Bukti pengujian:**

![Docker Compose 3 Instance](./bukti/01-docker-compose-3-instance.Fadhil.png)

![Load Test Horizontal 3 Instance](./bukti/02-load-test-horizontal-3-instance.Fadhil%20Rizqi%20A.png)

### 4.2 Horizontal Scaling – 4 Instance

Pada pengujian kedua, dilakukan penambahan satu instance sehingga jumlah keseluruhan menjadi empat, yaitu App1, App2, App3, dan App4.

**Distribusi request:**

| Instance | Jumlah Request | Persentase |
|---|---:|---:|
| App1 | 75 | 25% |
| App2 | 75 | 25% |
| App3 | 75 | 25% |
| App4 | 75 | 25% |
| **Total** | **300** | **100%** |

**Hasil load test utama:**

| Metrik | Hasil |
|---|---:|
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu pengujian | 0,79 detik |
| Rata-rata latensi | 73,58 ms |
| P95 | 99,07 ms |

Pada pengujian tambahan diperoleh total waktu 1,00 detik, rata-rata latensi 93,63 ms, dan P95 174,44 ms.

**Bukti pengujian:**

![Docker Compose 4 Instance](./bukti/03-docker-compose-4-instance.Fadhil.png)

![Load Test Horizontal 4 Instance](./bukti/03-load-test-horizontal-4-instance%20Fadhil.jpeg)

![Load Test Horizontal 4 Instance Tambahan](./bukti/04-load-test-horizontal-4-instance.Fadhil.jpeg)

![Load Test Horizontal 4 Instance Run 2](./bukti/05-load-test-horizontal-4-instance-run2.jpeg)

## 5. Hasil Pengujian Vertical Scaling

Pada pengujian vertical scaling, aplikasi dijalankan menggunakan satu instance dengan batas CPU 2 core dan RAM 1 GB.

**Konfigurasi resource:**

| Resource | Alokasi |
|---|---:|
| Jumlah instance | 1 |
| CPU limit | 2 core |
| Memory limit | 1 GB |

**Hasil load test:**

| Metrik | Hasil |
|---|---:|
| Request berhasil | 300 |
| Request gagal | 0 |
| Total waktu pengujian | 0,65 detik |
| Rata-rata latensi | 60,32 ms |
| P95 | 76,65 ms |

Seluruh request ditangani oleh satu instance, yaitu App1.

**Bukti pengujian:**

![Vertical Scaling 1 Instance](./bukti/05-load-test-vertical-1-instance.Fadhil.png)

## 6. Analisis Horizontal Scaling dan Vertical Scaling

### 6.1 Bukti Distribusi Beban

Berdasarkan hasil load test, Nginx berhasil mendistribusikan request ke beberapa instance aplikasi.

Pada horizontal scaling dengan tiga instance, masing-masing instance menangani 100 request atau 33,33% dari total request. Setelah jumlah instance ditambah menjadi empat, masing-masing instance menangani 75 request atau 25%.

Hal tersebut membuktikan bahwa request tidak hanya ditangani oleh satu instance, melainkan terdistribusi ke seluruh backend yang telah dikonfigurasi.

### 6.2 Perbandingan Horizontal Scaling dan Vertical Scaling

| Skenario | Jumlah Instance | Request Berhasil | Request Gagal | Rata-rata Latensi |
|---|---:|---:|---:|---:|
| Horizontal Scaling | 3 | 300 | 0 | 104,19 ms |
| Horizontal Scaling | 4 | 300 | 0 | 73,58 ms |
| Vertical Scaling | 1 | 300 | 0 | 60,32 ms |

Berdasarkan hasil pengujian, vertical scaling menghasilkan rata-rata latensi paling rendah, yaitu 60,32 ms. Sementara itu, horizontal scaling dengan empat instance menghasilkan rata-rata latensi 73,58 ms, lebih rendah dibandingkan horizontal scaling dengan tiga instance sebesar 104,19 ms.

Vertical scaling meningkatkan kapasitas resource pada satu instance sehingga mampu memberikan performa yang baik pada pengujian ini. Namun, pendekatan tersebut memiliki ketergantungan pada satu instance. Jika instance mengalami kegagalan, layanan dapat ikut terganggu.

Sebaliknya, horizontal scaling membagi beban ke beberapa instance. Pendekatan ini memiliki kelebihan dari sisi redundansi karena instance lain masih dapat melayani request ketika salah satu instance mengalami masalah, selama Load Balancer dapat menangani kegagalan tersebut dengan baik.

Untuk menghadapi fenomena *thundering herd* seperti pada TicketGo, horizontal scaling lebih tangguh dari sisi distribusi beban dan redundansi. Meskipun demikian, vertical scaling menunjukkan latensi yang lebih rendah pada konfigurasi pengujian ini.

Pengujian ini menggunakan 300 request dengan concurrency 30 sehingga belum dapat membuktikan bahwa sistem mampu menangani 1 juta pengguna dalam satu menit.

## 7. Simulasi Kegagalan Instance

Pengujian tambahan dilakukan dengan menghentikan salah satu instance aplikasi, yaitu App2, menggunakan perintah:

```bash
docker stop ticketgo-app2
```

Setelah App2 dihentikan, load test kembali dijalankan untuk mengetahui pengaruhnya terhadap distribusi request dan performa sistem.

**Hasil distribusi request:**

| Instance | Jumlah Request |
|---|---:|
| App1 | 99 |
| App2 | 0 |
| App3 | 100 |
| App4 | 100 |
| **Request berhasil** | **299** |
| **Request gagal** | **1** |

**Hasil performa:**

| Metrik | Hasil |
|---|---:|
| Request berhasil | 299 |
| Request gagal | 1 |
| Total waktu pengujian | 15,42 detik |
| Rata-rata latensi | 1487,05 ms |
| P95 | 14312,10 ms |

Ketika App2 dihentikan, instance tersebut tidak menangani request. Sebagian besar request tetap berhasil diproses oleh instance lainnya, tetapi terdapat satu request yang gagal.

Waktu pengujian dan latensi meningkat dibandingkan pengujian normal. Hal ini menunjukkan bahwa kegagalan salah satu instance dapat memengaruhi performa sistem, terutama ketika Load Balancer masih mencoba meneruskan request ke instance yang sudah tidak tersedia.

Pengujian ini menunjukkan pentingnya mekanisme health check agar instance yang tidak sehat dapat dideteksi dan tidak terus menerima request.

**Bukti pengujian:**

![Load Test Instance Failure](./bukti/06-load-test-instance-failure.Fadhil.png)

## 8. Keterbatasan Simulasi dan Perbandingan dengan Autoscaling Cloud

Simulasi yang dilakukan masih menggunakan scaling manual melalui Docker Compose. Penambahan instance dilakukan dengan mengubah konfigurasi aplikasi dan Nginx, kemudian menjalankan ulang container.

Hal ini berbeda dengan autoscaling pada lingkungan cloud seperti AWS Auto Scaling Group yang dapat menambah atau mengurangi instance secara otomatis berdasarkan metrik yang telah ditentukan.

Beberapa keterbatasan simulasi ini adalah:

1. **Scaling masih manual**

   Penambahan App4 dilakukan dengan mengubah konfigurasi Docker Compose dan Nginx. Sistem belum dapat menambah instance secara otomatis ketika beban meningkat.

2. **Penggunaan sumber daya laptop**

   Pengujian dilakukan menggunakan sumber daya laptop sehingga hasil performa dipengaruhi kemampuan CPU, RAM, dan kondisi perangkat.

3. **Jumlah request terbatas**

   Pengujian hanya menggunakan 300 request dengan concurrency 30. Jumlah tersebut belum merepresentasikan lonjakan 1 juta pengguna dalam satu menit pada studi kasus TicketGo.

4. **Belum menggunakan autoscaling otomatis**

   Sistem belum memiliki mekanisme yang memantau metrik dan menentukan kapan instance harus ditambah atau dikurangi secara otomatis.

### Komponen yang Dibutuhkan untuk Autoscaling

| Komponen | Fungsi |
|---|---|
| Metric Collector | Mengumpulkan metrik seperti CPU, memory, jumlah request, dan latency |
| Auto-scaler | Menentukan kapan instance perlu ditambah atau dikurangi berdasarkan threshold |
| Health Check | Memeriksa kondisi instance dan mendeteksi instance yang tidak sehat |

Agar scaling manual dapat dikembangkan menjadi otomatis, diperlukan beberapa tahapan berikut:

1. Metric Collector mengumpulkan data performa sistem secara berkala.
2. Data metrik dikirimkan kepada Auto-scaler untuk dianalisis.
3. Auto-scaler membandingkan kondisi sistem dengan threshold yang telah ditentukan.
4. Ketika beban meningkat melewati threshold, sistem menambahkan instance baru secara otomatis.
5. Load Balancer memasukkan instance baru yang sehat ke daftar backend.
6. Ketika beban menurun, Auto-scaler dapat mengurangi jumlah instance sesuai kebijakan.
7. Health Check memastikan instance yang bermasalah tidak terus menerima request.

Dengan adanya komponen tersebut, proses scaling dapat berjalan otomatis tanpa harus menambah atau mengurangi instance secara manual. Mekanisme ini memungkinkan kapasitas sistem menyesuaikan perubahan beban pengguna.


## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
