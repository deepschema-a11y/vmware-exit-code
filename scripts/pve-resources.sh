# pve-resources.sh
#!/usr/bin/env bash
set -euo pipefail
: "${PVE_HOST:?}" "${PVE_TOKEN:?}"
curl -s -H "Authorization: PVEAPIToken=$PVE_TOKEN" \
  "https://$PVE_HOST:8006/api2/json/cluster/resources?type=vm"
