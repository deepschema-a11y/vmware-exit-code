# connections.sh
#!/usr/bin/env bash
# run on a Linux guest; appends established peers every run
ss -Htn state established | awk '{print $3, $4}' |
  sed "s/^/$(hostname) /" >> /var/tmp/peers.log
