# mtu-check.sh
#!/usr/bin/env bash
# tests a 9000 byte path without fragmentation
for h in "$@"; do
  if ping -c 2 -M do -s 8972 "$h" >/dev/null 2>&1; then echo "$h ok"; else echo "$h FAIL"; fi
done
