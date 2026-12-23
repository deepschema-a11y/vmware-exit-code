# multipath-check.sh
#!/usr/bin/env bash
multipath -ll
pvs -o pv_name,vg_name,pv_size,pv_free
