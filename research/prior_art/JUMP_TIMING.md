# What settles the time of the jump? Prior work, 24 December 2026

**Short answer.** I found one crossed split of starting weights against training set, in an unreviewed public code project: start alone 3%, set alone 8%, their exact pairing most of the rest. I found no split that adds data order and earlier training, and no working forecast of a single run's jump from its starting weights.

"The jump": a small network that has memorised its training questions suddenly solves unseen ones ("grokking"). **T** = relevant text read, **A** = abstract only, **S** = search excerpt only. "Mine" = my reasoning. "Not found" does not mean new. Most sources are unreviewed preprints.

## Q1. Splitting the variance of the jump time

- **Start x set, crossed (T; one author's project, not a paper).** 16 x 16 runs, addition mod 97, small plain network, all data every step, so no order. Variance of log time: set 8%, start 3% (p = .13), pairing plus noise 89% (rounding alone 5.5%). Across four data fractions, start and set take 1 to 17% each. Swapping 1 of 2,822 training pairs keeps 71% of a run's place in the spread; swapping 256 keeps 9%. https://github.com/jlee0229/grok-boundary
- **That whole spread is small:** standard deviation about 5%. Transformers on one fixed set differ up to six-fold: 4,384 to 24,993 epochs, 184 runs (T). https://arxiv.org/abs/2609.25634
- **Nested split (T).** Ten relabelled copies of addition, three seeds each: seed 93%, relabelling 7% (my interval 0 to 54%). https://arxiv.org/abs/2610.35036 Mine: relabelling under a fixed mask amounts to a new training set, and the pairing is booked under the seed, so the two splits agree.
- **Small third split (S; the site refused access).** Three sets x five starts: set means spread half as much as runs within a set. https://jhss.scholasticahq.com/article/154269.pdf Mine: chance alone gives .45, so little set effect.
- **Crossed, no split reported (T).** Five sets x five starts, transformers. https://arxiv.org/abs/2611.03156
- **Start x order, crossed (T).** Final error, not time, of four small networks: start 43 to 96%, order 4 to 45%, pairing at most 11%. https://arxiv.org/abs/2612.38976 For time: sparse-parity runs sharing a start finish close together (figure only). https://arxiv.org/abs/2207.08799
- **Order (T).** Mod 9,973, 0.3% of the data: fixed orders finish within 700 epochs in 11 of 12 runs; reshuffling fails for 5,000 (one seed). Mod 97: fixed orders are about 20% faster. https://arxiv.org/abs/2603.25047
- **Rounding (T).** Thread count alone flips whether 49 of 300 seeds pass. https://arxiv.org/abs/2607.05104
- **Across 384 settings (T).** Start noise is 1 to 2% of the variance. https://arxiv.org/abs/2609.10657
- **Final score (T).** Data sampling outweighs start and order: https://arxiv.org/abs/2103.03098. Copies become stable to order noise after 3% (ResNet-20) or 20% (ResNet-50) of training: https://arxiv.org/abs/1912.05671

## Q2. Starting weights, frequencies and time

- **Exact claim (T).** A neuron's winning frequency is "entirely determined by a small subset of Fourier components in its initial parameters". With equal starting sizes k, the smallest phase mismatch wins, after a time of order log p / (p k). Conditions: gradient flow, squared activation, tiny start, all questions shown. This concerns one neuron, not the jump. https://arxiv.org/abs/2602.16849
- **In practice (T).** Starting strength correlates .85 with survival; the strongest do not always win. https://arxiv.org/abs/2405.17420 A structured order gave the same leading frequency in all six seeds (2603.25047).
- **Formula for the jump (T).** Steps = 459 + 99.5 a^(-3.22); a = share of the starting embeddings inside the subspace the task needs. Conditions: products of permutations of five objects, 40% shown, all data every step, AdamW. A refit on starts turned toward that subspace put the ordinary median at 63,158; observed 64,050. Turning toward random subspaces did nothing. https://arxiv.org/abs/2611.30116 Mine: ordinary starts differ in a by 1.5%, worth 5% in time, but seeds ranged from 27,600 to 160,500. So it gives the typical delay, not which seed is fast.
- **Single runs from the start alone (T).** The one held-out test failed: R2 of -.02 (grok-boundary). A second project has four runs and no test yet. https://github.com/PeerAhammad/Grokking-Prediction

## Q3. Transplants

- **Best controlled (T).** Addition to 2a+b, mod 113, 12 paired seeds, moved parts rescaled to fresh size. Steps: fresh at least 27,950; embedding 4,221; readout 2,596; both 1,675; everything 1,058; middle block alone, no help. Without rescaling, the embedding needs 18,033. Random parts were tried only in its image version: small gain. https://arxiv.org/abs/2609.18078
- **Frozen middle block (T).** 5 to 18 times faster, new embeddings; no random block. https://arxiv.org/abs/2405.16658
- **Weak network's embedding (T).** About 10,000 to 1,000 epochs; no shuffled or size-matched embedding. https://arxiv.org/abs/2504.13292
- **Pruning mask only (T).** Speeds up; networks matched in weight size or sparsity do not. https://arxiv.org/abs/2310.19470
- **Nudge in mid-run (T; 2611.30116).** Embeddings turned toward the needed subspace: 2.4 times faster; equal random turn: 1.1.

## Q4. Forecasts for fresh runs

- **Only one beats held-out loss (T; grok-boundary).** Starts and sets both held out. How periodic each neuron is gives R2 .33 at step 500 and .59 at step 3,000 of about 14,000; loss, accuracy, margin and weight size together give .05 and .33.
- **Weight size (T).** 17.7% error on 26 runs with new settings. https://arxiv.org/abs/2605.18845 **Entropy (T).** Ten held-out seeds, error under 20% about 12,000 steps ahead. https://arxiv.org/abs/2604.13123 Neither is compared with held-out loss.
- **Early oscillations (T).** Tell whether, not when. https://arxiv.org/abs/2306.13253
- **Newest (A).** Spectral concentration lifts a loss-only fit from R2 .24 to .46, in-sample. https://zenodo.org/records/24787121
- **Warning (T).** One paper withdrew its earlier predictive claims: memorisation itself preceded all 179 jumps, and its signal's time correlated only .18 with the jump. https://arxiv.org/abs/2606.12966

## Q5. Earlier training

- **Early window (T).** A structure-giving extra loss in the first 2,000 epochs only: 2.7 times faster, 10 of 10; later 1.9 to 2.1. https://arxiv.org/abs/2607.12735 Related but wrong structure: no speed-up; random groups: 0 of 20 jump. https://arxiv.org/abs/2607.04333
- **Simpler task first (T).** After addition, subtraction takes 640 epochs against 1,410 fresh. https://arxiv.org/abs/2611.19477
- **Sorted lessons (T).** Delay addition 71 and 84 times. https://arxiv.org/abs/2612.13412
- **History can decide the end (T; grok-boundary).** Networks that have jumped survive cuts to 16% of the data; fresh ones need 22%.
- **Step-by-step supervision (T; other symbolic tasks).** Earlier jump; the answer is readable at every depth, not only late. https://arxiv.org/abs/2510.25791
- **Bad warm starts (T).** CIFAR-10 accuracy 51.7% against 56.2% fresh. https://arxiv.org/abs/1910.08475 A higher effective learning rate repairs them. https://arxiv.org/abs/2507.20057

## Q6. One structure, many disguises

- **Same structure (T).** Four operations, one cyclic law; no transfer test. https://arxiv.org/abs/2603.29262 Which frequencies appear varies by seed. https://arxiv.org/abs/2302.03025
- **Addition against multiplication (T).** Frozen middle block: 5 and 11 times faster in the two directions (2405.16658). Frozen embeddings: worse both ways. https://arxiv.org/abs/2402.16726 Whole network, addition first: slower, 1,800 epochs against 1,200 (2611.19477). Mine: the groups are cyclic of order p and p-1, alike but not identical.
- **Relabelled answers (T).** 2.3 to 6.6 times faster than fresh (2611.19477). Mine: with learned symbols, relabelled inputs look the same to a fresh network, so only experience can differ.

## (a) Summary

| Question | Answer | Best source | Not found (searches) |
|---|---|---|---|
| Q1 | Mostly the pairing of start and set | grok-boundary | split with order and earlier training (13) |
| Q2 | Start picks a neuron's frequency; formula only for the typical time | 2602.16849, 2611.30116 | single-run time from the start (7) |
| Q3 | About 5 to 26 times faster | 2609.18078 | random donor on modular addition (3) |
| Q4 | One project beats held-out loss | grok-boundary | a paper doing so (3) |
| Q5 | Speed changes both ways | 2607.12735, 2611.19477 | which frequencies win afterwards (5) |
| Q6 | Carries over if symbols are relearned | 2405.16658 | relabelled inputs, transfer timed (5) |

## (b) Three rivals to include

1. **Scale clock.** Holding weight size at .85 to 1.30 of its critical value moves the jump 19-fold with start and set fixed (T): https://arxiv.org/abs/2606.13753. At the best held size, plain training is as fast as with the extra structure (2607.12735). Match or replay the weight-size path.
2. **Lucky pairing, not lucky start.** Cross starts with sets; report start, set, pairing, order and rounding noise separately. A large start share needs explaining, not rejecting: above it was 1 to 17% of a 5% spread, while transformers differ up to six-fold.
3. **Handed-over structure.** Compare practice with equal exposure on shuffled answers, a related but wrong task, and a size-matched random or un-jumped donor.

Any forecast must also beat held-out loss so far and memorisation time, on new starts and new sets.

## Added 24 December 2026, evening (search excerpts only, S)
- **Loss spikes of Adam-type optimisers** late in training, tied to the jump ("slingshot"): https://arxiv.org/abs/2206.04817. Closest to our jolts. A 2026 preprint blames low precision and reports none in double precision: https://arxiv.org/abs/2605.06152. In our world they stay.
- **Settings decide whether there is a wait at all:** phase diagrams with a region of "comprehension", seen and unseen questions learned together, set by step size, batch and starting size: https://arxiv.org/abs/2205.10343. So our finding that a larger step size removes the wait is **known in kind**.
- Not found: exchanging the optimiser's memory between twins (one search and the reviewer's recall; this does not show that it is new).
