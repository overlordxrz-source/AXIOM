"""X14 trainings on Modal, the pattern of experiments/x12/cloud.py. Uploads only FILES, and only after registration.  modal run --detach experiments/x14/cloud14.py::{check,trainall}
Evaluation runs on the Mac. The blind families are uploaded because `met` trains on them."""
import modal, json, os, hashlib, re
X = 'experiments/'; FILES = [X + f for f in ('x14/run14.py', 'x14/x14.py', 'x14/blind/blind.py', 'x12/x12.py', 'x12/world.py', 'x11/kinds.py', 'x10/x10.py', 'x10/formats.py', 'x10/blind/blind.py', 'x9/amortise.py', 'x9/repr_pilot.py', 'x9/diversity.py')]
ENV = dict(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1'); JOBS = [('trainA', m) for m in ('true', 'none', 'same', 'met')] + [('trainB', m) for m in ('chain1', 'chain2', 'mid1', 'mid2', 'cut', 'direct1')]
image = modal.Image.debian_slim(python_version='3.14').pip_install('numpy==2.4.4', 'scipy==1.17.1', 'scikit-learn==1.8.0').pip_install('torch==2.11.0', index_url='https://download.pytorch.org/whl/cpu').env(ENV)
for f in FILES: image = image.add_local_file(f, f'/w/{f}')
app = modal.App('x14'); vol = modal.Volume.from_name('x14-out', create_if_missing=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
@app.function(image=image, cpu=(1.0, 1.0), memory=(512, 4096), timeout=145 * 60, max_containers=60, retries=0, volumes={'/out': vol})
def go(cmd, outs, hashes):
    import subprocess, time
    vol.reload(); mark = '/out/done/' + re.sub(r'\W+', '_', ' '.join(cmd)) + '.json'
    if not os.path.exists(mark):
        os.chdir('/w'); [os.makedirs(d, exist_ok=True) for d in ('/out/net', '/out/json', '/out/done', 'results')]; bad = [f for f, h in hashes.items() if sha(f) != h]; assert not bad, bad
        if not os.path.exists('results/X14'): os.symlink('/out/json', 'results/X14')
        t = time.time(); r = subprocess.run(['python', '-W', 'ignore', *cmd], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]; json.dump(dict(cmd=cmd, wall=round(time.time() - t), log=r.stdout.strip()[-1200:]), open(mark, 'w')); vol.commit()
    return json.load(open(mark)), {o: open('/out/' + o, 'rb').read() for o in outs}
def registered():
    t = open('research/preregistrations/X14.md').read(); H = dict(re.findall(r'^\|([\w/.]+)\|([0-9a-f]{64})\|$', t, re.M)); assert os.path.exists('research/stamps/X14/digicert.tsr') and 'REGISTERED' in t.splitlines()[0] and 'NOT REGISTERED' not in t.splitlines()[0]; assert all(H.get(f) == sha(f) for f in FILES), 'files differ from the registration'
def collect(jobs, out):
    registered(); n = 0; hs = {f: sha(f) for f in FILES}
    for r in go.starmap([(c, o, hs) for c, o in jobs], order_outputs=False, return_exceptions=True):
        if isinstance(r, BaseException): print('FAILED', repr(r)[:500], flush=True); continue
        info, data = r; n += 1; print(n, info['wall'], 's', ' '.join(info['cmd'][1:5]), flush=True); open('results/X14/cloud_provenance.jsonl', 'a').write(json.dumps(info) + '\n')
        for o, b in data.items(): d = f"{out}/{'net/' if o.endswith('.pt') else ''}{os.path.basename(o)}"; os.makedirs(os.path.dirname(d), exist_ok=True); open(d, 'xb').write(b)
    print('COLLECTED', n, 'of', len(jobs), flush=True)
R = 'experiments/x14/run14.py'
@app.local_entrypoint()
def check(): collect([([R, 'trainA', '90', 'true', '4000', '/out/net'], ['net/90_true.pt'])], 'results/X14/cloud_check')
@app.local_entrypoint()
def trainall(): collect([([R, w, str(s), m, '16000', '/out/net'], [f'json/train_{s}_{m}.json', f'net/{s}_{m}.pt']) for s in range(6) for w, m in JOBS], 'results/X14')
