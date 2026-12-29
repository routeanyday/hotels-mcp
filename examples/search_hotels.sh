#!/usr/bin/env bash
set -euo pipefail

LOCATION="${1:-Barcelona}"
CHECK_IN="${2:-2027-03-10}"
CHECK_OUT="${3:-2027-03-14}"

AUTH_ARGS=()
if [[ -n "${ROUTEANYDAY_API_KEY:-}" ]]; then
  AUTH_ARGS=(-H "Authorization: Bearer ${ROUTEANYDAY_API_KEY}")
fi

curl -sS -X POST "https://routeanyday.com/v1/hotels/search" \
  -H "Content-Type: application/json" \
  "${AUTH_ARGS[@]}" \
  -d "{
    \"location\": \"${LOCATION}\",
    \"check_in\": \"${CHECK_IN}\",
    \"check_out\": \"${CHECK_OUT}\",
    \"guests\": {\"adults\": 2},
    \"currency\": \"USD\",
    \"limit\": 5
  }" | python3 -m json.tool
