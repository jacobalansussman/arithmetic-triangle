"""Build a native root preview from Prove2Me Stage 2 facts, without uploading."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = 'ArithmeticTriangle.full'


def main():
    if len(sys.argv) != 3:
        raise SystemExit('Usage: root_draft.py sketch.jsonl output_directory')
    out = Path(sys.argv[2])
    facts = [json.loads(s) for s in Path(sys.argv[1]).read_text().splitlines()]
    [decl] = [r for r in facts if r['kind'] == 'decl' and r['nameText'] == ROOT]
    raw = (HERE / 'FullSolution.lean').read_bytes()
    start = decl['docstring']['end']['offset']
    head = raw[start:decl['valStart']['offset']].decode().lstrip()
    proof = raw[decl['valStart']['offset']:decl['declEnd']['offset']].decode()
    pre = raw[:decl['declStart']['offset']].decode()
    name = 'theorem ' + ROOT
    if not head.startswith(name + ' ') or not proof.startswith(':= by'):
        raise SystemExit('Stage 2 facts do not match this source')
    target_pre = pre.replace('import Examples\n', '')
    stub = head + ':= by\n  sorry\n'
    expected = target_pre + raw[decl['declStart']['offset']:start].decode() + '\n' + stub
    if expected != (HERE / 'FullChallenge.lean').read_text():
        raise SystemExit('Challenge mismatch')
    draft = dict(theorem_name=ROOT, preamble=target_pre, formal_statement=stub,
                 description='Theorem 1.1 and Corollary 1.2. The ordered trace formula, absolute '
                             'convergence, level independence and equal-energy sign examples '
                             'for synthetic statistics and normalized systems on three axes.',
                 env='d13f23b723b8a846827a245b89c10fc7d3f11612')
    out.mkdir(parents=True)
    (out / 'theorem.json.in').write_text(json.dumps(draft, ensure_ascii=False, indent=2) + '\n')
    (out / 'Answer.lean').write_text(pre + 'theorem solution' + head[len(name):] + proof + '\n')
    (out / 'Target.lean').write_text(target_pre + stub)
    print('Root draft only. Requires the native imports and a matching verifier environment.')


if __name__ == '__main__':
    main()
