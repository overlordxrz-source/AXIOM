"""Builds the self-contained folder and zip for an outside reader (owner's request of 24 December 2026). Stays on this machine. python scripts/build_export_limit.py"""
import os, re, shutil, hashlib, glob, sys
OUT = 'exports/AXIOM_LIMIT_2026-12-24'
F = '''research/foundations/H3/CARRIED_OVER.md research/reviews/REVIEW_CARRIED_OVER.md results/NEVER/READING_RUNGS.md research/designs/CONSTRUCTING_KINDS.md research/reviews/REVIEW_LIVE2_RESULT.md
research/reviews/REVIEW_LIMIT_AND_RANDOM.md research/reviews/REVIEW_NEVER_AND_KINDS.md research/reviews/REVIEW_X16_X17_THEORY.md research/reviews/REVIEW_HELP_OR_HURT.md
research/foundations/H3/COST_OF_EXPERIENCE.md research/ideas/WILL_MEMORY_HELP.md research/ideas/I2_I3_THEORY.md research/designs/COMPLEMENTARITY_CONFIRMATION.md research/designs/STAIRS_COUNT.md
research/assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md research/assessments/2026-12-23_RECONCILIATION.md research/directives/2026-12-23_FOUR_CAPABILITIES.md research/directives/2026-12-24_THREE_FORMS_OF_COMPLEMENTARITY.md
experiments/loop3/LIVE2.md experiments/loop3/LIVE1.md experiments/loop3/live2_union.py results/LOOP3/live2/union_diagnostic.txt results/LOOP3/live2/verdict.txt results/LOOP3/live2/score_seen.txt results/X17/gateA/READING.md results/X17/cost_counts.txt results/X17/replay_x8.py experiments/x17_cost.py
experiments/ladder/ceiling.py experiments/ladder/after_review.py experiments/ladder/unseen.py experiments/ladder/observed.py experiments/ladder/after_review2.py'''.split() + sorted(glob.glob('results/LADDER/*.txt')) + sorted(glob.glob('results/NEVER/*.txt')) + [f'experiments/never/{x}' for x in 'never.c never.py react.cpp react32.cpp rungs.cpp windows.cpp blocks.cpp gate1.py gate1b.py gate2.py k0.py k0b.py k0c.py k0d.py left7.py count2.py rungs.py synth.py blind.py blindcost.py blindcheck.py roomier.py pairs2.py pairs3.py redraw.py new1.py new2.py hardstop.py after_review.py test_never.py'.split()] + [f'scratch/never/{x}' for x in 'left7.npz k0_left.npz gate1_left.npz gate1b_left.npz count2/count2_5_1.npz count2b/count2_5_2.npz'.split()]
missing = [f for f in F if not os.path.exists(f)]; print('missing:', missing)
if os.path.exists(OUT): shutil.rmtree(OUT)          # only ever this script's own output folder
for f in F:
    if f not in missing: os.makedirs(os.path.dirname(f'{OUT}/{f}'), exist_ok=True); shutil.copy2(f, f'{OUT}/{f}')
os.makedirs(f'{OUT}/research/exports', exist_ok=True); shutil.copy2('research/exports/run_checks.py', f'{OUT}/run_checks.py'); t = open('research/exports/LIMIT_START_HERE.md', encoding='utf8').read(); open(f'{OUT}/START_HERE.md', 'w', encoding='utf8').write(re.sub(r'\]\((\.\./)+', lambda m: '](' + ('research/' if m.group(0) == '](../' else ''), t)); os.rmdir(f'{OUT}/research/exports')
out, private = {}, []
for d, _, fs in os.walk(OUT):
    for x in fs:
        p = os.path.join(d, x)
        if not x.endswith(('.md', '.txt', '.py', '.c', '.cpp')): continue
        s = open(p, encoding='utf8').read(); private += [(p, m.group(0)) for m in re.finditer(r'(?i)dimitar|/Users/|@gmail|overlord|private/tmp', s)]
        for l in re.findall(r'\]\(([^)#]+)', s) if x.endswith('.md') else []:
            if not l.startswith('http') and not os.path.exists(os.path.normpath(os.path.join(d, l))): out.setdefault(os.path.relpath(os.path.normpath(os.path.join(d, l)), OUT), set()).add(os.path.relpath(p, OUT))
print('private strings:', private); print('dead links in START_HERE:', [k for k, v in out.items() if 'START_HERE.md' in v])
with open(f'{OUT}/NOT_INCLUDED.txt', 'w', encoding='utf8') as h: h.write('The documents are exact copies, so some links lead to files that are not in this folder. None is needed for the statements in START_HERE.md.\n\n' + '\n'.join(f'{k}   (linked from {", ".join(sorted(v))})' for k, v in sorted(out.items())) + '\n')
with open(f'{OUT}/SHA256.txt', 'w') as h: [h.write(f'{hashlib.sha256(open(p, "rb").read()).hexdigest()}  {os.path.relpath(p, OUT)}\n') for p in sorted(os.path.join(d, x) for d, _, fs in os.walk(OUT) for x in fs) if not p.endswith('SHA256.txt')]
z = shutil.make_archive(OUT, 'zip', 'exports', os.path.basename(OUT)); print(z, os.path.getsize(z) // 1024, 'KB,', sum(len(fs) for _, _, fs in os.walk(OUT)), 'files,', len(out), 'links to files not included')
