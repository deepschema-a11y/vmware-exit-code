# guest-check.sh
#!/usr/bin/env bash
lspci | grep -Ei 'virtio|scsi|ethernet'
grep -o -w 'aes\|avx2' /proc/cpuinfo | sort -u
free -m
