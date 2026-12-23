# fio-mixed.sh
#!/usr/bin/env bash
set -euo pipefail
target="${1:-/var/tmp/fio.test}"
fio --name=mixed --filename="$target" --size=8G --rw=randrw --rwmixread=70 \
    --bs=8k --iodepth=32 --numjobs=4 --ioengine=libaio --direct=1 \
    --runtime=300 --time_based --group_reporting --output-format=json
