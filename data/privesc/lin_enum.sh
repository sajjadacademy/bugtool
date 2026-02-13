#!/bin/bash
# EPTool Linux Enum Stub
echo "--- System Info ---"
uname -a
id
hostname
echo "--- Sudo Rights ---"
sudo -l
echo "--- SUID Files ---"
find / -perm -4000 2>/dev/null
echo "--- World Writable ---"
find / -w -type f 2>/dev/null
