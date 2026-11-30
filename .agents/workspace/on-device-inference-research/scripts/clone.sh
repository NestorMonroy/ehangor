#!/bin/bash
# usage: clone.sh name url dir1 dir2 ...
name=$1; url=$2; shift 2
dest=/tmp/ref141/$name
if [ -d "$dest/.git" ]; then echo "exists $name"; exit 0; fi
git clone --depth 1 --filter=blob:none --sparse "$url" "$dest" >/tmp/scripts141inf/$name.log 2>&1 || { echo "FAIL clone $name"; tail -3 /tmp/scripts141inf/$name.log; exit 1; }
cd "$dest" && git sparse-checkout set "$@" >>/tmp/scripts141inf/$name.log 2>&1 || echo "WARN sparse $name"
echo "OK $name $(git rev-parse HEAD) $(du -sh . | cut -f1)"
