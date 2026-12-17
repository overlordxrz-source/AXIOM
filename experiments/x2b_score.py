"""Frozen scorer for X2b."""
import json
from pathlib import Path
import sys
import numpy as np
ABEL, OUT = ('Z48', 'Z2xZ24', 'Z4xZ12'), ('D24', 'comm_isotope', 'isotope')


def score(sym, bodies, fits):
    s = {(r['table'], r['entries']): r for r in sym}; n = sym[0]['trials']
    ok = [b['seed'] for b in bodies if b['final_held'] >= .99]
    fits = [r for r in fits if r['seed'] in ok]
    def good(arm, f): return [r['held'] >= .9 for r in fits if r['arm'] == arm and r['frac'] == f and r['table'] in ABEL]
    def need(arm, fs): return next((f for f in fs if sum(good(arm, f)) >= 8/9*len(good(arm, f))), None)
    a, c = need('ALIGN', (.15, .2, .25, .3, .4)), need('SCRATCH', (.4, .55, .7))
    symneed = next((m for m in sorted({r['entries'] for r in sym}) if all(s[t, m]['GROUP']['complete'] >= .95*n for t in ABEL)), None)
    cost = None
    if a and c:
        m = lambda arm, f, k: float(np.mean([r[k] for r in fits if r['arm'] == arm and r['frac'] == f and r['table'] in ABEL]))
        cost = dict(align={k: m('ALIGN', a, k) for k in ('examples', 'example_steps')}, scratch={k: m('SCRATCH', c, k) for k in ('examples', 'example_steps')},
                    body=dict(examples=bodies[0]['examples'], example_steps=float(np.mean([b['charged_steps']*b['examples'] for b in bodies if b['seed'] in ok]))))
        cost['break_even_targets'] = {k: (cost['body'][k]/(cost['scratch'][k]-cost['align'][k]) if cost['scratch'][k] > cost['align'][k] else None) for k in ('examples', 'example_steps')}
    be = cost and cost['break_even_targets']['examples']
    al = {t: [r['accept'] for r in fits if r['arm'] == 'ALIGN' and r['table'] == t] for t in ('D24', 'comm_isotope', 'near48')}
    hits = dict(B1=all(s[t, 160]['GROUP']['complete'] >= .95*n for t in ABEL),
                B2=all(s[t, 230]['GROUP']['refuted'] >= .99*n for t in OUT),
                B3=all(s[t, 460]['ISOTOPE']['complete'] >= .95*n for t in OUT[1:]) and s['D24', 460]['ISOTOPE']['refuted'] >= .99*n,
                B4=sum(good('ALIGN', .4)) >= 8/9*len(good('ALIGN', .4)), B5=sum(good('SCRATCH', .4)) < 8/9*len(good('SCRATCH', .4)),
                B6=bool(be and be <= 4), B7=bool(symneed and a and symneed <= a*2304/2),
                B8=s['near1', 230]['GROUP']['refuted'] <= .5*n and s['near48', 230]['GROUP']['refuted'] >= .99*n, B9=not any(al['near48']))
    sound = all(r[k]['wrong'] == 0 for r in sym for k in ('GROUP', 'ISOTOPE') if r['table'] in ABEL or (k == 'ISOTOPE' and r['table'] in OUT[1:])) and all(s[t, m]['GROUP']['refuted'] == 0 for t, m in s if t in ABEL)
    return dict(valid_bodies=ok, symbolic_sound=sound, hits=hits, needed_fraction=dict(ALIGN=a, SCRATCH=c), symbolic_entries_needed=symneed, cost=cost, align_accepts=al,
                held={f"{arm}/{t}/{f}": [round(r['held'], 3) for r in fits if (r['arm'], r['table'], r['frac']) == (arm, t, f)] for arm, t, f in sorted({(r['arm'], r['table'], r['frac']) for r in fits})})


if __name__ == '__main__':
    d = Path(sys.argv[1]); rows = [[json.loads(x) for x in (d/f'{k}.jsonl').read_text().splitlines()] for k in ('sym', 'net')]
    assert all(r[-1]['kind'] == 'end' for r in rows) and len(rows[0]) == 65 and len(rows[1]) == 3+81+1
    print(json.dumps(score(rows[0][:-1], [r for r in rows[1] if r['kind'] == 'body'], [r for r in rows[1] if r['kind'] == 'fit']), indent=1))
