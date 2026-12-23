# after-import.sh
#!/usr/bin/env bash
set -euo pipefail
id="$1"
qm set "$id" --agent enabled=1
qm set "$id" --cpu x86-64-v2-AES
qm config "$id"
