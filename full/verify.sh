#!/usr/bin/env bash
# Invoked by arithmetic/verify.sh --full after the project's 28 modules have passed.
set -eu -o pipefail
here="$(cd "$(dirname "$0")" && pwd)"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build:${LEAN_PATH:-}"
[[ "$(lean --version)" == *"version 4.34.1,"* ]]
cd "$here"
lean -j2 -DautoImplicit=false --root="$here" -o "$build/FullChallenge.olean" FullChallenge.lean
lean -j2 -DautoImplicit=false -DwarningAsError=true --root="$here" -o "$build/FullSolution.olean" FullSolution.lean
LEAN_NUM_THREADS=1 leanchecker -v FullSolution
lean -j2 -DautoImplicit=false -DwarningAsError=true AuditFull.lean | tee "$build/audit"
grep -Fxq "'ArithmeticTriangle.full' depends on axioms: [propext, Classical.choice, Quot.sound]" "$build/audit"
sed 's/^theorem ArithmeticTriangle.full /theorem ArithmeticTriangle.reference /' FullChallenge.lean > "$build/FullReference.lean"
lean -j2 -DautoImplicit=false --root="$build" -o "$build/FullReference.olean" "$build/FullReference.lean"
lean -j2 -DautoImplicit=false -DwarningAsError=true Compare.lean
echo 'Local full theorem checks passed.'
bash "$here/verify_root.sh"
if [[ -n "${TRIANGLE_EXTRACTOR:-}" ]]; then
  cd "$build"
  python3 "$here/census.py" prepare "$TRIANGLE_EXTRACTOR"
  lean -j2 graph.lean
  python3 "$here/census.py" report decl_graph.jsonl > census.json
  cmp census.json "$here/census.json"
  cmp definition-spans.tsv "$here/definition-spans.tsv"
  echo 'Declaration census reproduced.'
fi
