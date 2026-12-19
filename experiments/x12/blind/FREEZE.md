# Blind surface families: freeze record (2026-12-19)

| file | SHA-256 |
|---|---|
| blind.py | ee616f1f3048bac3cc749c421305de4dc7fecd8da6f6e86c883a59310574dba4 |
| check_blind.py | 3e0a758a44d8d667c670e40e0729c1b3165ff4610f38b2fb039625e62338fa03 |
| check_blind.txt | 741453701b249661881b74cd64148c8018e95810a245568e497c5b86855e1e61 |
| pilot1.txt | 7a12142ae928898f7f899f8f2edfe1b3eca70ce322808e88822da1195f36d56e |
| pilot2.txt | 7ccabb3eb225e61a3b6c89e78b6579885dc00d5c1443e96e4a0bce4ca92b9c9d |
| pilot3.txt | 97ad5b170d4c7d6a4b3ea1ac32e40d0e94b1edd073eeebfd0781d227b7f202eb |
| pilot4_full_failed.txt | a4a88cfe97d4f5024e9cfc8cb6a08f1461ef444949425d25778795d82d93d23a |
| probe.py | d4e3db151ee2c586c246d765b2ee28ca1f10706840b02f691526ef2ddbf857d2 |
| probe_last.txt | 524ea783980fa72052b7426b0487e132a59f3c89bfa0d8894c727e41053eaecb |

Interface: `FAMILIES[name](rng) -> f`, `f(x [n,3]) -> [n,24]`; `f.roles[k]` is the column of x that plays role k.

## Families (roles 0, 1, 2) and final check

Final run: 36 instances each, generator seeds 30000-30035, not used in any earlier run. That holds for R1, R1b, R2 and
the finite/constant/batch parts of R3. The timing (seeds 0-69), role (0-59) and variety (1000-1039) checks used the same
seeds in every run. The hashes of blind.py and check_blind.py were printed just before the final run and match these.
"affine-16" is the median over instances of R2 averaged over u,v,w, with the penalty chosen on the test set (in its
favour). "affine-20k" is the same map fitted on 20,000. "decoder" is the worst single attribute in any instance.
"twin" is the smallest rms reading gap found, in channel sd, between two x more than 0.15 apart.

| family | mechanism | decoder | affine-16 | affine-20k | twin | nonlinearity |
|---|---|---|---|---|---|---|
| kepler_orbit | sky track (12 dates, east/north) of an orbit; Kepler's implicit equation; eccentricity, orientation, period | 1.0000 | 0.920 | 0.982 | 0.042 | mild-medium |
| camera_pose | rigid 12-point cloud turned by three angles, pinhole perspective | 1.0000 | 0.889 | 0.985 | 0.114 | medium |
| task_network | 24 job finish times; max ("all inputs") and min ("any input") gates; piecewise linear | 0.9999 | 0.947 | 0.992 | 0.146 | mild |
| energy_levels | sorted eigenvalues of eight traceless 3x3 symmetric matrices under three fields | 1.0000 | 0.906 | 0.983 | 0.171 | mild-medium |
| flow_network | node pressures of a pipe network (linear solve); three valves span decades of conductance | 0.9996 | 0.941 | 0.970 | 0.052 | mild |
| vernier_dials | geared dials showing only the fraction of the last turn (modulo, discontinuous) | 0.9704 | 0.007 | 0.479 | 0.203 | very strong |
| fringe_pattern | two-beam interference at 24 points; two tilts and defocus inside a cosine | 1.0000 | 0.466 | 0.917 | 0.268 | strong |
| flood_levels | 24 quantiles of a generalised extreme-value law; place, log-spread, tail shape | 1.0000 | 0.915 | 0.941 | 0.021 | role 0 almost affine (0.999), role 2 medium (0.80) |
| market_shares | percent shares of 24 brands that sum to 100 (softmax competition) | 1.0000 | 0.951 | 0.996 | 0.023 | mild |
| bouncing_ball | strobed height of a dropped ball; impacts, cusps; height, bounciness, gravity | 1.0000 | 0.804 | 0.990 | 0.061 | medium-strong (gravity 0.59) |
| bragg_angles | diffraction angles of 24 reflections of an oblique lattice; two edges and slant | 0.9999 | 0.955 | 0.990 | 0.080 | mild |
| merged_clocks | first 24 ticks of three clocks merged in one sorted unlabelled log | 1.0000 | 0.941 | 0.998 | 0.119 | mild |

Totals: 12/12 families pass every requirement; 11/11 negative controls rejected as intended; 0 crashes in families
(3 deliberate crashes in the crash control). Slowest make + 100 items 0.88 ms. Every same-x comparison was bit-identical.
Thresholds are in the header of check_blind.txt.

## What failed on the way, and what was changed

- Pilot 1 (3 instances): task_network and bragg_angles were too close to affine (R2). Bragg ranges widened; task lags
  re-planned so that inputs compete inside the range. flow_network (wider valves) and vernier_dials (fewer turns) had
  passed narrowly and were also changed. The twin test R1b was then added to the checker.
- Pilot 2 (4 instances): task_network still failed R2 and was rebuilt with three-input gates and signed rates.
  flood_levels failed R1b; its spread and tail ranges were raised. market_shares was softened, and the fringe phase put
  near quadrature (a phase near 0 or pi folds the cosine).
- Pilot 3 (8 instances, five families): all passed.
- Run 4 (36 instances, kept as pilot4_full_failed.txt): 9/12. task_network had a true ambiguity in some instance
  (no gate showed an attribute): now 18 first-layer gates with balanced signs. market_shares had a near twin (one brand
  took everything): bounded, smaller coefficients. merged_clocks was harder than affine in only 89%: wider period ranges.
  Turns of vernier_dials (worst decoder R2 0.9706) were cut
  again; instances needing the MLP fell from 9 to 2, but the worst R2 did not improve (0.9704). bouncing_ball got a higher minimum bounce and evenly
  spread flashes, for margin. Probes on seeds 20000+
  (60-150 instances) guided these edits; the script and last outputs are probe.py and probe_last.txt, earlier output was
  not kept.
- No threshold was relaxed. Checker changes: R1b added; controls' expected-failure lists corrected for knock-on failures
  (a lost attribute also fails R2; random output also fails R4); the drop and fold controls now act on a role, because
  acting on a column also tripped R4.
- Difficulty was changed only to meet the stated requirements, never with reference to any model.

## Limits

- vernier_dials is the weakest pass: worst attribute 0.9704 against 0.97, two instances needing the MLP, and 0.907 with
  1% reading noise. The twin test finds no ambiguity, so the shortfall looks like decoder weakness, but that is inferred.
  A larger sample could well contain an instance below 0.97 for these decoders.
- "One-to-one" is numerical evidence (decoder plus a twin search from 60 x per instance), not a proof.
  flood_levels (0.021) and market_shares (0.023) have their closest twins just above the 0.02 limit.
- R2 uses the average over attributes (fixed before run 1). flood_levels role 0 is nearly affine by itself (0.999), so
  that one attribute can be read off by an affine map.
- Readings are noise-free. Results with 1% noise are in check_blind.txt.
- Seven families are mild or mild-medium, and several have an affine-20k R2 of 0.98 or more.
- Kinship with excluded kinds: the logits of market_shares are a random linear map before normalisation; task_network is
  linear within each gate pattern; each vernier dial reads one attribute. Kepler, camera and fringes all use sines.
- The checker and the families have the same author. No independent review was done.

## What I read or was shown

Read by me: only files I wrote in this folder and a scratch directory. No other project file, listing, search, git
command, network access or install.
Placed in my context automatically:
- the owner's global CLAUDE.md (general working rules) and a short AGENTS.md pointer;
- one memory line saying the AXIOM repository is at ~/Projects/AXIOM and to start from HANDOFF.md (not opened);
- the owner's message to the coordinator. It asks for a diversity experiment with fresh surfaces, and says X10 failed,
  perhaps from too little experience of equivalence across representations. It proposes training with, without and with
  shuffled correspondences, then testing on unfamiliar representation families, with an identifiability check.
I therefore knew the general purpose, but no model, existing family code or result beyond "X10's failure". The task text
gave me the list of excluded kinds. I consulted the harness's advisor tool (a reviewer model that sees only my transcript)
on the plan; I took its twin-search, MLP-fallback and determinism advice, and declined sine/cosine pairs for the dials.
