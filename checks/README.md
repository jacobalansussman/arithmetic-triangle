# Verification evidence

## Combined theorem

The [combined target](../full/FullChallenge.lean) states Theorem 1.1 and Corollary 1.2 together. The [proof](../full/FullSolution.lean) derives explicit absolute summability for every irreducible representation in addition to the statements below. See the [native verification instructions](../full/README.md). The two legacy format tests below concern only the abstract lemma.

## Full arithmetic result

The [original verified bundle](verified-original.zip) preserves the exact original 28 proof files, Axioms.lean, verification script, input manifest and result log. Extract into an empty directory and follow [the build instructions](../arithmetic/README.md) from there. The [plain-text log](original-replay.txt) includes statements and the axiom report. These are the primary reproduction materials for Theorem 1.1 and Corollary 1.2.

Lean 4.34.1 checked all 28 original modules. Each was replayed by leanchecker against its compiled imports. The audit examined 100 declarations and found only propext, Classical.choice and Quot.sound. The input list covers 1,082 OpenAI sources checked at the upstream revision. This work does not replay all of Mathlib, construct the upstream systems from scratch, or machine-check the paper-to-source correspondence.

The browsable [source edition](../arithmetic/README.md) uses module headers, public imports and exported sections. Two short proof steps use public application lemmas in place of unfolding upstream definitions. These occur in SACPlus.muProduct and SACPlus.Piece.underRoof. A historical comment in Triangle was corrected. The mathematical statements did not change. The preserved log belongs to the exact files in the archive.

## One-sided rigidity

Lean 4.37.0 checked the separate [Solution](../registry/Solution.lean). The Challenge and Solution have identical statements. The [local replay](registry.txt) reports only the three standard axioms. There is one intentional statement placeholder in Challenge.lean, excluded from the dependency graph of Solution.lean. No successful Comparator or platform verdict is asserted.

## Release checks

The release check compared the Challenge and Solution statements, the Prove2Me target and answer types, the proof bodies, all file links and the preserved Lean audit. The [project metadata](../registry/formalization.yaml) passed the v0.4 JSON Schema.

Every modular proof file compiled with warnings treated as errors. Separate leanchecker processes replayed [all 28 modules](modular-replay.txt) against their imports. The [100-declaration report](modular-axioms.txt) matches the original transcript after removing the module system's printed `@[expose]` annotations. The theorem types, inspected definitions and axiom dependencies agree.

The [platform-format test](prove2me.txt) used Lean 4.33.1 with the indicated Mathlib revision. The test target has the expected placeholder warning. The answer compiled separately with warnings as errors and passed local kernel replay and axiom inspection. This is a local result. There is no hosted verification ID. The [repeatable test](check-portable.sh) uses a clean checkout of the same Mathlib revision.
