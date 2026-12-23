# postcheck.sh
#!/usr/bin/env bash
# usage: postcheck.sh host port [port...]
host="$1"; shift
ping -c 2 "$host" >/dev/null && echo "ping ok" || echo "ping FAIL"
for p in "$@"; do
  timeout 3 bash -c "</dev/tcp/$host/$p" 2>/dev/null && echo "$p ok" || echo "$p FAIL"
done
