"""One exclusive detached AX6 launch; never overwrite partial results."""
import os
from pathlib import Path
import subprocess
import sys
import time


def main():
    os.chdir(Path(__file__).resolve().parents[1])
    out = Path('results/H3E2_orbit')
    out.mkdir(exist_ok=False)
    with (out/'run.jsonl').open('x') as log, (out/'stderr.log').open('x') as err, \
            (out/'rss.log').open('x') as rss:
        if os.fork():
            return
        os.setsid()
        os.dup2(err.fileno(), 2)
        os.dup2(log.fileno(), 1)
        start = time.monotonic()
        p = subprocess.Popen([sys.executable, '-u', '-m', 'experiments.h3e2_orbit'],
                             stdin=subprocess.DEVNULL, stdout=log, stderr=err,
                             env=dict(os.environ, OMP_NUM_THREADS='4', OPENBLAS_NUM_THREADS='1'))
        try:
            while p.poll() is None:
                elapsed = time.monotonic()-start
                raw = subprocess.run(['ps', '-p', str(p.pid), '-o', 'rss='], text=True, capture_output=True)
                if p.poll() is not None:
                    break
                kb = int(raw.stdout.strip())
                print(p.pid, round(elapsed, 2), kb, file=rss, flush=True)
                if kb > 6*1024**2 or elapsed >= 3600:
                    raise TimeoutError((elapsed, kb))
                time.sleep(2)
        finally:
            if p.poll() is None:
                p.kill()
                p.wait()
            print('exit', p.returncode, file=rss, flush=True)


if __name__ == '__main__':
    main()
