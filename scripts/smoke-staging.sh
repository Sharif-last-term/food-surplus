#!/usr/bin/env bash
set -euo pipefail

STAGING_URL="${1:?Usage: scripts/smoke-staging.sh <https://staging-domain> [expected-sha]}"
EXPECTED_REV="${2:-}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== 1. Running repository smoke check (web page + /api/health + PostgreSQL) ==="
"${SCRIPT_DIR}/smoke" "${STAGING_URL}"

echo "=== 2. Checking HTTPS headers & deployed revision ==="
HEADERS="$(curl -fsSIL --max-time 15 "${STAGING_URL%/}/")"
echo "$HEADERS" | grep -iE "^(HTTP/|x-app-revision:)"

if [ -n "$EXPECTED_REV" ]; then
  ACTUAL_REV="$(echo "$HEADERS" | awk -F': ' 'tolower($1)=="x-app-revision"{gsub(/\r/,"",$2); print $2}' | tail -n1)"
  if [ "$ACTUAL_REV" != "$EXPECTED_REV" ]; then
    echo "ERROR: Revision mismatch. Expected=$EXPECTED_REV Actual=$ACTUAL_REV"
    exit 1
  fi
  echo "OK: Deployed revision matches $EXPECTED_REV"
fi

echo "=== 3. Checking proxy rate limit on POST /api/sessions (sign-in) ==="
GOT_429=0
for i in $(seq 1 10); do
  CODE="$(curl -sS -o /dev/null -w "%{http_code}" -X POST \
    -H "Content-Type: application/json" \
    -d '{"email":"ratelimit@example.com","password":"synthetic-invalid-password"}' \
    "${STAGING_URL%/}/api/sessions")"
  echo "Attempt $i -> HTTP $CODE"
  case "$CODE" in
    401) ;;
    429)
      GOT_429=1
      break
      ;;
    *)
      echo "ERROR: Expected HTTP 401 or 429 from sign-in." >&2
      exit 1
      ;;
  esac
done

if [ "$GOT_429" -ne 1 ]; then
  echo "ERROR: Expected HTTP 429 from proxy rate limit on /api/sessions"
  exit 1
fi
echo "OK: Proxy rate limit enforced (HTTP 429)."
