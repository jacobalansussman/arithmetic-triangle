#!/usr/bin/env bash
# Run with the 28 native project modules on LEAN_PATH.
set -eu -o pipefail
here="$(cd "$(dirname "$0")" && pwd)"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build:${LEAN_PATH:-}"
[[ "$(lean --version)" == *"version 4.34.1,"* ]]
python3 "$here/root_draft.py" "$here/native-root/root.jsonl" "$build/preview"
cd "$build/preview"
cmp theorem.json.in "$here/native-root/theorem.json.in"
cmp Answer.lean "$here/native-root/solution.lean.in"
cp "$here/native-root/Test.lean.in" Test.lean
export LEAN_PATH="$PWD:$LEAN_PATH"
lean -j2 -DautoImplicit=false -o Target.olean Target.lean
lean -j2 -DautoImplicit=false -DwarningAsError=true -o Answer.olean Answer.lean
LEAN_NUM_THREADS=1 leanchecker -v Answer
lean -j2 -DautoImplicit=false -DwarningAsError=true Test.lean | tee report
grep -Fxq "'solution' depends on axioms: [propext, Classical.choice, Quot.sound]" report
