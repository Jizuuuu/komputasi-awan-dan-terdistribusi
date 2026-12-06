# Jurnal Proses — Tugas 11

## Pemilihan Skenario Otomasi

- *Skenario dipilih:* Backup otomatis terjadwal menggunakan Cron dan Rsync.
- *Alasan pemilihan:* Skenario backup otomatis dipilih karena merupakan kebutuhan yang umum digunakan perusahaan untuk menjaga keamanan dan ketersediaan data. Selain itu, implementasinya cukup sederhana untuk diuji menggunakan Docker dan dapat dibuktikan melalui hasil penyalinan file secara berkala.
- *Cara kerja:* Sistem melakukan backup folder /data/penting ke /data/backup. Proses backup pertama dijalankan ketika container dinyalakan, kemudian dilanjutkan secara otomatis setiap satu menit menggunakan Cron.
- *Tools yang digunakan:* Ubuntu 22.04, Docker, Bash, Cron, dan Rsync.

## Kendala Saat Build/Run

Beberapa kendala yang ditemukan selama proses pengerjaan:

1. *Docker Engine tidak berjalan.* Pada awal pengerjaan, Docker CLI sudah terinstal, tetapi belum dapat terhubung dengan Docker Engine. Kendala diselesaikan dengan membuka Docker Desktop dan memastikan Engine berstatus running.

2. *Dockerfile tidak ditemukan.* Proses build pertama gagal karena terminal berada di direktori yang tidak berisi Dockerfile. Kendala diselesaikan dengan masuk ke folder tugas-11-implementasi-iaas.

3. *Exec format error pada provision.sh.* Container sempat langsung berhenti dengan status Exited (255). Setelah dilakukan pemeriksaan terhadap file di dalam image, ditemukan karakter newline sebelum baris shebang #!/bin/bash. File diperbaiki agar dimulai langsung dengan shebang serta menggunakan format LF dan UTF-8 tanpa BOM.

4. *Pengujian container.* Setelah format script diperbaiki dan Docker Image dibangun ulang, container berhasil berjalan dengan status Up. Script provisioning dan layanan Cron juga berhasil dijalankan.

5. *Pemeriksaan hasil backup.* Pada awalnya terdapat kendala penggunaan wildcard pada perintah Docker melalui PowerShell. Pemeriksaan kemudian dilakukan dengan menentukan nama direktori backup secara langsung.
   
## Bukti Otomasi Berjalan

Berdasarkan pengujian yang dilakukan, sistem backup otomatis berhasil berjalan di dalam container.

Hasil pengujian:
- Docker Image berbasis Ubuntu 22.04 berhasil dibangun.
- Container iaas-backup berhasil berjalan.
- Script provisioning berhasil dijalankan ketika container dimulai.
- Layanan Cron berhasil aktif.
- Jadwal backup berhasil diatur setiap satu menit.
- File data_perusahaan.txt dan dokumen.txt berhasil disalin ke folder backup.
- Beberapa direktori backup berhasil terbentuk dengan timestamp berbeda.

Dokumentasi hasil pengujian disimpan dalam folder bukti/ dengan rincian:

| Nama File | Keterangan |
|---|---|
| 01-docker-build.png | Bukti Docker Image berhasil dibangun |
| 02-container-running.png | Bukti container berhasil berjalan |
| 03-provisioning-log.png | Bukti script provisioning berhasil dijalankan |
| 04-cron-running.png | Bukti layanan Cron aktif dan jadwal backup terpasang |
| 05-hasil-backup.png | Bukti file berhasil disalin ke folder backup |
| 06-backup-periodik.png | Bukti backup berjalan secara berkala |

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah menjadi hasil pengerjaan |
|---|---|---|---|---|
| 06-12-2026 | ChatGPT | Pelajari instruksi Tugas 11 Implementasi IaaS. | Membantu memahami tujuan tugas, tahapan implementasi, dan pilihan skenario otomasi. | Memilih skenario backup otomatis menggunakan Cron dan Rsync. |
| 06-12-2026 | ChatGPT | Bantu memperbaiki error Docker dan container yang tidak berjalan. | Memberikan arahan pemeriksaan Docker Engine, lokasi Dockerfile, serta diagnosis error exec format error. | Menjalankan perintah pemeriksaan melalui PowerShell dan menguji kembali container hingga berhasil berjalan. |

