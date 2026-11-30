#!/bin/bash
# usage: verify_copy.sh <repo> <commit> <copydir>
set -o pipefail
repo=$1; c=$2; d=$3
git -C "$repo" ls-tree -r "$c" -- src tests | awk '$2=="blob"{print $3"\t"$4}' | sort -k2 > tree.tsv
(cd "$d" && find src tests -type f | sort | git hash-object --stdin-paths --no-filters | paste - <(find src tests -type f | sort)) | sort -k2 > copy.tsv
echo "tree=$(wc -l < tree.tsv) copy=$(wc -l < copy.tsv)"
join -t $'\t' -1 2 -2 2 tree.tsv copy.tsv | awk -F'\t' '$2!=$3' | wc -l | sed 's/^/differing=/'
comm -23 <(cut -f2 tree.tsv) <(cut -f2 copy.tsv) | wc -l | sed 's/^/missing_in_copy=/'
comm -13 <(cut -f2 tree.tsv) <(cut -f2 copy.tsv) | wc -l | sed 's/^/extra_in_copy=/'
