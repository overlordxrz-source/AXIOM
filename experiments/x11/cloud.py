"""X11 on Modal (addendum 2). Uploads only the files in FILES. modal run experiments/x11/cloud.py::check  or  ::main
Results are written to a Modal volume and returned; local files are created once and never overwritten. The caller stops the app 95 minutes after launch."""
import modal, json, os
FILES = ['experiments/x11/run.py', 'experiments/x11/x11.py', 'experiments/x11/kinds.py', 'experiments/x11/room.json', 'experiments/x11/gate.py', 'experiments/x10/x10.py', 'experiments/x10/formats.py', 'experiments/x10/blind/blind.py',
         'experiments/x9/amortise.py', 'experiments/x9/repr_pilot.py', 'experiments/x9/diversity.py']          # x10/blind is the spent X10 set
HASH = {'experiments/x10/x10.py': '88b840e61753146ac4ffa4dd7240e0a3c62739be9a81a9b97c8103992840dd9d', 'experiments/x11/x11.py': '0bcd0c5ce481d13ccfec17e991c1813d3dd87b059c957d5b727f0b87315af905',
        'experiments/x11/kinds.py': '7b719d7b225e784e7f1f497ee9b14a560f15e5d00334b383d19a53115c057bb3', 'experiments/x11/run.py': '00ce1d16ddbbd3ba04b957deb8d02b5f70fb044326e5dc70392da360551b92b3', 'experiments/x11/room.json': 'c231c47d173ea92a83b2c08bedd139ea15d51d5d69ad3d7e8e86817c2dcb360b'}
ENV = dict(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
image = modal.Image.debian_slim(python_version='3.14').pip_install('numpy==2.4.4', 'scipy==1.17.1', 'scikit-learn==1.8.0').pip_install('torch==2.11.0', index_url='https://download.pytorch.org/whl/cpu').env(ENV)
for f in FILES: image = image.add_local_file(f, f'/w/{f}')
app = modal.App('x11'); vol = modal.Volume.from_name('x11-out', create_if_missing=True)
@app.function(image=image, cpu=(1.0, 1.0), memory=(512, 4096), timeout=90 * 60, max_containers=100, retries=0, volumes={'/out': vol})
def go(name, cmd):
    import subprocess, time, hashlib, platform
    p = f'/out/{name}'
    if os.path.exists(p + '.done'): return name, open(p).read(), json.load(open(p + '.done'))
    os.chdir('/w'); os.makedirs('results/X11', exist_ok=True); bad = [f for f, h in HASH.items() if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h]; assert not bad, bad
    t = time.time(); r = subprocess.run(['python', '-W', 'ignore', *cmd], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]
    cpu = next((l.split(':')[1].strip() for l in open('/proc/cpuinfo') if l.startswith('model name')), '?'); info = dict(name=name, cmd=cmd, cpu=cpu, python=platform.python_version(), wall=round(time.time() - t), log=r.stdout.strip()); s = open(f'results/X11/{name}').read()
    open(p, 'w').write(s); json.dump(info, open(p + '.done', 'w')); vol.commit(); return name, s, info
def collect(jobs, out, log):
    os.makedirs(out, exist_ok=True); n = 0
    for r in go.starmap(jobs, order_outputs=False, return_exceptions=True):
        if isinstance(r, BaseException): print('FAILED', repr(r)[:400], flush=True); continue
        name, s, info = r; open(f'{out}/{name}', 'x').write(s); open(log, 'a').write(json.dumps(info) + '\n'); n += 1; print(n, name, info['wall'], 's', info['cpu'], flush=True)
    print('COLLECTED', n, 'of', len(jobs), flush=True)
@app.local_entrypoint()
def check(): collect([(f'gate_{k}_90.json', ['experiments/x11/gate.py', '90', k]) for k in json.load(open('experiments/x11/room.json'))], 'results/X11/cloud_check', 'results/X11/cloud_check/provenance.jsonl')
@app.local_entrypoint()
def main(): collect([(f'run_{s}_{j.replace(":", "_")}.json', ['experiments/x11/run.py', str(s), j, '8000']) for s in (2, 3, 4, 5) for j in ['met'] + [f'{f}:{a}' for f in range(4) for a in ('k12e', 'k12', 'k6', 'k3', 'k1', 'k1s')]], 'results/X11', 'results/X11/cloud_provenance.jsonl')
