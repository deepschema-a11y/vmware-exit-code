# zfs-replica.sh
#!/usr/bin/env bash
set -euo pipefail
pvesr create-local-job 101-0 pve2 --schedule "*/15"
pvesr status
