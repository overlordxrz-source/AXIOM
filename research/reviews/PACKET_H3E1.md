# Review packet: H3-E1 (HRLR versus baselines on OPS-1)

## Claim under review

The full claim is in `research/experiment_reports/H3E1.md`.

**(A) Preregistered.**
- Scored exactly per `research/preregistrations/H3E1.md` (with A1–A3), Q1 and Q3 hit; all other predictions miss.
- Q7 and Q8 miss, so H3-R (the relational workspace gives a generalisation advantage) is not supported at this
  scale.
- Q5, Q6 and Q11 are provisional until the ceiling runs finish (note C1).

**(B) Exploratory, not preregistered:**
1. Iterating an op-indexed latent transition drives compositional and length generalisation. The transformer
   scores 0 on T_comp.
2. The TP loss hurts both latent types, and is satisfied by a degenerate solution: the batch variance blows up,
   while the transition does not predict within a domain.
3. Slots give no gain, and lose on cross-domain transfer.
4. The T_xdom failure is located as off-manifold drift of the transition's output. This comes from the chain-repair
   check, whose fix is an oracle.
5. The op representation causally selects the transformation (op swap).

## Dependency chain

| step | file | claims | replay | expected |
|---|---|---|---|---|
| 1 | `results/H3E1/run_*.jsonl` (25) | each run finished, with a `final` line | `grep -l '"final"' results/H3E1/run_*.jsonl \| wc -l` | 25 |
| 2 | `experiments/h3e1_hrlr.py` `cmd_analyse` | preregistered scoring | copy the repo's `results/H3E1` (without `summary.json`) to scratch and run `analyse` on a config whose namespace points there, or call the functions directly | `results/H3E1/summary.json` predictions: Q1 T, Q3 T, the rest F |
| 3 | `scripts/h3e1_posthoc.py` | per-seed tables, 25 exploratory comparisons, A3 summary | `.venv/bin/python scripts/h3e1_posthoc.py` (no `--out`) | matches `results/H3E1/posthoc.json` |
| 4 | `results/H3E1/mechanism.json` | A3 causal checks | read it; optionally recompute one model's chain check (light, 1 thread) | values in report §4.1–4.2 |
| 5 | `scripts/h3e1_gapcheck.py` | the TP denominator is inflated 10³–10⁸×; the within-graph error is ≥ 2× graph variance in H | `.venv/bin/python scripts/h3e1_gapcheck.py .` (needs the local weights `results/H3E1/model_*.pt`; light) | matches `results/H3E1/gapcheck.txt` |
| 6 | `scripts/h3e1_slot_summary.py` | slots carry no cross-domain roles | refuses to overwrite: copy it to scratch and change the output path | matches `slot_ablation_summary.json` |

## Premises not proved here

- **Primary-subset masks.** `primary_masks` is correct, so items scored "primary" really are unsolvable by any
  trained word's permutation. This was checked in design review and by tests, but not independently since.
- **Data leakage tests.** `tests/test_ops_universe.py` covers the data and leakage checks.
- **lr selection.** The lr for H and V was tuned under the pre-A2 TP masking (disclosed in A2).

## Attack points

1. **Scoring code against the preregistration text.**
   - Does `cmd_analyse` implement each Q exactly as written in §5 plus A1–A3? In particular, check the not-tested
     and floor logic, and Q10's CI requirement.
   - A2.5 (ceiling) was NOT implemented; note C1 admits this. Is anything else unimplemented?
2. **Seed bimodality.** H's T_comp scores are 0.56, 0, 0, 0, 0. Does any verdict hinge on a t-interval over bimodal
   data?
3. **The gap diagnostic (§4.3).** Is "variance inflation by between-domain spread" the right reading of the
   numbers? Check whether a different reading fits as well:
   - one huge dimension;
   - a scale blow-up within every domain;
   - a bug in the diagnostic (a normaliser mismatch with `tp_loss`).

   Recompute one number your own way, for example the per-domain latent variance and the between-domain centroid
   spread for one model.
4. **The chain repair.** It uses all items, not the primary subset. Does any §4.2 sentence overclaim? For example:
   - is the "answer via the encoder's latent" just 1-op graph accuracy, which is in-distribution?
   - is "drift" established, or only "the second step fails on the transition's own outputs"?
5. **Multiplicity.** 25 exploratory comparisons, with no correction. Which §2 claims survive Holm or Bonferroni at
   5%?
6. **Compute and lr confounds.** H was trained at lr 3e-4, the smallest in the grid. Is "TP hurts" confounded with
   lr? Use the tuning file `results/H3E1/tune.jsonl` (val only) to judge.
7. **Report against files.** Check every number in the report against the result files.

## Constraints for the reviewer

Two heavy training jobs are already running on this 16 GB machine.
- **Run nothing heavy.** No training, and at most single-threaded inference on one model at a time.
- **Modify no existing file.** No git commit, checkout or stash.
- Write scratch files only under `scratch/review_h3e1/`.
- Write exactly one review file: `research/reviews/REVIEW_H3E1.md`.
