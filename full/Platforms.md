# Verification on Palomar and Prove2Me

Checked 27 December 2026. The [full statement](FullChallenge.lean) is the scope for both platforms. The [local comparison](native-checks.txt) passed on the native checkout. There is no hosted verification ID. The `.in` files are templates and should stay out of submission discovery until their dependencies are supported.

## Native inputs

| Input | Revision |
| --- | --- |
| Lean | 4.34.1 |
| [OpenAI math](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/lean) | `0364b3e06d1c3b91010358658966a9ae79491f15` |
| [Mathlib](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) | `d13f23b723b8a846827a245b89c10fc7d3f11612` |

The two imports in the statement are `BSD.P2.Synthetic.Stats` and `BSD.P1.SignedOrder` below `OAI.NumberTheory.BirchSwinnertonDyer`. Their transitive source imports reach 1,017 OpenAI files. The [proof](FullSolution.lean) imports the project's `Examples` module privately. Its full source closure contains 1,082 OpenAI files and 29 local files including the root. These counts come from the source imports. The [declaration census](README.md) answers a different question about which parts are used in the elaborated proof.

## Palomar

[Policy, especially §2.4](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) · [Toolchain rules](https://github.com/PalomarRegistry/PalomarSubmission/blob/main/toolchains.json) · [Maintainer discussion channel](https://palomar-registry.org/about) · [Submission portal](https://submit.palomar-registry.org/)

1. Resolve the statement imports first. Palomar restricts the recursive imports of a Challenge to Lean, verified Mathlib, qualifying Tau Ceti and CSLib revisions and the dependencies allowed by that policy. A separately pinned GitHub package can supply proof-only imports. It cannot supply the actual types in this statement under the current rule. Ask whether a reviewed release of the required OpenAI definitions could qualify. Another route is upstreaming the required definitions to an accepted library and proving explicit equivalence to the original ones.
2. If a direct restatement in Mathlib is attempted, audit all definitions, especially the meaning of `Stat`, the normalization, the Euler characteristic and the Artin multiplicities. The present Challenge is 41 lines. Directly copying even the [identified non-theorem lines](definition-spans.tsv) would exceed the 1,000-line cap before adding the statement. A concise equivalent formulation would require mathematical and Lean work. The other hard limit is 100 KiB. Keep the correspondence proof with the submission.
3. Port the chosen formulation and supporting proof to a permitted Lean release. The recorded minimum is 4.35.0-rc2. The 4.37.0 source probe below checks import names only. Commit the exact Lake manifest and include all proof modules in the Lake project or in publicly pinned packages. Make sure the Challenge imports only approved modules, and check every project Lean file against the module rules.
4. Start from the [comparison template](comparator.json.in) and [metadata template](formalization.yaml.in). The latter passed the v0.4 schema check locally. Update paths and provenance for the actual port. Run `lake comparator` on the complete project, inspect its dependency report, then submit the verified public commit through the portal. Review the rendered statement and record the entry ID after registration.

**Question for the Palomar maintainers**

> Could a reviewed, version-pinned release of the OpenAI synthetic arithmetic definitions qualify for Challenge imports under §2.4? [Our statement](https://github.com/jacobalansussman/arithmetic-triangle/blob/main/full/FullChallenge.lean) needs the original synthetic statistic, Euler characteristic and Artin multiplicities. The custom proof library is used only by the Solution. Here is our [source inventory](https://github.com/jacobalansussman/arithmetic-triangle/blob/main/full/definition-spans.tsv). Would you prefer an approved upstream library for these definitions, or is there a review process for a separate pinned dependency?

## Prove2Me

[FAQ and maintainer contact](https://prove2.me/faq) · [Environment and proof format](https://prove2.me/references/prove.md) · [Full project guide](https://prove2.me/references/upload_full_project.md)

1. Check the authenticated `GET /api/v1/environments` response before committing to a port. The public instructions list 4.33.1, 4.30.0 and 4.29.0-rc3. The authenticated list was unavailable during this check. A matching Lean release also needs the right Mathlib revision and access to every imported definition and proof.
2. Ask first about hosting the pinned upstream library in a matching environment. An environment with only Mathlib would still leave the OpenAI imports unresolved. If hosting the library is possible, extract and verify the local 29-module development against it. Otherwise port the whole participating tree within one environment. The [backport experiment](#port-experiment) starts that work for 4.33.1.
3. After a complete build, run both official extraction scripts for the final sources. Stage 1 covers the entire graph. Stage 2 must run on every participating module. Generate definition bundles, theorem targets and independent solutions from the recorded declaration and reference positions. Preserve instances, constructor dependencies and attribution. Prove every mathematical input rather than installing it as an axiom. The native root [theorem](native-root/theorem.json.in) and [answer](native-root/solution.lean.in) show the intended type and proof boundary. Their imports must be mapped to available nodes before use.
4. Use an editable mission proposal for review. Compare the resulting root to the native statement and inspect how each upstream definition was supplied. Only submit after checking names, sources, environment and publication terms. Obtain accepted proofs of every required dependency. Record the root theorem ID, environment, accepted submission and any outstanding dependencies. An accepted reduction with open child goals is incomplete.

**Question for the Prove2Me maintainers**

> Could Prove2Me support Lean 4.34.1 with Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` and a pinned installation of the OpenAI synthetic arithmetic modules from `openai/math@0364b3e06d1c3b91010358658966a9ae79491f15`? [The full theorem and local checks](https://github.com/jacobalansussman/arithmetic-triangle/tree/main/full) include the ordered trace and all three equal-energy signs. Your dependency extractor found 26,221 upstream records and 183 local ones when we included instance roots. Is a shared upstream environment feasible, or should we plan a joint import of this library as reusable verified nodes?

## Port experiment

[port.py](port.py) checks the upstream source hashes and generates a separate copy, a source import graph, a Mathlib target list and a report of edits. It refuses to overwrite a directory. [check_port.py](check_port.py) elaborates modules in dependency order and records errors separately from modules blocked by earlier errors. Neither script contacts a registry.

| Target Lean | Expected Mathlib commit | Source check |
| --- | --- | --- |
| 4.33.1 | `0df444a360eaa60ab8c11dca51a86af692955474` | 20 import edits in 18 files. Four conditional rewrite names and four additional proof adaptations are tracked in the generated report. |
| 4.37.0 | `b19a33db3379b26e9dd8e640ee93c4f0548fca0a` | All 430 direct Mathlib paths exist. Full elaboration has not been tested at this version. |

**The 4.33.1 experiment passed all 82 independent files.** The [file-by-file results](leaves-4.33.1.tsv) give SHA-256 digests of the ported inputs. The first import-only pass succeeded on 66 files. After the first proof edits, 81 passed. The last file, `P1.Interpolation.Rademacher`, passed elaboration and kernel replay separately after the probability-measure norm estimate was adapted. The other 81 inputs were byte-identical to the preceding passing run. The 82 include 81 upstream modules and the local `Completion` module. The remaining 1,029 modules are untested on this version, including the arithmetic root. The generator applies some name changes to those modules as well. Review them during the rest of the port.

Use a clean checkout of the expected Mathlib commit. Set the paths below before running. The target directory should be outside all three checkouts.

~~~bash
PROJECT=/path/to/arithmetic-triangle
UPSTREAM=/path/to/openai-math/lean
OUT=/path/to/new-port
cd /path/to/mathlib4
test "$(git rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
python3 "$PROJECT/full/port.py" "$UPSTREAM" "$PWD" "$OUT"
mapfile -t targets < "$OUT/mathlib.list"
lake exe cache get "${targets[@]}"
lake env python3 "$PROJECT/full/check_port.py" "$OUT" --leaves
lake env python3 "$PROJECT/full/check_port.py" "$OUT"
~~~

A leaf here is a module with no dependencies on other project or OpenAI files. A passing leaf test says nothing about the remaining imports or the root proof. Use a fresh directory after editing the port script. Check the final proof against the original formal statement and repeat kernel replay and axiom inspection after every change of environment.
