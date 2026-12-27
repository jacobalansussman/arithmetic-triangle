#!/usr/bin/env bash
# Use a clean Mathlib checkout at the Prove2Me revision.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mathlib="${1:?Specify the path to a Mathlib checkout at 0df444a360eaa60ab8c11dca51a86af692955474}"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
python3 - "$root" "$work" <<'PY'
from pathlib import Path
import sys,json
r,w = map(Path,sys.argv[1:])
t=json.loads((r/'prove2me/theorem.json').read_text())
(w/'ProveTarget.lean').write_text(t['preamble']+t['formal_statement'])
s=(r/'prove2me/solution.lean').read_text()
assert s.startswith(t['preamble']+t['formal_statement'].replace('Triangle.rigidity','solution').removesuffix(' sorry\n')+'\n')
assert 'sorry' not in s
(w/'ProveAnswer.lean').write_text(s)
(w/'ProofAudit.lean').write_text('module\nimport ProveAnswer\n#print axioms solution\n')
PY
cd "$mathlib"
test "$(git rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
git diff --quiet HEAD -- lean-toolchain lake-manifest.json lakefile.lean Mathlib
lean --version | grep -F 'version 4.33.1,'
lake exe cache get Mathlib.Analysis.SpecificLimits.Basic
lake env lean --root="$work" "$work/ProveTarget.lean"
lake env lean --root="$work" -o "$work/ProveAnswer.olean" "$work/ProveAnswer.lean"
lake env bash -c 'export LEAN_PATH="$1:$LEAN_PATH"; leanchecker -v ProveAnswer; lean --root="$1" "$1/ProofAudit.lean"' _ "$work"
