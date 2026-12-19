"""One X11 network: python run.py SEED JOB STEPS. JOB = met, or FOLD:ARM with ARM in k1 k3 k6 k12 k12e k1s.
Folds: the 16 kinds are cut at random into 4 folds of 4 (the kinds with room spread evenly); each fold is hidden in turn. The other 12 are put in random order; k-arms use the first k, so they are nested.
k12e: the same 12, but half of all draws come from the endless generator. k1s: as k1 with STEPS/12 steps, so that its one kind gets as many updates as each kind in k12. met: all 16 kinds."""
import os, sys, json, numpy as np; sys.path.insert(0, 'experiments/x11'); import x11 as X
ROOM = json.load(open('experiments/x11/room.json'))
def plan(seed):
    r = np.random.default_rng([seed, 1110]); K = list(X.KINDS); a = [K.index(k) for k in r.permutation(ROOM)]; b = [i for i in r.permutation(16) if i not in a]; F = [[] for _ in range(4)]
    for q, i in enumerate(a + b): F[q % 4].append(int(i))
    return [([K[i] for i in f], [K[i] for i in r.permutation([j for j in range(16) if j not in f])]) for f in F]
def main(seed, job, steps):
    _, fam, mid, _ = X.E.rules(seed, X.E.blind().RULES); P = plan(seed)
    if job == 'met': tr, held, tag, st, e = list(X.KINDS), list(X.KINDS), 1, steps, False
    else: f, arm = job.split(':'); held, o = P[int(f)]; k = int(''.join(c for c in arm if c.isdigit())); tr, tag, e = o[:k], 10 * int(f) + dict(k1=2, k3=3, k6=4, k12=5, k12e=6, k1s=7)[arm], arm == 'k12e'; st = round(steps / 12) if arm == 'k1s' else steps
    net, lab, sec, acc = X.train(seed, tag, tr, fam, st, e); names, out = X.evaluate(seed, held, {'net': net}, fam[:8] + mid[:4], 5)
    json.dump(dict(seed=seed, job=job, steps=st, trained_on=tr, sec=sec, train_acc=acc, names=names, out={k: v.round(3).tolist() for k, v in out.items()}), open(f'{os.environ.get("X11_OUT", "results/X11")}/run_{seed}_{job.replace(":", "_")}.json', 'w')); print(seed, job, st, round(sec), round(acc, 3), flush=True)
if __name__ == '__main__': main(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]))
