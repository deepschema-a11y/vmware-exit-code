# ceph-watch.sh
#!/usr/bin/env bash
ceph -s
ceph health detail
ceph osd df tree
ceph osd pool ls detail
