# time-check.sh
#!/usr/bin/env bash
chronyc tracking
chronyc sources -v
timedatectl
