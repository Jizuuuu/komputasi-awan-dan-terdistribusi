
# Tugas 11 - Implementasi IaaS
# Simulasi VM Linux Kustom

FROM ubuntu:22.04

# Install tools untuk otomasi backup
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    cron \
    rsync \
    curl \
    bash \
    coreutils && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

# Copy script provisioning
COPY provision.sh .

# Memberikan izin eksekusi
RUN chmod +x provision.sh

# Menjalankan provisioning saat container menyala
ENTRYPOINT ["./provision.sh"]


//fadhil-rizqi-adiyatma
