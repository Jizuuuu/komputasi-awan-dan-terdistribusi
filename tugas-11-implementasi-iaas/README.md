# Tugas 11 (Pekan 11) — Implementasi IaaS

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi simulasi **Infrastructure as a Service (IaaS)** menggunakan Docker. Studi kasus yang digunakan adalah kebutuhan perusahaan terhadap server Linux kustom untuk menjalankan script otomasi internal dengan biaya minimal.

Pada implementasi ini, Docker digunakan untuk membuat lingkungan Linux berbasis Ubuntu 22.04 yang dilengkapi dengan tools administrasi server dan sistem backup otomatis.

Skenario otomasi yang dipilih adalah **Backup Otomatis Terjadwal menggunakan Cron dan Rsync**.

Sistem akan melakukan backup folder penting perusahaan secara otomatis setiap satu menit. Proses backup dijalankan ketika container pertama kali dinyalakan dan dilanjutkan secara berkala oleh Cron.

## 2. Tujuan Implementasi

1. Membuat lingkungan server Linux kustom menggunakan Docker.
2. Menginstal tools administrasi Linux yang dibutuhkan.
3. Mengimplementasikan script Bash untuk otomasi backup.
4. Menggunakan Cron untuk menjalankan backup secara terjadwal.
5. Membuktikan bahwa proses backup berjalan secara otomatis.
6. Memahami konsep IaaS serta keterbatasan Docker dibandingkan Virtual Machine (VM) sungguhan.

## 3. Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Docker | Membuat dan menjalankan container |
| Ubuntu 22.04 | Base OS Linux |
| Bash | Menjalankan script otomasi |
| Cron | Menjadwalkan backup otomatis |
| Rsync | Menyalin dan menyinkronkan file |
| Curl | Tools pendukung administrasi |
| PowerShell | Menjalankan perintah Docker di Windows |
| Visual Studio Code | Menulis dan mengelola file proyek |

## 4. Skenario Otomasi: Backup Otomatis

Skenario yang diterapkan adalah backup otomatis untuk menyimpan salinan data penting perusahaan ke direktori backup.

**Direktori yang digunakan:**

- Folder sumber: `/data/penting`
- Folder tujuan: `/data/backup`

Pada folder sumber terdapat dua file contoh:

- `data_perusahaan.txt`
- `dokumen.txt`

**Alur kerja sistem:**

1. Container Ubuntu dijalankan.
2. Script `provision.sh` otomatis dieksekusi.
3. Sistem membuat folder sumber dan folder backup.
4. Sistem membuat data contoh apabila folder sumber masih kosong.
5. Script backup dibuat pada `/usr/local/bin/backup.sh`.
6. Backup pertama langsung dijalankan.
7. Cron diaktifkan untuk menjalankan backup setiap satu menit.
8. Setiap proses backup menghasilkan folder baru dengan timestamp.
9. Hasil backup disimpan di dalam `/data/backup`.

Dengan mekanisme tersebut, data memiliki salinan berkala tanpa perlu menjalankan backup secara manual.

## 5. Struktur Folder Proyek

```text
tugas-11-implementasi-iaas/
│
├── README.md
├── JURNAL.md
├── Dockerfile
├── provision.sh
│
└── bukti/
    ├── 01-docker-build.png
    ├── 02-container-running.png
    ├── 03-provisioning-log.png
    ├── 04-cron-running.png
    ├── 05-hasil-backup.png
    └── 06-backup-periodik.png
```

## 6. Implementasi dan Cara Menjalankan

### A. Build Docker Image

Jalankan perintah berikut pada terminal di dalam folder proyek:

```bash
docker build -t foodgo-custom-vm .
```

Perintah tersebut digunakan untuk membangun Docker Image berdasarkan Dockerfile yang telah dibuat.

### B. Menjalankan Container

```bash
docker run --name iaas-backup -d foodgo-custom-vm
```

Container dijalankan dalam mode background agar proses Cron tetap berjalan dan dapat diperiksa melalui terminal.

### C. Memeriksa Container

```bash
docker ps
```

Pastikan container `iaas-backup` menunjukkan status `Up`.

### D. Memeriksa Log Provisioning

```bash
docker logs iaas-backup
```

Perintah ini digunakan untuk melihat proses provisioning ketika container pertama kali dijalankan.

### E. Memeriksa Status Cron

```bash
docker exec iaas-backup service cron status
```

Untuk melihat jadwal backup:

```bash
docker exec iaas-backup cat /etc/cron.d/backup-job
```

### F. Memeriksa Hasil Backup

```bash
docker exec iaas-backup ls -R /data/backup
```

Untuk membaca isi file backup:

```bash
docker exec iaas-backup cat /data/backup/backup-YYYYMMDD-HHMMSS/data_perusahaan.txt
```

Nama direktori disesuaikan dengan timestamp backup yang terbentuk.

## 7. Hasil Pengujian

Berdasarkan pengujian yang telah dilakukan, Docker Image berhasil dibangun menggunakan Ubuntu 22.04 dan container dapat dijalankan dengan baik.

Hasil pengujian menunjukkan:

1. Docker Image berhasil dibangun tanpa error.
2. Container berhasil berjalan dengan status `Up`.
3. Script `provision.sh` berhasil dijalankan secara otomatis saat container dimulai.
4. Layanan Cron berhasil dijalankan.
5. Jadwal backup berhasil dikonfigurasi setiap satu menit.
6. File `data_perusahaan.txt` dan `dokumen.txt` berhasil disalin ke direktori backup.
7. Sistem berhasil menghasilkan beberapa folder backup dengan timestamp yang berbeda.

Contoh hasil direktori backup:

```text
/data/backup/
│
├── backup-20261206-120002/
│   ├── data_perusahaan.txt
│   └── dokumen.txt
│
├── backup-20261206-120101/
│   ├── data_perusahaan.txt
│   └── dokumen.txt
│
├── backup-20261206-120201/
│   ├── data_perusahaan.txt
│   └── dokumen.txt
│
└── backup-20261206-120301/
    ├── data_perusahaan.txt
    └── dokumen.txt
```

Hasil tersebut menunjukkan bahwa proses backup tidak hanya berjalan satu kali, tetapi dapat dilakukan secara berkala menggunakan Cron.

### Dokumentasi Pengujian

Seluruh hasil pengujian didokumentasikan dalam folder `bukti/`, meliputi:

| File Bukti | Keterangan |
|---|---|
| 01-docker-build.png | Proses build Docker Image berhasil |
| 02-container-running.png | Container berhasil dijalankan |
| 03-provisioning-log.png | Log provisioning saat container dinyalakan |
| 04-cron-running.png | Status Cron dan konfigurasi jadwal backup |
| 05-hasil-backup.png | Hasil penyalinan file ke folder backup |
| 06-backup-periodik.png | Folder backup yang terbentuk secara berkala |

## 8. Analisis Implementasi IaaS

### A. Mengapa Skenario Ini Termasuk IaaS?

Infrastructure as a Service (IaaS) merupakan model layanan cloud computing yang menyediakan sumber daya infrastruktur seperti komputasi, penyimpanan, jaringan, dan mesin virtual.

Dalam model IaaS, penyedia layanan bertanggung jawab terhadap infrastruktur fisik dan lapisan virtualisasi, sedangkan pengguna memiliki kendali untuk mengelola sistem operasi, konfigurasi server, runtime, dan aplikasi yang dijalankan.

Pada simulasi ini, Ubuntu 22.04 digunakan sebagai lingkungan server Linux yang dapat dikonfigurasi sesuai kebutuhan perusahaan.

Pengguna dapat:
- Memilih sistem operasi yang digunakan.
- Menginstal tools administrasi server.
- Mengatur konfigurasi lingkungan Linux.
- Membuat dan menjalankan script otomasi.
- Mengatur jadwal pekerjaan menggunakan Cron.

Perbedaan tanggung jawab pengelolaan layanan:

| Komponen | IaaS | PaaS | SaaS |
|---|---|---|---|
| Infrastruktur fisik | Provider | Provider | Provider |
| Virtualisasi | Provider | Provider | Provider |
| Sistem operasi | Pengguna | Provider | Provider |
| Runtime | Pengguna | Provider | Provider |
| Aplikasi | Pengguna | Pengguna | Provider |
| Data aplikasi | Pengguna | Pengguna | Pengguna |

Dengan demikian, proyek ini menggambarkan karakteristik IaaS karena pengguna diberikan kendali untuk mengatur lingkungan sistem operasi dan menjalankan kebutuhan aplikasinya sendiri.

Namun, perlu diperhatikan bahwa implementasi menggunakan Docker ini merupakan **simulasi pembelajaran IaaS**, bukan penyediaan VM cloud secara langsung. Docker sendiri merupakan teknologi containerization.

### B. Perbedaan Docker Container dengan Virtual Machine (VM)

Docker Container dan Virtual Machine sama-sama dapat digunakan untuk menjalankan aplikasi dalam lingkungan yang terisolasi, tetapi memiliki cara kerja yang berbeda.

| Aspek | Docker Container | Virtual Machine |
|---|---|---|
| Kernel | Berbagi kernel dengan host | Memiliki kernel sendiri |
| Isolasi | Isolasi pada tingkat proses | Isolasi melalui hypervisor |
| Overhead | Relatif ringan | Relatif lebih besar |
| Startup | Cepat | Umumnya lebih lama |
| Penggunaan resource | Lebih efisien | Membutuhkan resource tambahan |
| Sistem operasi | Menggunakan kernel host | Dapat menjalankan OS berbeda |
| Kebutuhan | Aplikasi dan otomasi ringan | Lingkungan OS dan kernel khusus |

**Docker Container**

Docker menggunakan kernel sistem operasi host untuk menjalankan container. Container mengisolasi proses dan sumber daya menggunakan mekanisme kernel seperti namespaces dan cgroups.

Karena tidak perlu menjalankan kernel sendiri, container memiliki overhead yang relatif lebih rendah.

Docker lebih cocok digunakan untuk:
- Menjalankan aplikasi dalam lingkungan terisolasi.
- Otomasi backup dan administrasi server.
- Pengembangan dan pengujian aplikasi.
- Deployment aplikasi yang membutuhkan resource relatif kecil.

**Virtual Machine**

Virtual Machine berjalan di atas hypervisor dan menyediakan lingkungan perangkat keras virtual tersendiri. Setiap VM dapat menjalankan sistem operasi dan kernel masing-masing.

VM lebih cocok digunakan untuk:
- Menjalankan sistem operasi yang berbeda dari host.
- Membutuhkan kernel Linux dengan konfigurasi khusus.
- Menjalankan aplikasi yang memerlukan isolasi tingkat mesin.
- Pengujian sistem operasi dan konfigurasi infrastruktur.

### C. Keterbatasan Simulasi Docker

Walaupun Docker dapat digunakan untuk mensimulasikan lingkungan server Linux, terdapat beberapa keterbatasan dibandingkan VM sungguhan.

1. **Tidak memiliki kernel sendiri**

   Container berbagi kernel dengan host sehingga tidak dapat mengganti kernel Linux secara mandiri seperti VM.

2. **Isolasi berbeda dengan VM**

   Container menggunakan isolasi tingkat proses, sedangkan VM menyediakan batas isolasi melalui hypervisor.

3. **Tidak dapat menjalankan kernel OS berbeda secara langsung**

   Misalnya, container Ubuntu yang dijalankan pada host Linux tetap menggunakan kernel host, bukan kernel Ubuntu tersendiri.

4. **Tidak sepenuhnya menggambarkan provisioning infrastruktur cloud**

   Docker pada tugas ini tidak melakukan provisioning mesin virtual, pengaturan jaringan cloud, atau pengelolaan storage cloud seperti yang dilakukan pada layanan IaaS sebenarnya.

5. **Penyimpanan backup masih berada di dalam container**

   Pada implementasi ini, hasil backup disimpan di filesystem container. Jika container dihapus, data backup dapat ikut hilang. Untuk penggunaan perusahaan, sebaiknya digunakan Docker Volume atau penyimpanan eksternal agar data tetap tersedia.

Oleh karena itu, simulasi Docker ini sudah cukup untuk mempelajari konfigurasi lingkungan Linux dan otomasi server, tetapi belum dapat menggantikan seluruh kemampuan VM pada layanan IaaS sebenarnya.

## 9. Estimasi Biaya Jika Menggunakan AWS EC2

Jika sistem backup otomatis ini diterapkan pada layanan cloud sungguhan, salah satu pilihan infrastrukturnya adalah Amazon EC2.

Untuk kebutuhan otomasi backup sederhana, spesifikasi server kecil sudah cukup sebagai titik awal.

Contoh spesifikasi:

| Komponen | Spesifikasi |
|---|---|
| Provider | Amazon Web Services |
| Layanan | Amazon EC2 |
| Region | Asia Pacific (Jakarta) |
| Instance | t3.micro |
| vCPU | 2 |
| RAM | 1 GiB |
| Sistem Operasi | Ubuntu Server |
| Storage | EBS SSD 10 GB |
| Model pembayaran | On-Demand |

**Estimasi biaya:**

Sebagai gambaran, harga indikatif EC2 t3.micro Linux di region Jakarta adalah sekitar USD 0,0132 per jam.

Perhitungan untuk penggunaan selama 30 hari:

- Biaya instance: USD 0,0132 × 730 jam = USD 9,64/bulan.
- Estimasi EBS gp3 10 GB: sekitar USD 0,96/bulan.
- Total estimasi: sekitar USD 10,60/bulan.

Perhitungan tersebut merupakan estimasi kasar dan belum termasuk biaya tambahan seperti transfer data keluar, alamat IPv4 publik, snapshot, serta layanan AWS lainnya.

**Catatan mengenai Free Tier:**

T2.micro merupakan contoh instance yang sering digunakan dalam pembelajaran AWS Free Tier. Namun, untuk region Jakarta, keluarga instance yang tersedia mencakup T3 dan T4g, bukan T2. Oleh karena itu, T3.micro digunakan sebagai contoh alternatif dalam estimasi ini.

Kebijakan Free Tier dan kredit AWS dapat berubah sesuai ketentuan akun dan waktu pendaftaran. Pengguna tetap perlu memeriksa ketentuan terbaru sebelum melakukan deployment.

Referensi harga:
- [AWS EC2 On-Demand Pricing](https://aws.amazon.com/ec2/pricing/on-demand/)
- [AWS EC2 Instance Types by Region](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html)
- [AWS EBS Pricing](https://aws.amazon.com/ebs/pricing/)

## 10. Kesimpulan

Berdasarkan implementasi yang telah dilakukan, simulasi server Linux kustom menggunakan Docker berhasil dijalankan sesuai skenario yang dipilih.

Docker Image berbasis Ubuntu 22.04 berhasil dibangun dengan tambahan tools Cron dan Rsync. Script `provision.sh` juga berhasil dijalankan secara otomatis ketika container dinyalakan.

Sistem backup otomatis dapat bekerja sesuai jadwal yang ditentukan dan menghasilkan salinan file pada direktori backup dengan timestamp yang berbeda.

Melalui tugas ini, dapat dipahami bahwa IaaS memberikan fleksibilitas kepada pengguna untuk mengelola sistem operasi dan lingkungan server sesuai kebutuhan. Selain itu, penggunaan Docker memberikan gambaran mengenai konfigurasi dan otomasi lingkungan Linux dengan penggunaan resource yang lebih ringan.

Namun, Docker Container tetap memiliki keterbatasan karena berbagi kernel dengan host dan tidak menyediakan virtualisasi penuh seperti VM sungguhan.

Dengan demikian, implementasi ini berhasil menunjukkan konsep dasar provisioning server Linux dan otomasi infrastruktur, sekaligus memberikan pemahaman mengenai perbedaan serta keterbatasan container dibandingkan Virtual Machine pada layanan IaaS.
## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
