#!/usr/bin/env bash
set -euo pipefail

BACKUP_DIR="${BACKUP_DIR:-/var/backups/logistics}"
RETENTION_DAYS="${RETENTION_DAYS:-14}"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"

mkdir -p "${BACKUP_DIR}"
docker run --rm \
  -v logistics_data:/data:ro \
  -v "${BACKUP_DIR}:/backup" \
  alpine:3.20 \
  sh -c "tar -czf /backup/logistics-data-${STAMP}.tar.gz -C /data ."

find "${BACKUP_DIR}" -type f -name "logistics-data-*.tar.gz" -mtime "+${RETENTION_DAYS}" -delete
ls -lh "${BACKUP_DIR}" | tail -n 5
