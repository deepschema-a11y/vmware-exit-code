# cluster-create.sh
#!/usr/bin/env bash
set -euo pipefail
pvecm create marlow --link0 10.10.10.11 --link1 10.10.11.11
# on each further node:
# pvecm add 10.10.10.11 --link0 10.10.10.12 --link1 10.10.11.12
