# pve-roles.sh
#!/usr/bin/env bash
set -euo pipefail
pveum role add Operator --privs "VM.Audit VM.PowerMgmt VM.Console"
pveum group add operators
pveum acl modify /vms --groups operators --roles Operator
