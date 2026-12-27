"""Prepare an isolated, reproducible port. No downloads and no registry writes."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
ARITH = ROOT / 'arithmetic'
UPSTREAM = '0364b3e06d1c3b91010358658966a9ae79491f15'
MATHLIB = {
    '4.33.1': '0df444a360eaa60ab8c11dca51a86af692955474',
    '4.37.0': 'b19a33db3379b26e9dd8e640ee93c4f0548fca0a',
}
RENAMES = {
    **{'Mathlib.Basic.' + s: 'Mathlib.Data.' + s for s in (
        'ENNReal.Basic', 'ENNReal.Real', 'Finite.Prod', 'Finite.Sigma', 'Finite.Sum',
        'NNReal.Defs', 'Real.Basic')},
    'Mathlib.Basic.ExistsUnique': 'Mathlib.Logic.ExistsUnique',
    'Mathlib.Topology.Algebra.Group.ZPow': 'Mathlib.Topology.Algebra.Group.Basic',
    'Mathlib.Topology.Algebra.Group.ContinuousDiv': 'Mathlib.Topology.Algebra.Group.Basic',
}
IMPORT = re.compile(r'^((?:(?:public|private|meta) +)*import +(?:all +)?)([\w.]+)', re.M)


def adapt_33(rel, source, adjustments):
    """Apply named proof edits to the checked upstream snapshot only."""
    terms = {'ite_eq_left': 'if_pos', 'ite_eq_right': 'if_neg',
             'dite_eq_left': 'dif_pos', 'dite_eq_right': 'dif_neg'}
    def rename(m):
        adjustments.append(dict(file=rel, old=m[0], new=terms[m[0]]))
        return terms[m[0]]
    source = re.sub(r'\b(?:d?ite_eq_(?:left|right))\b', rename, source)
    prefix = 'OAI/NumberTheory/BirchSwinnertonDyer/BSD/'
    patches = {
        'P1/Interpolation/Rademacher.lean': (
            'eLpNorm_one_eq_lintegral_enorm hp.aestronglyMeasurable,\n'
            '    ← hs,Lp.norm_def]\n'
            '  exact ENNReal.toReal_mono hp.ne (eLpNorm_le_eLpNorm_of_exponent_le (by norm_num))',
            'eLpNorm_one_eq_lintegral_enorm,\n'
            '    ← hs,Lp.norm_def]\n'
            '  exact ENNReal.toReal_mono hp.2.ne (eLpNorm_le_eLpNorm_of_exponent_le (by norm_num) hp.1)'),
        'P2/Minor.lean': ('Set.equivOfEq', 'Equiv.setCongr'),
        'SharedCat/Parts.lean': ('Limits.Sigma.ι_comp_desc', 'Limits.Sigma.ι_desc'),
        'H/Stairs.lean': ('  rw [hd] at t\n  rw [← t]',
                          '  rw [hd] at t\n  change MvPolynomial.coeff d P = moment z i (d ())\n  rw [← t]'),
    }
    for file, (old, new) in patches.items():
        if rel == prefix + file:
            if source.count(old) != 1:
                raise SystemExit(f'Unexpected occurrence count in {rel}')
            source = source.replace(old, new)
            adjustments.append(dict(file=rel, old=old, new=new))
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('upstream', type=Path, help='OpenAI math/lean directory')
    parser.add_argument('mathlib', type=Path, help='Target mathlib checkout')
    parser.add_argument('out', type=Path, help='New directory outside the checkouts')
    args = parser.parse_args()
    version = (args.mathlib / 'lean-toolchain').read_text().strip().removeprefix('leanprover/lean4:v')
    if version not in MATHLIB:
        raise SystemExit(f'Unsupported Lean version {version}')
    out = args.out.resolve()
    for root in [ROOT, args.upstream.resolve(), args.mathlib.resolve()]:
        if out.is_relative_to(root):
            raise SystemExit('Use a separate output directory')
    if out.exists():
        raise SystemExit('Output already exists')
    files = {}
    for row in (ARITH / 'upstream.sha256').read_text().splitlines():
        digest, rel = row.split()
        data = (args.upstream / rel).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise SystemExit(f'Unexpected upstream bytes in {rel}')
        files[rel] = data
    for f in ARITH.glob('*.lean'):
        if f.name != 'Axioms.lean':
            files[f.name] = f.read_bytes()
    files['FullSolution.lean'] = (ROOT / 'full/FullSolution.lean').read_bytes()
    changes, math, graph, adjustments = [], set(), {}, []
    for rel, data in files.items():
        name = rel[:-5].replace('/', '.')
        imports = []

        def translate(m):
            old = m[2]
            new = RENAMES.get(old, old) if version == '4.33.1' else old
            if new != old:
                changes.append(dict(file=rel, old=old, new=new))
            if new.startswith('Mathlib.'):
                math.add(new)
            elif not new.startswith('Lean.'):
                imports.append(new)
            return m[1] + new

        source = IMPORT.sub(translate, data.decode())
        if version == '4.33.1':
            source = adapt_33(rel, source, adjustments)
        files[rel] = source.encode()
        graph[name] = sorted(set(imports))
    unknown = {x for xs in graph.values() for x in xs}.difference(graph)
    missing = {m for m in math if not (args.mathlib / (m.replace('.', '/') + '.lean')).is_file()}
    if unknown or missing:
        raise SystemExit(f'Unresolved imports {sorted(unknown | missing)}')
    seen, stack = set(), ['FullSolution']
    while stack:
        n = stack.pop()
        if n not in seen:
            seen.add(n)
            stack.extend(graph[n])
    if seen != set(graph):
        raise SystemExit(f'Unexpected extra source files {sorted(set(graph) - seen)}')
    out.mkdir(parents=True)
    for rel, data in files.items():
        file = out / rel
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)
    for rel in ['LICENSE', 'NOTICE', 'arithmetic/LICENSE-OpenAI']:
        shutil.copyfile(ROOT / rel, out / Path(rel).name)
    info = dict(version=version, expected_mathlib=MATHLIB[version], upstream=UPSTREAM,
                files=len(files), changed_imports=len(changes),
                import_files=len({x['file'] for x in changes}),
                proof_edits=len(adjustments), proof_files=len({x['file'] for x in adjustments}),
                distinct_renames=len({x['old'] for x in changes}), mathlib_imports=len(math))
    (out / 'lean-toolchain').write_text(f'leanprover/lean4:v{version}\n')
    (out / 'mathlib.list').write_text('\n'.join(sorted(math)) + '\n')
    (out / 'report.json').write_text(json.dumps(dict(**info, changes=changes, adjustments=adjustments), indent=2) + '\n')
    (out / 'graph.json').write_text(json.dumps(graph, indent=2, sort_keys=True) + '\n')
    print(json.dumps(info, indent=2))


if __name__ == '__main__':
    main()
