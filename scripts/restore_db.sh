#!/bin/bash
set -euo pipefail
BACKUP_FILE=${1:-}
if [ -z "$BACKUP_FILE" ]; then
  echo "Usage: $0 <backup-file>"
  exit 1
fi
mysql -h "${DB_HOST:-localhost}" -u "${DB_USER:-mediuser}" -p"${DB_PASSWORD:-medi123}" "${DB_NAME:-medipilot}" < "$BACKUP_FILE"
echo "Restore completed from $BACKUP_FILE"
