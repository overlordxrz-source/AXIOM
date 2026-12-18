#!/bin/zsh
# Detached Mathlib setup: toolchain, dependency clone, prebuilt cache. Writes fetch.log.
set -e
export PATH=$HOME/.elan/bin:$PATH
echo "start $(date -u)"
elan toolchain install $(cat lean-toolchain)
lake update
lake exe cache get
echo "cache done $(date -u)"
lake build F010
echo "build done $(date -u)"
