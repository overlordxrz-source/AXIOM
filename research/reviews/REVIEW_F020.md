# Independent review: F020, three sources of adaptive advantage

Reviewer: fresh agent with no shared context. Date 2026-12-18. Scope: `research/reviews/PACKET_F020.md`,
`research/preregistrations/F020.md`, `experiments/f020_mechanisms.py`, `experiments/f020_summarise.py`,
`results/F020/READING.md` and the committed outputs. All reviewer outputs are in `scratch/review_f020/`. No existing
file was modified.

## Verdict

**Established with caveats; claim 2 (the remainder) and the cited example are NOT established as stated.**

- **The numbers replay exactly.** All committed outputs reproduce byte for byte. An independent
  reimplementation gives the same answer on all 13,120 n=3 rows and all 80,000 n=4 rows, with zero field
  mismatches.
- **Claim 1 is established.** Pure-predictability and pure-irrelevance gap instances both exist. The n=3 split
  (48 / 504 / 336) is unchanged when skips are made optional.
- **Claim 2's size and interpretation depend on the forced-skip definition.** If the reader may decide at each node
  whether to skip a skippable coordinate, much of the remainder disappears:
  - K=2 BY: 476 instances (9.3% of total gap) drop to 146 (147/5,184 = 2.8%).
  - K=2 WC: 183 instances drop to 0.
  - K=3 is barely affected: BY 124 → 117, WC 104 → 97.
  - Genuine order switching does exist (example below), but it is about 2–3% of the gap, not 9.3%.
- **READING's "pure (c)" example (mask 39652, f 105) is not pure (c).** With optional skipping a single priority
  list is exact on it, using one a′ skip.
- **Claim 3 stands under the preregistered definition but rests on the wrong witness.**
  - The kill rule is literally met by 40 instances at K=2 BY.
  - All 40, including the cited example, vanish under optional skipping.
  - P_impl does survive as falsified under optional skipping on 4 K=3 BY instances, for example mask 12831, f 150.

## Replay rows

|row|result|evidence|
|---|---|---|
|prereg stamp|**PASS** (Sectigo checked by another route)|The request imprint is SHA-256 `1101d144…c91976`, which equals the hash of `F020.md` at bfb0740 and in the working tree. DigiCert: `openssl ts -verify` gives OK against the system CA bundle, time **17:49:12 GMT**. Sectigo: `ts -verify` fails with "ess cert id not found". The same failure occurs on F019's Sectigo token, so it is an OpenSSL 4.1 / Sectigo ESS quirk. `openssl cms -verify` on the Sectigo token succeeds (chain to the Sectigo R46 root), and its TSTInfo carries the same imprint and time **17:49:13Z**. The run postdates the stamp: controls.jsonl mtime is 17:49:39Z and the results commit is 17:52:16Z. Note that the stamp covers only `F020.md`; the code was written at 17:49:35Z, after the stamp.|
|controls|**PASS**|`scratch/review_f020/controls.jsonl` is byte-identical (`cmp`) to the committed file. stderr is empty.|
|R1|**PASS**|`r1.jsonl` and `r1_summary.txt` are byte-identical. stderr is empty.|
|R2|**PASS**|`r2.jsonl` (80,000 rows) and `r2_summary.txt` are byte-identical. stderr is empty. Runtime was about 75 s.|

## Independent reimplementation (task 3)

`scratch/review_f020/indep.py` imports nothing from the repo. It is built differently from the original:

- **A:** recursion on the consistent set only, with no read-set bookkeeping. Rereads and uninformative reads are
  excluded because they are dominated.
- **Restricted readers:** evaluated by simulating every input along its path and grouping inputs by leaf, not by
  recursion.
- **Classifier:** built from maps from the projection to sets of x_k values and sets of f values, not from fibre
  lists.

Results:
- n=3, all 13,120 rows: 0 mismatches on A, N, V_a, V_aa, V_b, V_all, rem and has_b (`cmp_r1.txt`).
- n=4, all 20,000 instances × K ∈ {2,3} × {WC, BY}, same seed and generator order: 80,000 rows, 0 mismatches
  (`cmp_r2.txt`). Every summary count agrees: 888/48/504/336; 5,004/672/2,394/1,462/476, 482/5,184; 40, 25, 6
  and 5 P_impl counterexamples.
- Direct classifier comparison, with a harness that imports both versions: 339,095 (history, coordinate) nodes
  (all of n=3, plus a sample at n=4), 0 mismatches (`classifier_direct.txt`).
- Checks not in the original:
  - min(V_*) > N never occurs, so forced skipping never does worse than the fixed set.
  - rem > 0 never occurs on a no-gap instance.

## Attack points

**1. Classifier faithfulness: PASS.** Read coordinates are constant on X_h. Keeping them in the projection
therefore yields exactly the fibres of the projection onto the unread others. The node-by-node comparison
(339,095 nodes, 0 mismatches) confirms the code matches the definitions.

One caveat is about the definition, not the code. Type a′ calls x_k implied by the *other* coordinates. Two unread
coordinates can each be implied by the other, so both are a′. A forced {a,a′} reader then skips both and loses the
information.

**2. A and N correct: PASS.** Early stopping at a pure leaf is valid because loss 0 is minimal. A read that leaves
one child spends budget and is dominated. N is the minimum over all K-subsets. Both values agree with the
independent formulation on every row.

**3. The scan restarts from the top of π: PASS.** This matches the preregistered wording: "reads the first
coordinate of π that is unread and not skippable". Restarting lets a coordinate skipped earlier be read later. That
only enlarges the reader class, so it can only *lower* the remainder and does not bias the claim that the remainder
is positive.

**4. Alternative remainder definitions: FAIL for the interpretation; order switching persists, but much smaller.**
I computed three alternatives (`indep.py` `optional_skip_value`, `depth.py`, `depth_summary.txt`):

- (i) **Optional skip, one list, rule {a,a′,b}.** At each node the reader may pass over any prefix of skippable
  unread coordinates in π and read the next one. This class contains every forced-rule reader and the fixed set.
  - Sanity check, A ≤ opt ≤ min(N, V_*): 0 violations in 80,000 rows.
  - Negative control: with an empty rule on the multiplexer the value equals N (WC 1, BY 2), so the class is not
    secretly full adaptivity.
- (ii) **Depth-dependent priority lists, forced skips, minimised over the 4 rules.**
- (iii) **Depth-dependent lists with optional skips.**

Remainder (instances; share of total gap):

|run|preregistered (forced)|(ii) depth lists, forced|(i) optional, one list|(iii) depth lists + optional|
|---|---|---|---|---|
|n=4 K=2 BY|476; 482/5,184 (9.3%)|476; 482|146; 147/5,184 (2.8%)|146; 147|
|n=4 K=2 WC|183; 183/2,939|183|**0**|0|
|n=4 K=3 BY|124; 124/5,436 (2.3%)|124|117; 117/5,436 (2.2%)|117|
|n=4 K=3 WC|104; 104/4,800|104|97|97|
|n=3 K=2 both|0|–|0|–|

Order switching persists in a genuine form:
- **K=2 BY example** (i=92, mask 30390, f 245; A=2, N=3, all classes 3). The only optimal first read is x4.
  - On x4=0, x3 is strictly best and x2 is *not skippable*.
  - On x4=1, x2 is strictly best and x3 is *not skippable*.
  - Whichever of x2 and x3 a list puts first, it is read on the wrong branch at a cost. This is (c) in pure form.
- **K=3 BY example** (i=443, mask 12831, f 150), with no type b at any history. The first read is x4.
  - On x4=0 only x2 is exact, and x1 is not skippable there.
  - On x4=1 only x1 is exact, and x2 is not skippable there.

However, about 70% of the K=2 BY remainder, and all of the K=2 WC remainder, comes from *forced* skipping, not from strategy switching. In the cited example the cause is the mutual-a′ trap
described under attack 1. I did not attribute the causes across the other instances. The headline "9.3%" measures
the preregistered class, not mechanism (c).

**5. n=3 symmetry argument: PARTIAL.** The conclusion is correct: remainder 0 at n=3 is confirmed by two
independent implementations, and it still holds for the optional class. The argument as written is wrong and
incomplete:

- **"Symmetric under swapping" is false.** On the full square, 4 of the 10 targets that depend on both bits are not
  swap-symmetric, for example x AND NOT y. They are symmetric only up to negating inputs.
- **It covers only full sub-cubes.** After one read, X_h can be any subset.
- **It does not show that a single rule and list work across both branches and at the root.**

A corrected local lemma checks out on all 80 two-coordinate sub-problems under both losses (`lemma_n3.txt`): with
one read left, if one read is strictly better, the other coordinate is skippable (a, a′ or b). The exhaustive
count, not the argument, is the evidence.

**6. "Union = factoring condition by definition": PASS.** Types a and a′ force all fibres to size 1, so f factors
trivially. Type b is factoring with a size-2 fibre. Conversely, factoring with all fibres of size 1 is a or a′,
otherwise b. Item 1 claims nothing more, and it calls the unification vocabulary, not a discovery. The
distinctness half also survives optional skipping at n=3: 48 instances explained by a/a′ only, 504 by b only and
336 by both (`opt_n3.txt`).

## Wording in READING.md that claims more than is shown

1. **Header, "stamped 17:49:13 GMT".** DigiCert says 17:49:12 and Sectigo 17:49:13. Give both.
2. **Item 2, the example "That is mechanism (c) in pure form … the order changes without any skip".** This is false
   for mask 39652, f 105. At x1=1, x4 is type a′. The list (x1, x4, x2, x3) with an optional a′ skip of x4 is exact
   at K=3. The forced {a,a′} rule fails only because at (x1=1, x2=1) x3 and x4 are mutually a′ and both get
   skipped. "No priority list with any skip rule is [exact]" holds only for forced skips.
3. **Item 2, "checked by separate code".** The separate code is not committed; a grep for 39652 finds no script.
   This is the same provenance gap that was fixed for F010.
4. **Item 2, "9.3% … and 2.3%".** These must be labelled as values for the preregistered forced-skip class. Under
   per-node optional skips the values are 2.8% and 2.2%.
5. **Item 2, "Why n=3 shows none".** Replace the symmetry sentence with the corrected lemma, and say that the
   exhaustive count is the evidence.
6. **Item 3, the trap 1 correction ("at n=4 it often is not, 183 WC instances, K=2").** All 183 are artefacts of
   forced skipping: with optional skips the K=2 WC remainder is 0. The single-list obstruction under WC is real only
   at K=3 (97 instances). "Trap 1 was right only at n=3" is too strong.
7. **Item 4, "falsified by 40 BY instances at K=2, including the example above".** True under the preregistered
   definition, so the kill rule is met. But all 40 disappear under optional skipping. The falsification is robust
   only through K=3 instances: 4 BY and 3 WC survive, for example mask 12831, f 150. Cite one of those as the
   witness.
8. **Packet claim 2, "unexplained by any fixed-priority-list reader with these skips".** Add "with forced skips".

## Required corrections

- **C1.** Mark the 39652/105 "pure (c)" example withdrawn as such. Replace it with a genuine witness, for example
  K=2 BY mask 30390, f 245, or K=3 BY mask 12831, f 150, and commit the code that checks it.
- **C2.** Report the remainder under both definitions, forced (preregistered) and per-node optional. State that
  most of the K=2 remainder is a forced-skip artefact (the cited example is a mutual-a′ case; the causes in the other instances were not
  attributed).
- **C3.** Retract the "183 WC" part of the trap 1 correction, or restrict it to forced skipping. Under optional skips
  the WC obstruction appears only at K=3.
- **C4.** Re-witness the P_impl falsification with a K=3 instance that survives optional skipping, and say that
  the 40 K=2 instances depend on the definition.
- **C5.** Fix the n=3 argument wording (the symmetry claim, non-full sub-problems).
- **C6.** Give both stamp times, and note that the Sectigo `ts -verify` ESS failure is a tooling issue (the CMS
  signature verifies).

## Reproduction (scratch/review_f020/)

`controls.jsonl`, `r1*.{jsonl,txt}` and `r2*.{jsonl,txt}` are the replays. The other files:
- `indep.py`, `indep_r1.jsonl`, `indep_r2.jsonl`: the independent implementation and its outputs.
- `cmp.py`, `cmp_r1.txt`, `cmp_r2.txt`: the row-by-row comparison.
- `classifier_direct.txt`, `lemma_n3.txt`, `opt_n3.txt`: the classifier check, the n=3 lemma and the optional-skip
  split.
- `depth.py`, `depth_rem.jsonl`, `depth_summary.txt`: the depth-dependent alternatives.
- `example.txt`, `survivors.txt`: the example and survivor analyses.
- `sectigo_*`: the Sectigo CMS check.
