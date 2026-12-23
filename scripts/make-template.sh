# make-template.sh
#!/usr/bin/env bash
set -euo pipefail
id=9000; img="$1"
qm create $id --name tmpl-linux --memory 2048 --cores 2 --net0 virtio,bridge=vmbr0 --scsihw virtio-scsi-single
qm set $id --scsi0 local-zfs:0,import-from="$img"
qm set $id --ide2 local-zfs:cloudinit --boot order=scsi0
qm template $id
