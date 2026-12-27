# Prove2Me submission files

The target is **Triangle.rigidity**, Lemma 4.3 of [the paper](../paper/Arithmetic-Triangle.pdf). Read the [statement and proof guide](../registry/README.md). This target has no imports from the synthetic arithmetic library.

- [theorem.json](theorem.json) contains the target name, exact preamble, formal statement, description and proposed environment pin. The statement has the deliberate target placeholder.
- [solution.lean](solution.lean) contains a top-level theorem named `solution`. Its type and proof body are taken from the independent Mathlib-only formalization.
- The proposed service environment is Lean 4.33.1 with Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Check the current environment list before creating the target. The [environment and proof format](https://prove2.me/references/prove.md) can change.

To test against that Mathlib checkout, pass absolute paths to the commands below from the checkout's root. The two files must be checked independently.

~~~bash
python3 -c 'import json,sys; r=json.load(open(sys.argv[1])); print(r["preamble"] + r["formal_statement"])' /path/to/prove2me/theorem.json > /tmp/TriangleTarget.lean
lake env lean /tmp/TriangleTarget.lean
lake env lean /path/to/prove2me/solution.lean
~~~

Use the exact target if the library already contains it. Otherwise submit the metadata as a new theorem before submitting the solution against its ID. The only successful verification record on the service would be its own passing verdict. No request was sent to the service. See [local evidence](../checks/README.md).
