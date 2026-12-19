# Independent review: F024, F025, F026, F027 (packet `PACKET_F024_F027.md`)

Reviewer: a fresh agent with no shared context. Reviewed state: commit `917e813` (the packet commit). During the
review a further commit, `34556b8` ("Corrections: F024 'saddle explains every zero-gain case' FALSE …"), landed on
the branch. I did not review it or its `f024_extend_check.py` / `extend_check.jsonl`. Where it overlaps a finding
below, that is noted.

Constraints kept: no network, no existing file modified, no git write operations. Scratch output went to
`scratch/review_f024_f027/` (gitignored). `git status` after the review shows only the pre-existing untracked
`research/papers/.DS_Store`.

## Verdicts

| experiment | verdict |
|---|---|
| F024 | **Established with caveats.** The sandwich M ≤ A ≤ N, every computed number, the forecast scoring and the blind 2/4 all hold. "A saddle accounts for / explains every zero-gain case" is **not established**: it is false within this very packet (PAIR, Boolean family), so it holds only for the 16 main-run shortest-path cells. |
| F025 | **Established with caveats.** The numbers are exact. Two interpretive sentences overreach: "usually create saddles" and "A = M carried by geometry (86%)". Both need scoping by coupling and by K. |
| F026 | **Established with caveats.** The numbers are exact. "CAP unchanged up to b = 3" is false. "F010 and CAP gains survive b = 2" holds for the gap rate only, not for the size of the gain. Close W6 only for this b grid. |
| F027 | **Withdrawal of H-robust established.** It holds under the preregistered criterion, is reproduced by my own code, and holds for the two unselected K = 3 cells too. Required wording fix: H-robust already failed in-sample under F027's own criterion, so "coincidence of 5 cells" misdescribes it. |

## 1. Replay of the packet rows

| row | status | evidence |
|---|---|---|
| Stamps F024, F024_blind, F025, F026, F027 (cryptographic) | **PASS** | All 10 replies (DigiCert and Sectigo, 5 stamps) give `openssl ts -verify -queryfile … -CAfile /etc/ssl/cert.pem` → `Verification: OK`, offline. `-data <prereg>.md` also gives OK for all 5. The sha256 of each prereg equals the request imprint and also the blob in its first commit (`git show 62cdc3c:…F024.md`, `27518a4:…F024_BLIND.md`, `c75ab73:…F027.md`), so the files are unchanged since stamping. **Negative control:** the F024 reply checked against F025.md → `message imprint mismatch … FAILED`. |
| Stamp times as in readings | **PASS** | genTime (both TSAs, accuracy unspecified): F024 23:37:29, F024_blind 23:38:47, F025 23:51:30, F026 23:54:32, F027 23:57:26 GMT. These match the readings. |
| Stamp before run | **PASS (with stated limit)** | Commit order in every case: prereg → stamp receipts → results. Sub-second mtimes (epoch …): F024 tsr 049.62 < S.jsonl 074.23. F024_blind tsr 127.91 < blind_A.jsonl 128.45; blind_MN.jsonl at 115.97 comes *before*, as declared. F025 tsr 890.12 < run.stderr (created at launch) 890.46 < run.jsonl 895.74. F026 tsr 072.06 < stderr 072.23 < jsonl 086.82. F027 tsr 246.50 < shuffle.stderr 246.69 < shuffle.jsonl 248.60; amn.jsonl at 230.13 comes before, as declared. My replays ran 2.0–2.4× slower than these windows (B 3.5 s against 1.74 s; F025 12.9 s against 5.3 s; F026 33 s against 14.6 s; F027 4.5 s against 1.9 s). The B family, which has no ordering question, shows the same ratio, so the slowdown is systematic to my replay. It is not a sign of early runs. **Limit:** the stamps prove only that each prereg existed by time T. That the runs came afterwards rests on local mtimes and author-set commit times, which are consistent but forgeable. The missed blind predictions (PAIR, H-robust) are weak evidence of good faith, not proof. |
| `f024_saddle.py S` | **PASS** | Byte-identical to `results/F024/S.jsonl` (18 rows). |
| `f024_saddle.py F` | **PASS** | Byte-identical (20 rows). Minor provenance note: the committed `F.stderr` contains `DONE.`, which the committed code never prints, and its mtime (082.03) is later than B's finish. So the recorded invocation was a wrapper, not the bare script. The result is unaffected. |
| `f024_saddle.py B` | **PASS** | **Full replay of all 10,560 rows, not a subset**: byte-identical. |
| `f024_blind.py MN`, `A` | **PASS** | Both byte-identical (8 rows each). |
| `f025_fakes.py` | **PASS** | Byte-identical (252 rows). |
| `f026_local.py` | **PASS** | Byte-identical (500 rows). |
| `f027_blind_robust.py AMN`, then `shuffle` | **PASS** | AMN byte-identical (18 rows). The shuffle selection argument is not recorded. I used `[{"graph":"G2","coupling":"CAP34"},{"domain":"F010","n":4,"K":3},{"domain":"F010","n":5,"K":3}]`, and the output was byte-identical (80 rows). The original selection argument should be recorded. |
| Summaries and Brier scores | **PASS** | Recomputed by my own script (`scratch/review_f024_f027/analyse.py`). Brier: F024 main .1346, blind .304; F025 .2495; F026 .2592; F027 .2605. All match the readings. Every count quoted in the readings matches the data, apart from the wording issues in §4. |

## 2. Independent recomputation (own code, no repo imports)

Code: `scratch/review_f024_f027/indep.py`, `indep_shuffle.py`, `indep_k3.py`. Outputs are in the matching `*_out.txt`
files.
- The implementation is my own: vectorised costs, a fibre table per K-set, and an explicit minimax game tree with
  pruning.
- The **cost model is the repo's**. There is no independent source for the semantics of the F010 loss or the
  regret loss, so this checks the computation, not the modelling.

| cell | mine (A, M, N) | committed | status |
|---|---|---|---|
| discretised F010 (4,2,8), full t grid (495 inputs) | (14, 14, 18) | (14, 14, 18) F.jsonl | PASS |
| G2 + SUM, g = 8 (3,951 inputs) | (5, 4, 6) | (5, 4, 6) S.jsonl | PASS |
| G2 + PAIR, g = 4 (625 inputs) | (4, 2, 4) | (4, 2, 4) blind_A | PASS |
| extra: G2 PAIR g=8, CAP g=4, CAP g=8, SUM g=4 | (8,5,8), (2,2,4), (5,5,8), (2,2,3) | identical | PASS |
| local-shuffle fake, F010 (4,2,8) full, b = 2, seeds 0, 7, 13 | (14,14,18) each | (14,14,18) each, F026 run.jsonl | PASS |
| extra: F010 K=3, g=8, b=2, 20 seeds: (4,3,8) full; (5,3,8) mid | real (6,6,8), fakes all (8,8,8); real (10,10,18), fakes all (16,16,18) | identical to F027 amn/shuffle | PASS |

Built-in controls:
- PAIR is a **positive control** for detecting M < A: found.
- CAP is a positive control for detecting a gain: found.
- Every fake row keeps zero full-information loss: checked per input.

## 3. Attack points

**1. Is M computed correctly, and is the sandwich proof right? PASS.**
- Code: `stack` is (sets × inputs) fibre losses; `M = stack.min(axis=0).max()` and `N = stack.max(axis=1).min()`.
  This matches the definition, and my own code agrees on 7 shortest-path cells plus F010.
- The proof needs three things:
  - (i) each adaptive leaf is exactly the fibre of the coordinates read on that path;
  - (ii) L is **monotone under inclusion**, because the reader may stop before K reads (the code stops at loss 0),
    and the bound needs L(fibre of S(x)) ≥ L(fibre of a K-superset);
  - (iii) n ≥ K.
- All three losses are of max type, so (ii) holds:
  - F010: max over t, min over j, max over x in F;
  - shortest paths: min over routes, max over x in F;
  - Boolean: 0 if f is constant on F, else 1.
- N ≥ A holds because a fixed reader is a special case of an adaptive one.
- Observed: 0 violations across all 10,560 + 20 + 18 + 8 + 18 F024/F027 cells and all 820 fakes.

**2. F024 blind: were predictions fixed before A? PASS, with the limit stated in §1.**
- The stamp at 23:38:47 GMT comes after blind_MN (115.97) and before blind_A (128.45). The A phase takes about
  0.4 s, so a run started after the stamp fits.
- The A code was committed together with the predictions, in `27518a4`.
- The predictions themselves (PAIR and CAP gain at .80) follow from M < N alone, as stated.

**3. Shuffle construction; fibres and zero loss kept? PASS.**
- F025 permutes whole loss rows among all inputs. F026 permutes rows within blocks ⌊x/b⌋ per coordinate. Both
  match the readings.
- b = 9 equals the F025 full shuffle with the same seed in **100/100** overlapping rows.
- Fibres are unchanged, because the input array is untouched.
- Each input keeps a zero-loss action, because rows move intact (checked).
- The b = 2 shuffle is not trivial. In F010 (4,2,8) full it moves 421–428 of 495 rows, yet 100/100 fakes from my
  own RNG reproduce (14,14,18).
- Caveat: in most (cell, b) pairs all 20 seeds give the same (A, M, N). Gap rates such as 1.00 or 0.00 are
  therefore close to deterministic properties of the block structure, not estimates from 20 independent draws.
- Wording: F025's "keep … the per-input losses" should read "keep the multiset of per-input loss profiles".

**4. Selection effects. PARTIAL.**
- F025 is honest about selecting gap cells, and it flags its own apples-to-oranges comparison: 18/20 real cells
  at g ∈ {4,8} against 59/160 fakes at g = 8.
- F027 chose its cells after computing their A, M and N, and used 2 of the 4 K = 3, g = 8 F010 gap cells without
  giving a reason. My computation of the other two:
  - (4,3,8) mid: real (5,5,7); every fake (8,8,8); gap rate 0;
  - (5,3,8) full: real (14,14,18); every fake (16,16,18); gain ratio .50.
  - Both are non-robust, so all 4 K = 3 cells are non-robust and the selection did not favour withdrawal.
- **H-robust failed in-sample.** Apply F027's preregistered criterion (gap rate ≥ .8 *and* mean gain ≥ .8 × real)
  to F026's own A = M cells: only 2 of 4 are robust. F010 (4,2,8) mid has ratio .50; CAP has ratio .67. The
  hypothesis was read off gap rates. Under a gap-rate-only criterion, F027 would have scored 3/4.
- F025's 86% A = M among gapped fakes is mostly a K = 3 effect: 48/52 at K = 3, 7/12 at K = 2.

**5. Wording that claims more than is shown. FAIL.** See §4.

## 4. Wording that claims more than is shown (required corrections)

1. **"accounts for every zero-gain shortest-path cell (16/16)"** (packet).
   - The same false claim appears as **"A saddle explains every 'no gain' case we have seen"** in F024
     READING item 1, and in the messages of commits `27518a4` and `3b7dc6a` ("saddle explains all zero-gain cells").
   - It is contradicted inside the packet:
     - blind PAIR g = 4 and 8 have no gain and M < N, so across all shortest-path cells 20/22 zero-gain cells have a
       saddle, not all;
     - the Boolean family has **684** zero-gain cells without a saddle (8,190/8,874), shown in the reading's own table;
     - 34 F025 fakes are zero-gain without a saddle (29 SUM, 5 F010);
     - F027 G2 SUMA at g = 6 and 8 has M < A = N.
   - True only for the 16 main-run S cells.
   - Commit `34556b8` (not reviewed) adds a correction based on new cells. It should also cite these in-packet
     counterexamples, and the packet's claim line should be amended.
2. **F024 item 3, "F010 is special in one exact way (A = M)".** F025 superseded this (A = M is largely generic to
   the observation geometry). F024's reading should point to that. "As in the continuum theorem" (manuscript
   Lemma 3.2) was not checked here.
3. **F025: "Fully shuffled fakes usually lose the gap altogether (a saddle appears)"** and the packet's "full
   shuffles usually create saddles".
   - Saddles appear in 137/240 = 57% pooled, but the rate varies widely:
     - CAP 40/40;
     - F010 K = 2: 68/80;
     - F010 K = 3: only 28/80;
     - SUM 1/40.
   - SUM fakes lose the gap *without* a saddle (29/39 with M < N). The mechanism ("adaptive and fixed fail equally
     and a saddle appears") is wrong for SUM.
4. **F025: "A = M … mostly carried by observation geometry (86% of gapped fakes)".** Scope it to K: 48/52 at
   K = 3, 7/12 (58%) at K = 2. The K = 2 evidence is thin.
5. **F026: "CAP behaves the same way: unchanged up to b = 3".** At b = 2 the mean gain falls from .375 to .250, and
   0/20 fakes equal the real cell. At b = 3 all 20/20 equal it, which is non-monotone.
6. **Packet and commit `4948f5e`: "F010 and CAP gains survive / unchanged under shuffles within 2 steps".**
   - True for the *gap rate*, which is 1.00 in all four A = M cells.
   - The *gain size* is unchanged only in the two full-grid K = 2 F010 cells (20/20 identical to real). F010 (4,2,8)
     mid loses 50% and CAP loses 33%.
   - After F027, the F010 K = 3 cells lose the gap or 50–75% of the gain at b = 2.
   - So "F010's gain is carried by coarse structure" holds only for full-grid K = 2.
7. **F026 table header "A = M among gapped fakes".** The code computes it among fakes with M < N, the prereg's
   wording. Scoring is unchanged: W5 still fails, with A = M = .30 at b = 5 among fakes with A < N.
8. **F027: "The F026 pattern was a coincidence of 5 cells".** Under F027's criterion the pattern held in only 2/4
   of F026's A = M cells (see §3.4). It was formed on a looser notion of robustness than the one tested. The
   withdrawal stands on the preregistered criterion, but the explanation should say this.
9. **F026: W6 "closed".** It is legitimate under the prereg's rule, but the evidence is coarse:
   - the b grid is {1,2,3,5,9}, so b* = 9 is censored and means only "> 5";
   - CAP's b*/g = 5/8 equals F010 (5,2,8)'s.
   - Say "closed for these 5 cells on this b grid".
10. **Minor.**
    - F025.md and F026.md are headed 2026-12-19, but were stamped 2026-12-18, 23:51 and 23:54 GMT (18:51 and 18:54
      local).
    - The F027 shuffle selection argument and the F024 wrapper that wrote `DONE.` are not recorded.

## 5. What is established

- **Exact:**
  - every committed row of F024–F027, reproduced byte for byte by full replay;
  - the key cells, recomputed by independent code;
  - the sandwich M ≤ A ≤ N (proved, standard; conditions in §3.1);
  - "saddle ⇒ no gain";
  - F010 discrete A = M in 20/20 cells;
  - the blind PAIR misses and CAP hits;
  - F025 and F026 counts as tabulated;
  - H-robust failing its blind test (1/4; 0/4 on the F010 K = 3 cells, including two the author did not select).
- **Not established:**
  - "a saddle accounts for every zero-gain case", even restricted to shortest paths;
  - "CAP unchanged up to b = 3";
  - "F010 gain unchanged at b = 2" beyond the full-grid K = 2 cells;
  - "full shuffles usually create saddles" as an unscoped statement.
