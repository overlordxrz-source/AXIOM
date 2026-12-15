#!/bin/sh
# Explicit invocation only. Network sends RFC3161 SHA256 imprint and nonce, not file bytes.
set -eu
file=${1:?file}
dir=${2:?new receipt directory}
test -f "$file"
git ls-files --error-unmatch -- "$file" >/dev/null
git diff --exit-code HEAD -- "$file" >/dev/null
mkdir "$dir"
openssl ts -query -data "$file" -sha256 -cert -out "$dir/request.tsq"
for name in digicert sectigo; do
  curl --max-time 30 -fsS -H 'Content-Type: application/timestamp-query' \
    --data-binary "@$dir/request.tsq" "http://timestamp.$name.com" -o "$dir/$name.tsr"
done
sh scripts/verify_stamp.sh "$file" "$dir"
