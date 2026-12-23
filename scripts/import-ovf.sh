# import-ovf.sh
#!/usr/bin/env bash
set -euo pipefail
vmid="$1"; ovf="$2"; storage="$3"
qm importovf "$vmid" "$ovf" "$storage"
qm set "$vmid" --net0 virtio,bridge=vmbr0,tag="${4:-20}"
