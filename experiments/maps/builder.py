"""Smallest form of the owner's capability 4 (exploratory, 24 December): practise on one kind of rule, WIPE every rule found, keep only the improved builder, look for another kind. python experiments/maps/builder.py SEED [equal]
'equal': language without < and >, so that dead ends (fewer than 2 exits) can no longer be spelled with the word 2.
Builder = how often each word of the fine language is used where a choice is made (31 numbers). Practice: 4,000 blind draws on ordinary maps; the sound and useful ones (nearly all: remove dead ends) move the frequencies, each choice starting with 5 made-up uses per word.
Test: sound and useful on maps WITHOUT dead ends. Arms: fresh; practised; practised on as many draws picked without regard to success; told (practised on true corridor rules, upper limit). Same 60,000 test draws each."""
import sys; sys.path.insert(0, 'experiments/maps'); from rules import *
from collections import Counter
W = {'o': '=<>', 'd': range(5), 'n': (1, 2, 3), 'k': ('join', 'link', 'cut', 'drop'), 'end': (True, False), 'leaf': 'ab01', 'op': ('+', '-', '*', 'max', 'min'), 'i': range(4)}
if sys.argv[2:] == ['equal']: W['o'] = '='
START = {'end': (4, 6)}                                                                # the fresh builder is the fine language of first_counts.py: an expression ends early with chance .4
def fresh(): return {s: ([10 / sum(START[s]) * x for x in START[s]] if s in START else [5.] * len(w)) for s, w in W.items()}
def draw(P):
    use = []
    def pick(s): x = r.choices(W[s], P[s])[0]; use.append((s, x)); return x
    def expr(k): return pick('leaf') if k == 0 or pick('end') else (pick('op'), expr(k - 1), expr(k - 1))
    def act():
        k = pick('k'); return 'drop' if k == 'drop' else ('cut', pick('i')) if k == 'cut' else ('join', expr(2)) if k == 'join' else ('link', pick('i'), pick('i'), expr(2))
    return ((pick('o'), pick('d')), [act() for _ in range(pick('n'))]), use
def learn(uses):
    P, C = fresh(), Counter(u for use in uses for u in use); return {s: [p + C[s, x] for p, x in zip(P[s], W[s])] for s in W}
seed(int(sys.argv[1])); n = 60000; A = [draw(fresh()) for _ in range(4000)]; hit = [u for x, u in A if good(x)]
right = []
while len(right) < 20:                                                                 # told: true corridor rules with their spelling, found by blind draws from a builder that already knows the form
    P = fresh(); P['o'] = [1, 0, 0][:len(W['o'])]; P['d'] = [0, 0, 1, 0, 0]; x, u = draw(P)
    if corridor(x): right.append(u)
arms = {'fresh': fresh(), 'practised': learn(hit), 'luck only': learn([u for _, u in r.sample(A, len(hit))]), 'told': learn(right)}
print('seed', sys.argv[1], 'finds in practice', len(hit), 'of 4000')
for a, P in arms.items(): F = [x for x in (draw(P)[0] for _ in range(n)) if corridor(x)]; print('ARM', a.replace(' ', '_'), n, len(F), sum(x[0] == ('=', 2) for x in F), '| chance of "=":', round(P['o'][0] / sum(P['o']), 2), 'of 2:', round(P['d'][2] / sum(P['d']), 2), 'of 3:', round(P['d'][3] / sum(P['d']), 2), 'of drop:', round(P['k'][3] / sum(P['k']), 2), flush=True)
