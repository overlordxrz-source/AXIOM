"""Detached, bounded pilot after the final H2 launch. Never restart a partial run."""
from pathlib import Path
import os
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT/'results/H3E2_size'


def active():
    lines = subprocess.check_output(['ps','-axo','pid=,command='], text=True).splitlines()
    return [s for s in lines if any(x in s for x in ('experiments/h2e1_modvec.py run ',
           'experiments/h3e1b_tp.py run ', 'experiments/h3e1_hrlr.py run ', ' -m experiments.h3e2_size')) and
           'python' in s.split()[1].lower()]


def run():
    os.chdir(ROOT)
    limit = time.monotonic()+3600
    while True:
        jobs = active()
        last = ROOT/'results/H2E1v2/run_B5_s10.jsonl'
        if (last.exists() or any(' B5 10' in s for s in jobs)) and len(jobs)<2:
            break
        if time.monotonic()>limit:
            raise TimeoutError('queue')
        time.sleep(15)
    LOG.mkdir(exist_ok=False)
    print('start',time.ctime(),jobs,flush=True)
    with (LOG/'run.jsonl').open('x') as out, (LOG/'stderr.log').open('x') as err, (LOG/'rss.log').open('x') as rss:
        proc = subprocess.Popen([sys.executable,'-m','experiments.h3e2_size'], stdout=out,stderr=err,
                                env=dict(os.environ,OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='1'))
        start = time.monotonic()
        try:
            while proc.poll() is None:
                stamp = time.monotonic()-start
                raw = subprocess.run(['ps','-p',str(proc.pid),'-o','rss='],capture_output=True,text=True)
                kb = int(raw.stdout.strip() or '0')
                print(round(stamp,2),kb,file=rss,flush=True)
                if stamp>1500 or kb>6*1024**2:
                    raise TimeoutError(('time or RSS cap',stamp,kb))
                time.sleep(3)
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
            print('exit',proc.returncode,time.ctime(),flush=True)
        if proc.returncode:
            raise SystemExit(proc.returncode)


if __name__=='__main__':
    run()
