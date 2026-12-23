# pve-config-backup.sh
#!/usr/bin/env bash
set -euo pipefail
out="/var/backups/pve-config-$(hostname)-$(date +%F).tar.gz"
tar -czf "$out" /etc/pve /etc/network/interfaces /etc/hosts
echo "$out"
