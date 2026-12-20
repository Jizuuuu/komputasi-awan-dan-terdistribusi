
"""
Tugas 13 - SaaS & Twelve-Factor App
Versi Perbaikan (After)

Factor I   : Codebase
Factor II  : Dependencies
Factor III : Config
"""

import os
import logging
import requests


# FACTOR III - CONFIG
# Konfigurasi menggunakan environment variable

DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv("PAYMENT_API_URL")

# LOGGING
# Menggunakan standard output, bukan path lokal

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# VALIDASI KONFIGURASI

def validasi_konfigurasi():
    """Memastikan konfigurasi wajib tersedia."""

    required_configs = {
        "DATABASE_URL": DATABASE_URL,
        "PAYMENT_API_KEY": PAYMENT_API_KEY,
        "PAYMENT_API_URL": PAYMENT_API_URL
    }

    missing = [
        key for key, value in required_configs.items()
        if not value
    ]

    if missing:
        raise ValueError(
            f"Environment variable belum diatur: {', '.join(missing)}"
        )

# FUNGSI NOTIFIKASI PEMBAYARAN

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Mengirim notifikasi ke payment gateway."""

    validasi_konfigurasi()

    response = requests.post(
        f"{PAYMENT_API_URL.rstrip('/')}/v1/notify",
        headers={
            "Authorization": f"Bearer {PAYMENT_API_KEY}"
        },
        json={
            "user_id": user_id,
            "jumlah": jumlah
        },
        timeout=10
    )

    response.raise_for_status()

    return response.status_code


# FUNGSI LOGGING

def catat_log(pesan):
    """Mencatat log melalui standard output."""

    logger.info(pesan)

# PROGRAM UTAMA

if __name__ == "__main__":

    validasi_konfigurasi()

    print("Konfigurasi database berhasil dimuat.")

    catat_log("Aplikasi dimulai")
