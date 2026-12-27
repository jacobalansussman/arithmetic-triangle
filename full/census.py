"""Summarize the Prove2Me Stage 1 graph. This never creates submission items."""
from collections import Counter, defaultdict
from pathlib import Path
from hashlib import sha256
import json
import sys

HERE = Path(__file__).resolve().parent
TARGET = 'ArithmeticTriangle.full'
DIGEST = 'e421a1d7bb1847697de699ecc6e9d66a1e47fb17c876e627fd665c4ad68db622'


def prepare(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise SystemExit('Extractor changed. Review the new version before adapting it.')
    src = data.decode()
    modules = sorted(p.stem for p in (HERE.parent / 'arithmetic').glob('*.lean') if p.stem != 'Axioms')
    names = ', '.join('`' + name for name in [*modules, 'FullSolution'])
    src = src.replace('import SumSquares\nopen Lean', 'import Lean\nimport FullSolution\nopen Lean')
    src = src.replace('let projPrefix := `SumSquares', 'let projPrefix := `OAI')
    src = src.replace('fun m => projPrefix.isPrefixOf m',
                      'fun m => projPrefix.isPrefixOf m || #[' + names + '].contains m')
    src = src.replace(r's!"\"{·}\""', '(fun n => (Lean.toJson n.toString).compress)')
    Path('graph.lean').write_text(src)


def report(path):
    with path.open() as file:
        rows = [json.loads(line) for line in file]
    index = {r['name']: r for r in rows}
    if len(index) != len(rows):
        raise SystemExit('Ambiguous names in graph')
    root = index[TARGET]
    if root['module'] != 'FullSolution' or 'SACPlus.arithmeticTriangleTrace' not in root['valueDeps']:
        raise SystemExit('Missing proof dependencies')
    ctors = defaultdict(set)
    instances = set()
    for r in rows:
        if r['kind'] == 'ctor':
            for n in r['typeDeps']:
                if index[n]['kind'] == 'inductive' and r['name'].startswith(n + '.'):
                    ctors[n].add(r['name'])
        if r['isInstance']:
            instances.add(r['name'])

    def follow(seeds, definitions_only=False):
        seen = set()
        work = list(seeds)
        while work:
            n = work.pop()
            if n in seen:
                continue
            seen.add(n)
            row = index[n]
            work.extend(ctors[n])
            work.extend(row['typeDeps'])
            if not definitions_only or row['kind'] not in {'theorem', 'opaque'}:
                work.extend(row['valueDeps'])
        return [index[n] for n in sorted(seen) if index[n]['startLine'] > 0]

    def stats(items):
        return dict(rows=len(items), modules=len({r['module'] for r in items}),
                    kinds=dict(sorted(Counter(r['kind'] for r in items).items())))

    result = {'root': TARGET, 'graph_rows': len(rows), 'instance_roots': len(instances)}
    for label, seeds in [('statement', root['typeDeps']), ('proof', [TARGET]),
                          ('proof_and_instances', [TARGET, *instances])]:
        hits = follow(seeds)
        result[label] = {
            'OpenAI': stats([r for r in hits if r['module'].startswith('OAI.')]),
            'project': stats([r for r in hits if not r['module'].startswith('OAI.')])}
    # This estimate omits every theorem body. It is not an importable subset.
    skeleton = follow(root['typeDeps'], definitions_only=True)
    spans = defaultdict(set)
    for r in skeleton:
        if r['kind'] not in {'theorem', 'opaque'}:
            spans[r['module']].update(range(r['startLine'], r['endLine'] + 1))
    result['definition_estimate'] = dict(
        direct_non_mathlib_references=len(set(root['typeDeps'])),
        reached=stats(skeleton),
        non_theorem_source_modules=len(spans),
        non_theorem_source_lines=sum(map(len, spans.values())))
    with Path('definition-spans.tsv').open('w') as f:
        print('upstream_source', 'lines', 'inclusive_ranges', sep='\t', file=f)
        for module in sorted(spans):
            ranges = []
            for line in sorted(spans[module]):
                if ranges and ranges[-1][1] + 1 == line:
                    ranges[-1][1] = line
                else:
                    ranges.append([line, line])
            file = module.replace('.', '/') + '.lean'
            print(file, len(spans[module]),
                  ','.join(f'{a}-{b}' if a != b else str(a) for a,b in ranges),
                  sep='\t', file=f)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in ('prepare', 'report'):
        raise SystemExit('Usage: census.py prepare extract_decl_graph.lean | census.py report decl_graph.jsonl')
    (prepare if sys.argv[1] == 'prepare' else report)(Path(sys.argv[2]))
