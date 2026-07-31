#!/bin/bash
set -euo pipefail
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR=${BACKUP_DIR:-backups}
mkdir -p "$BACKUP_DIR"
mysqldump -h "${DB_HOST:-localhost}" -u "${DB_USER:-mediuser}" -p"${DB_PASSWORD:-medi123}" "${DB_NAME:-medipilot}" > "$BACKUP_DIR/medipilot_$TIMESTAMP.sql"
echo "Backup created: $BACKUP_DIR/medipilot_$TIMESTAMP.sql"
