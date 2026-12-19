"""X11 gate, before registration: which kinds have room, i.e. can this network help on a new instance once it has met the kind? Seeds 90 and 91 only (never counted later).
spec: one network per kind, 4,000 steps on that kind alone. all16: one network on all 16 kinds, 16,000 steps. 8 new instances x 8 familiar rules, 16 answers.
Forecast before running (p): decay, bump, ringdown, epidemic_counts, leaf_outline, impedance_sweep pass the 2-point gate with spec (.75 each on average); quad fails (.6);
linmix, warp, therm, prod, tanhnet, contact_distances, neuron_rates, ledger_digits fail (.85 each on average); 5 to 8 kinds pass (.7)."""
import sys, json, numpy as np; sys.path.insert(0, 'experiments/x11'); import x11 as X
seed, what = int(sys.argv[1]), sys.argv[2]; _, fam, _, _ = X.E.rules(seed, X.E.blind().RULES); K = list(X.KINDS)
if what == 'all16': ks = K; net, lab, sec, acc = X.train(seed, 99, K, fam, 16000)
else: ks = [what]; net, lab, sec, acc = X.train(seed, K.index(what), [what], fam, 4000)
names, out = X.evaluate(seed, ks, {'net': net}, fam[:8], 8)
json.dump(dict(seed=seed, what=what, sec=sec, train_acc=acc, names=names, out={k: v.tolist() for k, v in out.items()}), open(f'results/X11/gate_{what}_{seed}.json', 'w')); print(what, seed, round(sec), round(acc, 3), flush=True)
