"""X12 on Modal. Same pattern as experiments/x11/cloud.py. Uploads only FILES. Refuses to start unless the registration is stamped.  modal run --detach experiments/x12/cloud.py::{check,trainall,evalall}
The blind families are uploaded (met trains on them, the evaluation scores on them); their code is not displayed. Networks and outputs stay in a Modal volume and are returned once, never overwriting a local file."""
import modal, json, os, hashlib, re
X = 'experiments/'; FILES = [X + f for f in ('x12/run.py', 'x12/x12.py', 'x12/world.py', 'x12/align.py', 'x12/evaluate.py', 'x12/dev.py', 'x12/blind/blind.py', 'x11/kinds.py', 'x10/x10.py', 'x10/formats.py', 'x10/blind/blind.py', 'x9/amortise.py', 'x9/repr_pilot.py', 'x9/diversity.py')]
MODES = ('true', 'none', 'shuf', 'same', 'told', 'met', 'symtrue'); ENV = dict(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
image = modal.Image.debian_slim(python_version='3.14').pip_install('numpy==2.4.4', 'scipy==1.17.1', 'scikit-learn==1.8.0').pip_install('torch==2.11.0', index_url='https://download.pytorch.org/whl/cpu').env(ENV)
for f in FILES: image = image.add_local_file(f, f'/w/{f}')
app = modal.App('x12'); vol = modal.Volume.from_name('x12-out', create_if_missing=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
@app.function(image=image, cpu=(1.0, 1.0), memory=(512, 4096), timeout=145 * 60, max_containers=60, retries=0, volumes={'/out': vol})
def go(cmd, outs, hashes):
    """runs one command in /w with networks in /out/net and json in /out/json; outs: files it must leave behind"""
    import subprocess, time
    vol.reload(); mark = '/out/done/' + re.sub(r'\W+', '_', ' '.join(cmd)) + '.json'
    if not os.path.exists(mark):
        os.chdir('/w'); [os.makedirs(d, exist_ok=True) for d in ('/out/net', '/out/json', '/out/done', 'results')]; bad = [f for f, h in hashes.items() if sha(f) != h]; assert not bad, bad
        if not os.path.exists('results/X12'): os.symlink('/out/json', 'results/X12')
        t = time.time(); r = subprocess.run(['python', '-W', 'ignore', *cmd], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]; json.dump(dict(cmd=cmd, wall=round(time.time() - t), log=r.stdout.strip()[-400:]), open(mark, 'w')); vol.commit()
    return json.load(open(mark)), {o: open('/out/' + o, 'rb').read() for o in outs}
def hashes(): return {f: sha(f) for f in FILES}
def registered():
    t = open('research/preregistrations/X12.md').read(); H = dict(re.findall(r'^\|([\w/.]+)\|([0-9a-f]{64})\|$', t, re.M)); assert os.path.exists('research/stamps/X12/digicert.tsr') and len(H) >= 15 and 'REGISTERED' in t.splitlines()[0] and 'NOT REGISTERED' not in t.splitlines()[0]; assert all(H.get(f) == sha(f) for f in FILES if 'x12/dev.py' not in f), 'files differ from the registration'
def collect(jobs, out):
    n = 0
    for r in go.starmap([(c, o, hashes()) for c, o in jobs], order_outputs=False, return_exceptions=True):
        if isinstance(r, BaseException): print('FAILED', repr(r)[:500], flush=True); continue
        info, data = r; n += 1; print(n, info['wall'], 's', ' '.join(info['cmd'][1:5]), flush=True); open('results/X12/cloud_provenance.jsonl', 'a').write(json.dumps(info) + '\n')
        for o, b in data.items(): d = f"{out}/{'net/' if o.endswith('.pt') else ''}{os.path.basename(o)}"; os.makedirs(os.path.dirname(d), exist_ok=True); open(d, 'xb').write(b)
    print('COLLECTED', n, 'of', len(jobs), flush=True)
R = 'experiments/x12/run.py'
@app.local_entrypoint()
def check(): registered(); collect([(['experiments/x12/dev.py', 'train', '90', 'true', '4000', 'p12', '/out/net', '{"pw":1.0,"G":24,"m":24}', '_B'], ['net/90_true_p12_4000_B.pt'])], 'results/X12/cloud_check')
@app.local_entrypoint()
def trainall(): registered(); collect([([R, 'train', str(s), m, '16000', '/out/net'], [f'json/train_{s}_{m}.json', f'net/{s}_{m}.pt']) for s in range(6) for m in MODES], 'results/X12')
@app.local_entrypoint()
def evalall(): registered(); collect([([R, w, str(s), '/out/net'], [f'json/{w}_{s}.json']) for s in range(6) for w in ('eval', 'sym')], 'results/X12')
