# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

## Identitas Tugas

- **Mata Kuliah:** Cloud Computing & Distributed Systems
- **Tugas:** Tugas 13 - SaaS & Twelve-Factor App

## Deskripsi

Tugas ini membahas penerapan prinsip Twelve-Factor App pada aplikasi Software as a Service (SaaS), khususnya untuk mengatasi permasalahan aplikasi yang berjalan di lingkungan development tetapi mengalami error ketika dipindahkan ke lingkungan production.

Studi kasus menggunakan aplikasi contoh `bad_app.py` yang sengaja dibuat melanggar beberapa prinsip Twelve-Factor App.

Tujuan pengerjaan adalah melakukan audit, mengidentifikasi pelanggaran, serta memperbaiki aplikasi agar lebih mudah dikonfigurasi dan dijalankan pada lingkungan yang berbeda.

## Faktor yang Diaudit

### 1. Factor I - Codebase

Menggunakan satu codebase yang dikelola melalui version control Git dan repository GitHub. Perubahan kode dapat dilacak melalui commit history.

### 2. Factor II - Dependencies

Mendeklarasikan dependency aplikasi secara eksplisit menggunakan `requirements.txt` dengan versi package yang terkunci.

### 3. Factor III - Config

Memindahkan konfigurasi sensitif dan endpoint dari kode program ke environment variable serta menghilangkan penggunaan path lokal yang hardcoded.

## Implementasi Perbaikan

Perbaikan dilakukan pada file `fixed_app.py` dengan beberapa perubahan:

1. Memindahkan DATABASE_URL ke environment variable.
2. Memindahkan PAYMENT_API_KEY ke environment variable.
3. Memindahkan PAYMENT_API_URL ke environment variable.
4. Mengganti pencatatan log berbasis path lokal dengan modul logging ke standard output.
5. Menambahkan validasi environment variable.
6. Menambahkan timeout dan penanganan HTTP error pada request.
7. Mendeklarasikan dependency aplikasi dalam requirements.txt.

## Struktur Folder

```text
tugas-13-saas-twelve-factor/
│
├── README.md
├── AUDIT-TEMPLATE.md
├── JURNAL.md
│
├── app/
│   ├── bad_app.py
│   ├── fixed_app.py
│   └── requirements.txt
│
└── bukti/
    ├── 04-testing-success.png
    └── 05-testing-config-error.png
```

## Cara Menjalankan Aplikasi

### 1. Instal Dependency

```bash
py -m pip install -r app/requirements.txt
```

### 2. Konfigurasi Environment Variable

Contoh menggunakan PowerShell:

```powershell
$env:DATABASE_URL="postgresql://admin:password@localhost:5432/orders"
$env:PAYMENT_API_KEY="testing_key"
$env:PAYMENT_API_URL="https://api.paymentgateway.example.com"
```

### 3. Jalankan Aplikasi

```powershell
py app/fixed_app.py
```

## Hasil Pengujian

Pengujian dilakukan menggunakan terminal Visual Studio Code dengan dua skenario:

**Pengujian 1 — Menjalankan aplikasi dengan konfigurasi lengkap**

Hasil: Aplikasi berhasil dijalankan dan menampilkan pesan konfigurasi database berhasil dimuat serta log aplikasi melalui standard output.

**Pengujian 2 — Menghapus environment variable PAYMENT_API_KEY**

Hasil: Aplikasi berhasil mendeteksi konfigurasi yang tidak tersedia dan menampilkan ValueError dengan pesan bahwa PAYMENT_API_KEY belum diatur.

Screenshot hasil pengujian disimpan dalam folder `bukti/`.

## Kesimpulan

Berdasarkan hasil audit dan implementasi perbaikan, aplikasi `fixed_app.py` telah disesuaikan dengan tiga prinsip Twelve-Factor App yang menjadi fokus tugas, yaitu Codebase, Dependencies, dan Config.

Perbaikan ini bertujuan meningkatkan konsistensi dependency, keamanan pengelolaan konfigurasi, serta mengurangi ketergantungan aplikasi terhadap lingkungan lokal developer.

## Rubrik Penilaian (Tugas 13)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Kelengkapan temuan audit | 30% | Semua pelanggaran utama di 3 faktor (Codebase, Dependencies, Config) ditemukan |
| Kualitas perbaikan (`fixed_app.py`) | 35% | Config lewat env var, dependency terkunci versi, tidak ada path hardcoded |
| Kejelasan laporan audit | 20% | Pemetaan pelanggaran → perbaikan jelas dan spesifik |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI daftar 12 faktor secara umum untuk orientasi; **tidak boleh** meminta AI menemukan pelanggaran di `bad_app.py` atau menuliskan isi `fixed_app.py` untuk kalian. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `AUDIT-TEMPLATE.md` wajib menjelaskan **kenapa** menyimpan config di environment variable lebih baik daripada hardcoded — termasuk skenario konkret yang bisa gagal jika prinsip ini dilanggar (mis. kredensial ter-commit ke repo publik — akan dibahas lebih dalam di Tugas 14).
