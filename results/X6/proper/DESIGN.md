# X6 proper · design note (draft for preregistration; nothing here is a result)

**One line: what is given, what is discovered.** Given: X5's frozen adder and frozen *undo* (learned parts, queried as black boxes), the 48 wheel positions as the only place symbols may sit, and one generic rule: *each symbol may switch on undo at one place for the entries it takes part in.* Discovered without being told: where each symbol sits, which symbols switch undo on and where, and whether any such account exists. Not given: groups, their number, which role (row or column) matters, which place, that a switch exists.

**Why this shape (from the pilots).** Activating a learned relation is all-or-nothing in these parts (pilot 2 diagnosis), so routing is chosen by discrete trial, not by a gradient. Gradient symbol search is unreliable (X5 limit 9; pilot 1). So symbols are wheel positions chosen by discrete search. Every answer comes from the learned parts: the body's answers on wheel positions with undo at each of the eight sets of places are read once into eight 48 × 48 tables. No arithmetic is written by hand inside the search.

**What it adds over the finder.** ~~(1) Operations come from learned mechanisms, not code; a wrong part can be put in the same place and must fail.~~ *Withdrawn (Check 4): the learned tables are ±x±y on 99.4% of entries, so on the wheel they are code, and the wrong part fails by algebra.* (2) The routing rule is per symbol, not two groups; D24, the random switch, x−y and −(x+y) are all special cases, and so are many tables that are not groups. (3) Later: reuse. A routing pattern found once (half the rows switch undo on y) becomes a cheaper starting guess on the next table; measure tries saved on tables that share it and harm on tables that do not.

**Arms.** Learned parts + per-symbol routing (the test). Same search with the *half* relation in place of *undo* (wrong part). Untrained body (control). Exact finder with its two-group grammar (reference; told more). X5 gradient search (floor). Plain deduction with three fixed laws (X5's simple rival).

**Tables, fresh relabellings.** True and expressible: x+y, x−y, −(x+y), D24, random switch, D24 with 10% wrong given entries. Need a part not in the library: Dic12, Z2×Z24 (both need a shift). Near-false: Z4×Z12, Z2×Z2×Z12, Z8×S3, S4×Z2, Z2×D12. Floors: isotope, random.

**Measures.** Solved (≥ .99 unseen right); refused (validation < .95); routing found (which symbols, which place) against truth; tries to first solution; total cost in network queries and search steps.

**Before registering.** Pilot 4 on practice seeds only: does the joint discrete search find D24 from learned tables at all, and how often per try? Forecasts and stop rule are written after that pilot, before any counted seed.

## Decision after Check 4 (2026-12-17)

On the wheel of 48, learned parts read as tables are exact arithmetic, so any X6 on this substrate is a test of a **search system**, not of learned mechanisms. Two HRLR questions are still testable here, and they are properties of the system, not of the parts:
1. **Reuse and consolidation:** a composition found on one table becomes a cheap starting guess or a new library item; measure tries saved on tables that share it (D24 → random switch; Z2×Z24's shift → Dic12, which needs the switch *and* a shift) and the harm on tables that do not (x+y, near-false groups).
2. **Choice among parts offered together**, priced by description length, with near-false groups under joint search.

The claim that *learned* parts matter needs a setting where they are not equivalent to a few lines of code (approximate, or with no closed form). That is a separate experiment, recorded as open.

**Next: X6 = reuse, with the exact finder as the system.** Pilot on practice seeds 6690–6699 first: tries to first solution with and without a remembered composition. Forecasts and stop rule follow the pilot.
