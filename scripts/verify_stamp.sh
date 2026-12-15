#!/bin/sh
# From repo root. Pass protocol or evidence manifest, then receipt directory.
set -eu
file=${1:?file}
dir=${2:?receipt directory}
ca=${CAFILE:-/etc/ssl/cert.pem}
for name in digicert sectigo; do
  reply="$dir/$name.tsr"
  openssl ts -verify -in "$reply" -queryfile "$dir/request.tsq" -CAfile "$ca"
  openssl ts -verify -in "$reply" -data "$file" -CAfile "$ca"
  openssl ts -reply -in "$reply" -text | grep 'Time stamp:'
done
