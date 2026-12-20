# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** Fadhil Rizqi Adiyatma 103072400021
Riandhika Bagus Rosdyantoro 103072400088
Aziz Faadihilah 103072400103

## Factor I — Codebase

**Temuan:**

Pada file `bad_app.py` tidak ditemukan pelanggaran langsung terkait pengelolaan codebase karena aspek ini berkaitan dengan pengelolaan kode sumber menggunakan version control dan proses deployment.

Namun, prinsip Factor I mengharuskan aplikasi menggunakan satu codebase yang dikelola melalui version control seperti Git dan dapat digunakan untuk beberapa lingkungan deployment, misalnya development, testing, dan production.

Apabila setiap lingkungan menggunakan salinan kode yang berbeda, hal tersebut dapat menyebabkan perbedaan versi dan kesulitan dalam pemeliharaan aplikasi.

**Perbaikan:**

Menggunakan satu repository GitHub sebagai sumber kode utama. File `bad_app.py` dipertahankan sebagai bukti sebelum perbaikan, sedangkan `fixed_app.py` digunakan sebagai versi hasil perbaikan.

Dengan demikian, perubahan kode dapat dilacak melalui commit history GitHub dan codebase yang sama dapat digunakan untuk berbagai lingkungan deployment dengan konfigurasi yang berbeda.

## Factor II — Dependencies

**Temuan:**

Pada file `bad_app.py` terdapat penggunaan library `requests` melalui perintah `import requests`, tetapi dependency tersebut tidak dideklarasikan dalam file `requirements.txt`.

Kondisi ini menyebabkan aplikasi bergantung pada package yang mungkin belum tersedia di lingkungan lain. Akibatnya, aplikasi dapat mengalami error ketika dijalankan pada komputer atau server yang belum memiliki dependency tersebut.

**Perbaikan:**

Membuat file `requirements.txt` untuk mendeklarasikan dependency yang digunakan beserta versi yang terkunci.

Isi file `app/requirements.txt`:

```text
requests==2.32.5
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
urllib3==2.8.1
```

Dependency diinstal menggunakan perintah:

```bash
py -m pip install -r app/requirements.txt
```

Hasil instalasi menunjukkan seluruh dependency berhasil dipasang. Dengan demikian, kebutuhan library aplikasi dapat diketahui dan dipersiapkan secara eksplisit sebelum aplikasi dijalankan di lingkungan lain.

## Factor III — Config

**Temuan 1:**

Terdapat konfigurasi sensitif dan endpoint yang ditulis langsung (hardcoded) pada kode `bad_app.py`, yaitu:

- `DATABASE_URL`: berisi alamat database, username, dan password.
- `PAYMENT_API_KEY`: berisi API Key untuk autentikasi payment gateway.
- URL payment gateway: ditulis langsung pada fungsi `requests.post()`.

Penggunaan konfigurasi hardcoded berisiko menyebabkan kebocoran informasi sensitif dan menyulitkan perubahan konfigurasi ketika aplikasi dipindahkan ke lingkungan deployment yang berbeda.

**Perbaikan 1:**

Memindahkan seluruh konfigurasi tersebut ke environment variable menggunakan fungsi `os.getenv()`.

Contoh implementasi pada `fixed_app.py`:

```python
DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv("PAYMENT_API_URL")
```

Environment variable diatur melalui terminal PowerShell:

```powershell
$env:DATABASE_URL="postgresql://admin:password@localhost:5432/orders"
$env:PAYMENT_API_KEY="testing_key"
$env:PAYMENT_API_URL="https://api.paymentgateway.example.com"
```

Dengan cara ini, konfigurasi dapat diubah sesuai lingkungan deployment tanpa mengubah kode program.

**Temuan 2:**

Pada file `bad_app.py` terdapat penggunaan path lokal yang ditulis langsung:

```python
LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"
```

Path tersebut hanya berlaku pada lingkungan komputer developer tertentu dan belum tentu tersedia ketika aplikasi dijalankan pada sistem operasi atau server yang berbeda.

**Perbaikan 2:**

Menghilangkan penggunaan path lokal untuk penyimpanan log dan menggantinya dengan modul `logging` yang mengirimkan log ke standard output.

Contoh implementasi pada `fixed_app.py`:

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

def catat_log(pesan):
    logger.info(pesan)
```

Dengan demikian, pencatatan log tidak lagi bergantung pada lokasi direktori tertentu dan dapat dikelola oleh lingkungan deployment.

## Ringkasan Perubahan di `fixed_app.py`

Perubahan yang dilakukan dibandingkan dengan `bad_app.py` meliputi:

1. Mempertahankan satu codebase dalam repository GitHub dan mengelola perubahan menggunakan version control.
2. Menambahkan file `requirements.txt` untuk mendeklarasikan dependency `requests` beserta versi yang terkunci.
3. Memindahkan konfigurasi database dari hardcoded menjadi environment variable `DATABASE_URL`.
4. Memindahkan API Key dari hardcoded menjadi environment variable `PAYMENT_API_KEY`.
5. Memindahkan URL payment gateway menjadi environment variable `PAYMENT_API_URL`.
6. Menghapus penggunaan path log lokal `/Users/developer-a/foodgo/logs/app.log`.
7. Mengganti pencatatan log menggunakan modul `logging` dengan output ke standard output.
8. Menambahkan fungsi `validasi_konfigurasi()` untuk memastikan seluruh konfigurasi wajib tersedia sebelum aplikasi dijalankan.
9. Menambahkan timeout dan penanganan HTTP error pada request payment gateway.

**Kesimpulan:**

Berdasarkan hasil audit dan perbaikan, aplikasi telah disesuaikan dengan tiga prinsip Twelve-Factor App yang menjadi fokus tugas, yaitu Factor I (Codebase), Factor II (Dependencies), dan Factor III (Config). Perbaikan dilakukan agar aplikasi lebih mudah dikelola, memiliki dependency yang dideklarasikan secara eksplisit, serta tidak bergantung pada konfigurasi dan path lokal yang ditulis langsung dalam kode.
