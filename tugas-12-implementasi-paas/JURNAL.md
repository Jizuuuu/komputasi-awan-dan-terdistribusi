# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- **Nama platform & alasan:** Platform yang digunakan adalah **PythonAnywhere**. Platform ini dipilih karena mendukung deployment aplikasi berbasis Python dan Flask, menyediakan konfigurasi web app serta virtual environment, dan dapat digunakan pada paket gratis tanpa harus memasukkan informasi kartu bank.

## Kendala saat deploy
- **Error build/start yang ditemui dan cara mengatasinya:** Kendala yang ditemukan adalah aplikasi sempat mengalami error `ModuleNotFoundError: No module named 'app'` ketika dijalankan melalui PythonAnywhere. Kendala tersebut terjadi karena konfigurasi direktori aplikasi dan file WSGI belum sesuai. Perbaikan dilakukan dengan menyesuaikan source code directory dan working directory ke folder aplikasi FoodGo, mengatur virtual environment yang digunakan, serta memastikan file WSGI mengarah ke objek Flask yang benar melalui `from app import app as application`. Setelah konfigurasi diperbaiki, aplikasi berhasil dijalankan dan dapat diakses melalui browser.

## Link aplikasi aktif
- **URL aplikasi:** https://fadhilrizqadiyatma.pythonanywhere.com/
- **Endpoint Health Check:** https://fadhilrizqadiyatma.pythonanywhere.com/health

## Log Penggunaan AI (Level 2)

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 25 Desember 2026 | ChatGPT | Bagaimana cara melakukan deployment aplikasi Flask ke platform PaaS PythonAnywhere? | Memberikan arahan umum mengenai tahapan deployment, konfigurasi web app, virtual environment, dan WSGI. | Saya mengikuti tahapan yang relevan, melakukan konfigurasi secara langsung pada PythonAnywhere, dan memeriksa hasil deployment melalui browser. |
| 25 Desember 2026 | ChatGPT | Mengapa aplikasi Flask mengalami error `ModuleNotFoundError: No module named 'app'` pada PythonAnywhere? | Memberikan kemungkinan penyebab error terkait direktori aplikasi, konfigurasi WSGI, dan lokasi modul Python. | Saya memeriksa konfigurasi direktori dan memperbaiki file WSGI hingga aplikasi dapat berjalan dengan benar. |
| 25 Desember 2026 | ChatGPT | Bagaimana cara menguji endpoint `/health` setelah aplikasi berhasil di-deploy? | Menjelaskan cara mengakses endpoint melalui browser dan memeriksa respons JSON yang dihasilkan. | Saya mengakses endpoint `/health` secara langsung dan memastikan respons menunjukkan status `ok` serta timestamp dari server. |

