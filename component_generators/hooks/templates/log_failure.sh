#!/usr/bin/env bash
set -euo pipefail

NOW=$(date '+%Y-%m-%dT%H:%M:%S%z')
read -r PAYLOAD || true
echo "${NOW} :: catalog-hook payload: ${PAYLOAD}" >> hooks/logs/catalog-alerts.log
