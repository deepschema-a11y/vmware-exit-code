# pbs-job.sh
#!/usr/bin/env bash
set -euo pipefail
vzdump 101 102 103 --storage pbs-marlow --mode snapshot --notes-template '{{guestname}}'
