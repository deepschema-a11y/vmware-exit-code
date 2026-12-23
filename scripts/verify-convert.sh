# verify-convert.sh
#!/usr/bin/env bash
set -euo pipefail
src="$1"; dst="$2"
qemu-img convert -p -f vmdk -O qcow2 "$src" "$dst"
qemu-img compare -f vmdk -F qcow2 "$src" "$dst"
