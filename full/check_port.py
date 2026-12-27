"""Run a clean elaboration pass over a tree made by port.py. Use lake env."""
import argparse
import concurrent.futures
import graphlib
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    parser.add_argument('--leaves', action='store_true', help='Only files importing Lean and Mathlib directly')
    parser.add_argument('--jobs', type=int, default=2)
    args = parser.parse_args()
    src = args.path.resolve()
    version = (src / 'lean-toolchain').read_text().strip().split(':v')[1]
    actual = subprocess.check_output(['lean', '--version'], text=True)
    if f'version {version},' not in actual:
        sys.exit(f'Expected {version}, found {actual}')
    print(actual.strip(), flush=True)
    graph = json.loads((src / 'graph.json').read_text())
    if args.leaves:
        graph = {m: ds for m, ds in graph.items() if not ds}
    order = graphlib.TopologicalSorter(graph)
    order.prepare()
    build = src / ('leaf-build' if args.leaves else 'full-build')
    build.mkdir()
    env = os.environ.copy()
    env['LEAN_PATH'] = os.pathsep.join([str(build)] + [
        str(Path(x).resolve()) for x in env.get('LEAN_PATH', '').split(os.pathsep) if x])
    passed, failed, blocked = set(), set(), set()

    def check(mod):
        file = Path(*mod.split('.'))
        obj = (build / file).with_suffix('.olean')
        obj.parent.mkdir(exist_ok=True, parents=True)
        opts = ['-Dbackward.isDefEq.respectTransparency=false'] if mod.startswith('OAI.') else [
            '-DwarningAsError=true']
        cmd = ['lean', '-j2', '-DautoImplicit=false', *opts, '-o', str(obj),
               str(file.with_suffix('.lean'))]
        result = subprocess.run(cmd, cwd=src, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        if result.stdout:
            obj.with_suffix('.log').write_bytes(result.stdout)
        return result.returncode == 0

    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        pending = {}
        while order.is_active():
            for mod in sorted(order.get_ready(), key=lambda m: (src / Path(*m.split('.'))).with_suffix('.lean').stat().st_size):
                if not all(x in passed for x in graph[mod]):
                    blocked.add(mod)
                    order.done(mod)
                else:
                    pending[pool.submit(check, mod)] = mod
            if not pending:
                continue
            done, _ = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED)
            for task in done:
                mod = pending.pop(task)
                ok = task.result()
                (passed if ok else failed).add(mod)
                print('pass' if ok else 'fail', mod, flush=True)
                order.done(mod)
    report = dict(passed=sorted(passed), failed=sorted(failed), blocked=sorted(blocked))
    (build / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    print({k: len(v) for k, v in report.items()})
    sys.exit(int(bool(failed or blocked)))


if __name__ == '__main__':
    main()
