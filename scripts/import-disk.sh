# import-disk.sh
#!/usr/bin/env bash
set -euo pipefail
vmid="$1"; vmdk="$2"; storage="$3"
qemu-img info "$vmdk"
qm disk import "$vmid" "$vmdk" "$storage"
