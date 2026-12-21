#!/usr/bin/env bash
set -euo pipefail

INPUT="$(cat)"
FILE_PATH="$(printf '%s' "$INPUT" | python3 -c "import sys,json; d=json.load(sys.stdin); print((d.get('tool_input') or {}).get('file_path',''))")"

# Allow opt-in override only when explicitly exported for a verified spec/contract update
if [[ "${ALLOW_TEST_MUTATION:-0}" == "1" ]]; then
  exit 0
fi

if [[ "$FILE_PATH" =~ (^|/)(tests?|__tests__|spec|e2e)/ || "$FILE_PATH" =~ \.(test|spec)\.(ts|tsx|js|jsx|py)$ || "$FILE_PATH" == *"test_"*".py" ]]; then
  if [[ -f "$FILE_PATH" ]]; then
    echo "Blocked edit to existing test file '$FILE_PATH'. Preserve test immutability or set ALLOW_TEST_MUTATION=1 after explicit user approval." >&2
    exit 2
  fi
fi

exit 0
