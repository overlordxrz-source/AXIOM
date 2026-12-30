# Conditional policy review supplement

Claim, exact scope and proof in research/foundations/H1/PANEL_TURN.md, forecast in research/preregistrations/PANEL_TURN.md at 7d7001a4. Same premises as PANEL with a restricted readout for the upper bound. No claim for larger panels.

| Step | Replay | Expected |
|---|---|---|
| All comparison types | python3 -B experiments/PANEL/turn.py | results/PANEL/turn.log exactly, forecast 655 True |

Please attack (1) coverage of all possible comparison types and no information leak, (2) path count and cases for two opposing rows, (3) disjoint successes, (4) hidden cycle lower bound against interleaving adaptive policies, (5) scope of comparison feedback. Check the histogram by an independent route. Record concrete failures or caveats and verdict separately from main results.
