#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R grammar.js queries test sample.sprig "$work/"
cd "$work"
tree-sitter generate --abi 14
tree-sitter test
for query in queries/*.scm; do
  tree-sitter query "$query" sample.sprig > captures
  grep -q 'capture:' captures
  if [ "$query" = queries/highlights.scm ]; then
    for name in keyword variable number string comment; do
      grep -qw "$name" captures
    done
  fi
done
