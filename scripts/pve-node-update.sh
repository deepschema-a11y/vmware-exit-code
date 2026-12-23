# pve-node-update.sh
#!/usr/bin/env bash
set -euo pipefail
pvecm status | grep -q "Quorate: *Yes" || { echo "not quorate"; exit 1; }
if command -v ceph >/dev/null; then ceph health | grep -q HEALTH_OK || { echo "ceph not healthy"; exit 1; }; fi
apt-get update
apt-get dist-upgrade
echo "review output, then reboot"
