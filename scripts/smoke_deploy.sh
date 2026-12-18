#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-https://logistics.example.org}"
EXPECTED_STATUS="${2:-ok}"

echo "Checking TLS & /health on ${BASE_URL}..."
BODY=$(curl -fsS --max-time 10 "${BASE_URL}/health")
echo "Response: ${BODY}"
echo "${BODY}" | grep -q "\"status\":\"${EXPECTED_STATUS}\"\|${EXPECTED_STATUS}"

echo "Checking security headers..."
curl -fsSI --max-time 10 "${BASE_URL}/health" | grep -qi "x-content-type-options: nosniff"

echo "Smoke check PASSED."
