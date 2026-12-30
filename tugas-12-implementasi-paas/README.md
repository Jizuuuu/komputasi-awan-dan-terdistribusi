# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

##  Analisis 

## 1. URL Aplikasi

Aplikasi FoodGo berhasil dideploy dan dapat diakses melalui alamat berikut:

*Halaman utama:*

https://fadhilrizqadiyatma.pythonanywhere.com/

*Health Check API:*

https://fadhilrizqadiyatma.pythonanywhere.com/health

Endpoint /health memberikan respons JSON yang berisi status aplikasi dan timestamp server. Hasil pengujian menunjukkan status ok.

## 2. Fitur Aplikasi

Aplikasi FoodGo memiliki dua endpoint utama:

| Endpoint | Fungsi |
|---|---|
| / | Menampilkan nama aplikasi, nama kelompok, waktu server, dan status aplikasi. |
| /health | Menampilkan status kesehatan aplikasi dalam format JSON beserta timestamp. |

## 3. Implementasi dan Deployment

Tahapan implementasi yang dilakukan:

1. Melengkapi template aplikasi Flask pada file app.py.
2. Menambahkan nama kelompok ZZEYF FAMS.
3. Mengimplementasikan halaman utama dan endpoint /health.
4. Menambahkan Flask dan Gunicorn pada requirements.txt.
5. Melakukan pengujian aplikasi secara lokal melalui VS Code.
6. Membuat akun PythonAnywhere menggunakan paket Beginner/Free.
7. Mengunggah file aplikasi ke PythonAnywhere.
8. Membuat virtual environment Python 3.11 dan menginstal seluruh dependensi.
9. Mengatur konfigurasi WSGI untuk menghubungkan aplikasi Flask dengan server PythonAnywhere.
10. Melakukan reload dan pengujian aplikasi melalui URL publik.

## 4. Analisis Shared Responsibility

Dalam implementasi PaaS, terdapat pembagian tanggung jawab antara pengembang aplikasi dan penyedia platform.

| Aspek | Tanggung Jawab Pengembang | Tanggung Jawab Platform |
|---|---|---|
| Kode aplikasi | Menulis, mengembangkan, dan memperbaiki kode Flask. | Menyediakan lingkungan untuk menjalankan aplikasi. |
| Library aplikasi | Menentukan dan mengelola dependensi Flask dan Gunicorn. | Menyediakan dukungan runtime Python. |
| Sistem operasi | Tidak mengelola sistem operasi server. | Mengelola dan memelihara sistem operasi infrastruktur. |
| Keamanan server | Menjaga keamanan kode dan dependensi aplikasi. | Mengelola keamanan infrastruktur dan pemeliharaan server. |
| Web server | Mengatur aplikasi agar kompatibel dengan WSGI. | Menyediakan lingkungan hosting dan pengelolaan layanan web. |
| Jaringan dan HTTPS | Memastikan aplikasi dapat diakses melalui URL yang diberikan. | Menyediakan infrastruktur jaringan dan fasilitas HTTPS sesuai layanan. |
| Data aplikasi | Bertanggung jawab terhadap data dan logika aplikasi. | Menyediakan lingkungan penyimpanan sesuai layanan yang digunakan. |

Pembagian tanggung jawab tersebut menunjukkan bahwa PaaS mengurangi pekerjaan pengelolaan infrastruktur, tetapi pengembang tetap bertanggung jawab terhadap kode, dependensi, dan keamanan aplikasi.

## 5. Perbandingan PaaS dan IaaS

Pada pendekatan IaaS seperti implementasi Tugas 11, pengembang memiliki kontrol lebih besar terhadap infrastruktur, tetapi juga harus mengelola sistem operasi, instalasi perangkat lunak, konfigurasi server, dan pemeliharaan sistem.

Sementara itu, pada PaaS seperti PythonAnywhere, penyedia layanan mengelola sebagian besar infrastruktur sehingga pengembang dapat lebih berfokus pada aplikasi.

| Aspek | PaaS | IaaS |
|---|---|---|
| Pengelolaan OS | Dikelola penyedia platform. | Dikelola pengguna. |
| Instalasi web server | Infrastruktur web disediakan platform. | Pengguna menginstal dan mengonfigurasi sendiri. |
| Patching keamanan OS | Dikelola platform. | Menjadi tanggung jawab pengguna. |
| Konfigurasi deployment | Lebih sederhana melalui konfigurasi platform. | Lebih fleksibel tetapi membutuhkan konfigurasi lebih banyak. |
| Kontrol infrastruktur | Terbatas sesuai layanan platform. | Lebih luas. |
| Fleksibilitas | Mengikuti dukungan platform. | Lebih bebas dalam menentukan konfigurasi. |

Berdasarkan implementasi FoodGo, PaaS lebih praktis untuk aplikasi Flask sederhana karena pengembang tidak perlu mengelola sistem operasi dan konfigurasi infrastruktur server secara langsung.

## 6. Keterbatasan PaaS dan Kapan IaaS Lebih Tepat

PaaS memiliki keterbatasan ketika aplikasi membutuhkan library sistem operasi khusus, driver tertentu, konfigurasi kernel, atau akses langsung terhadap komponen infrastruktur yang tidak didukung oleh penyedia platform.

Jika kebutuhan tersebut tidak dapat dipenuhi oleh lingkungan PaaS, aplikasi mungkin tidak dapat berjalan dengan baik karena pengembang tidak memiliki akses penuh untuk mengubah sistem operasi atau memasang komponen khusus.

Dalam kondisi tersebut, IaaS atau kontainer dengan konfigurasi khusus lebih tepat digunakan karena pengembang memiliki kontrol lebih besar terhadap sistem operasi, instalasi library, driver, dan konfigurasi lingkungan aplikasi.

Dengan demikian, pemilihan PaaS atau IaaS perlu disesuaikan dengan kebutuhan teknis dan tingkat kontrol infrastruktur yang diperlukan aplikasi.

## 7. Dokumentasi Bukti

Dokumentasi proses implementasi dan deployment disimpan pada folder bukti/, meliputi:
- Screenshot kode aplikasi Flask.
- Screenshot pengujian aplikasi lokal.
- Screenshot halaman utama FoodGo yang telah online.
- Screenshot pengujian Health Check API.
- Screenshot dashboard PythonAnywhere.
- Screenshot konfigurasi dan proses deployment.

## 8. Kesimpulan

Implementasi Tugas 12 berhasil dilakukan dengan mengembangkan aplikasi FoodGo menggunakan Flask dan melakukan deployment melalui PythonAnywhere sebagai platform PaaS.

Aplikasi berhasil diakses melalui URL publik dan endpoint /health memberikan respons dengan status ok.

Melalui implementasi ini, dapat dipahami bahwa PaaS membantu pengembang mengurangi tanggung jawab pengelolaan infrastruktur server, sehingga lebih berfokus pada pengembangan aplikasi. Namun, PaaS memiliki keterbatasan dalam hal fleksibilitas konfigurasi sistem operasi dibandingkan IaaS.

## 

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
