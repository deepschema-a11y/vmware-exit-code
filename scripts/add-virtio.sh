# add-virtio.sh
#!/usr/bin/env bash
set -euo pipefail
if command -v dracut >/dev/null; then
  dracut -f --add-drivers "virtio_blk virtio_scsi virtio_net"
else
  printf '%s\n' virtio_blk virtio_scsi virtio_net >> /etc/initramfs-tools/modules
  update-initramfs -u
fi
