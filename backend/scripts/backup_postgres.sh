#!/usr/bin/env bash
# Encrypt a PostgreSQL custom-format dump directly to the configured destination.
set -euo pipefail

: "${PGHOST:?Set PGHOST}"
: "${PGDATABASE:?Set PGDATABASE}"
: "${PGUSER:?Set PGUSER}"
: "${BACKUP_DIR:?Set BACKUP_DIR to a mounted encrypted-backup destination}"
: "${BACKUP_GPG_RECIPIENT:?Set BACKUP_GPG_RECIPIENT to the backup public-key fingerprint}"

umask 077
mkdir -p "$BACKUP_DIR"
timestamp="$(date -u +%Y%m%dT%H%M%SZ)"
output="$BACKUP_DIR/${PGDATABASE}-${timestamp}.dump.gpg"
tmp="${output}.partial"
trap 'rm -f "$tmp"' EXIT

pg_dump --format=custom --no-owner --no-acl \
  | gpg --batch --trust-model always --encrypt --recipient "$BACKUP_GPG_RECIPIENT" --output "$tmp"
mv "$tmp" "$output"
sha256sum "$output" > "${output}.sha256"
printf 'Encrypted backup written: %s\n' "$output"
