# PAIRLEARN independent agent review

**Established as stated** for online jobs with the stated feedback, unrestricted partitions for correctness, and inputs fixed independently of the solver's coins. This review concerns the three mathematical results and finite checks only. I found no wrong premise or numerical discrepancy in the reviewed version.

Reviewed SHA-256 digests

- `research/foundations/H1/PAIRLEARN.md` b63f7e1bdaae25ab1e078f681c0b91633a9fa85bd620a85528116626f610b31d
- `experiments/bridge29/online.py` d773b39db9a4db06ef9924fb4979957d88c632557509003790c82563258c7da8
- `results/PAIRLEARN/online.log` 34fd506d18f5aa905b89cba917f0c65dcd862e1d67343126e8bc7875f03af3a1

## Replay

1. **PASS** — Online proof and controls. Write F(d) = sum over 0 ≤ i < d of 1−1/(r−i). The fixed-sequence upper cost is F(D_T). The without-replacement lower prior realizes F(min(T,r)), and the stable independent uniform prior yields E[F(D_T)] in minimax expectation. A union bound r(1−1/r)^T and bounded F give limit F(r) = r−H_r. Each independent restart costs 1−1/r in excess. At r=4 and T=100 the worst stable total is 700+23/12, while fresh uniform gives 775.
2. **PASS** — Ran `python3 -B experiments/bridge29/online.py` with assertions enabled. Exit 0, zero errors or warnings, stdout byte-identical to the listed log.

```
r matchings orders worst/limit iid-at-2r fresh-per-job
2 3 6 1/2 1/2 1/2
3 15 90 7/6 283/243 2/3
4 105 2520 23/12 31211/16384 3/4
```

## Attacks

1. **PASS** — Off-support correctness. Exactly the sign masks other than a lone negative are realizable, by separating the positive components. With at least two unasked, either value on any selected edge extends to such a mask. With one unasked and two negatives already seen, both signs remain possible. For example, on four edges a prefix −−+ allows both −−++ and −−+−. Known matching information cannot remove that ambiguity. Prior jobs constrain only the query policy. A malformed report can trigger the stated fallback without jeopardizing correctness.
2. **PASS** — Repeats and exhaustion. Whichever negative appears first on a repeat, the other is still unread. Moving it to last works even if the tentative last was the first label's partner or belonged to another pair. With zero unseen pairs on four labels, tentative last 0 and truth {2,3}, the order 1,2,3,0 changes to 1,2,0,3 and costs three. With one unseen pair either tentative label saves the check on that pair. The earlier **deliberately false test draft**, lacking promotion, predicted 1/2 expected excess on two jobs both {0,1} at r=2. Actual excess was 3/2 because job two left 2 or 3 last. Disabling promotion in memory in the script produced one expected AssertionError at the repeat test, line 56, exit 1, zero warnings. The real policy achieves 1/2.
3. **PASS** — Posterior and minimax. Conditional on the solver's coins, the same past reports give identical transcripts for every compatible completion. A specified length-t prefix has probability r^(-t) with replacement, or (r−t)!/r! during the distinct phase, on every such completion. For u positive the chance of a fresh next pair also does not depend on the completion. Each given pair of unmatched labels then has probability 1/[u(2u−1)] conditional on freshness. The all-positive path with a first negative at each possible checked position gives at most one saved pair per position, pointing strictly forward to the inferred label. Thus even a subset of 2u labels contributes at most 2u−1 saved pairs. This bounds capture by 1/u. Average over fixed inputs first to bound the worst case for every randomized solver. No exchange of max and expectation over coins is needed.
4. **PASS** — Fixed orders and redraw. Conditional on the actual stable matching and past, a predetermined final edge singles out one pair among r. Even knowing that matching leaves capture 1/r. Fresh uniform redraw gives equal mass on every two-label subset, so the tree bound gives the same capture. Uniform single-edge frequencies alone give no posterior independence guarantee.
5. **PASS** — Code and scope. The prefix loops cover ordered matchings with every possible one-step repeat. Sorted distinct history is the policy state, so consecutive repeats add no new state. The off-support loop uses one representative history, and the replacement recurrence uses one representative matching. The implementation is a simulator, with invalid-history fallback specified in prose. The lower bounds and generalization to arbitrary r come from the proof.

## Independent calculation

Used a decision recursion on all feasible sign masks without importing the policy, tree theorem or matching generator. For each partial observation, stop at a single legal full mask. Otherwise add the total prior weight of consistent masks to the minimum over unread labels of the sum of child costs. Zero-weight branches can read everything at zero weighted cost. Divide by total initial weight and subtract 2r−1. For d disjoint seen pairs, tested uniform seen-only and unseen-only priors separately wherever nonempty, and a mixture weighting each seen pair by max(1,2u−1) and each possible unseen pair by one. Seen-only gave zero, the mixture gave max(0,u−1)/r. Enumerated every length-2r word over r symbols and counted distinct symbols directly for the independent uniform draws. Exit 0, zero errors or warnings. Scratch source and outputs are in `scratch/pairlearn-review/referee/`.

| r | Unseen-only optima by increasing d | Word counts by increasing D from 1 | Sum | Word average |
|---|---|---|---|---|
| 2 | 1/2, 0 | 2, 14 | 1/2 | 1/2 |
| 3 | 2/3, 1/2, 0 | 3, 186, 540 | 7/6 | 283/243 |
| 4 | 3/4, 2/3, 1/2, 0 | 4, 1524, 23184, 40824 | 23/12 | 31211/16384 |

The recorded 0.98 prediction for replay, independent agreement and mutation rejection held. No mismatch triggered the stop rule.
