#!/bin/bash

# Tugas 11 - Implementasi IaaS
# Skenario: Backup Otomatis Terjadwal

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Membuat folder sumber dan backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

# Membuat data contoh
if [ -z "$(ls -A "$SOURCE_DIR")" ]; then
    echo "Data penting perusahaan" > "$SOURCE_DIR/data_perusahaan.txt"
    echo "Dokumen backup otomatis" > "$SOURCE_DIR/dokumen.txt"
fi

# Membuat script backup
cat > /usr/local/bin/backup.sh <<'EOF'
#!/bin/bash

SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
LOG_FILE="/opt/provision/provision.log"

TIMESTAMP=$(date '+%Y%m%d-%H%M%S')
DEST_DIR="$BACKUP_DIR/backup-$TIMESTAMP"

mkdir -p "$DEST_DIR"

rsync -av "$SOURCE_DIR/" "$DEST_DIR/" >> "$LOG_FILE" 2>&1

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup berhasil: $DEST_DIR" >> "$LOG_FILE"
EOF

chmod +x /usr/local/bin/backup.sh

# Backup pertama saat provisioning
log "Menjalankan backup pertama"
/usr/local/bin/backup.sh

# Menjadwalkan backup setiap menit
echo "* * * * * root /usr/local/bin/backup.sh" > /etc/cron.d/backup-job

chmod 0644 /etc/cron.d/backup-job

# Menjalankan Cron
service cron start

log "Cron berhasil dijalankan"
log "Jadwal backup: setiap 1 menit"
log "Provisioning selesai"

# Menjaga container tetap aktif
tail -f /dev/null
