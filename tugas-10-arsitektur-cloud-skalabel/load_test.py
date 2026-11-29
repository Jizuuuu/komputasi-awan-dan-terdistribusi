
"""
Tugas 10 - Load Test Sederhana

Mengirim banyak request konkuren ke Load Balancer
(http://localhost:8080) dan menghitung berapa kali
masing-masing instance app menangani request.
"""

import urllib.request
import threading
import time
from collections import Counter

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30

hasil = Counter()
lock = threading.Lock()
semaphore = threading.Semaphore(CONCURRENCY)


def kirim_request():
    with semaphore:
        try:
            with urllib.request.urlopen(
                TARGET_URL,
                timeout=15
            ) as resp:
                body = resp.read().decode("utf-8")

                # Mengambil ID instance dari response
                instance_id = body.split(":")[-1].strip()

                # Memperbarui Counter secara thread-safe
                with lock:
                    hasil[instance_id] += 1

        except Exception:
            with lock:
                hasil["ERROR"] += 1


def main():
    print("=" * 45)
    print("          TICKETGO LOAD TEST")
    print("=" * 45)

    print(f"Target URL    : {TARGET_URL}")
    print(f"Total Request : {TOTAL_REQUESTS}")
    print(f"Concurrency   : {CONCURRENCY}")

    start = time.time()

    threads = []

    for _ in range(TOTAL_REQUESTS):
        t = threading.Thread(target=kirim_request)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    durasi = time.time() - start

    total_gagal = hasil["ERROR"]
    total_berhasil = TOTAL_REQUESTS - total_gagal

    print("\nHASIL LOAD TEST")
    print("=" * 45)

    print(f"Request berhasil : {total_berhasil}")
    print(f"Request gagal    : {total_gagal}")

    print("\nDistribusi beban per instance:")

    for instance_id, jumlah in sorted(hasil.items()):
        if instance_id != "ERROR":
            persentase = jumlah / TOTAL_REQUESTS * 100

            print(
                f"{instance_id}: {jumlah} request "
                f"({persentase:.2f}%)"
            )

    print("\nStatistik:")
    print(f"Total waktu pengujian: {durasi:.2f} detik")

    print("=" * 45)


if __name__ == "__main__":
    main()
