# F027 reading: blind test of H-robust (prereg stamped 23:57:26 GMT; NOT reviewed)

|cell (A = M)|real relative gain|b = 2: gap rate, mean gain|predicted|outcome|
|---|---|---|---|---|
|G2 CAP34 g=6|.500|1.00, .250|robust|**miss** (gain halved)|
|G2 CAP34 g=8|.333|1.00, .333|robust|hit|
|F010 (4,3,8) full|.250|0.00, 0|robust|**miss** (gain destroyed)|
|F010 (5,3,8) mid|.444|1.00, .111|robust|**miss**|
|all four robust (p .25)|–|–|–|**miss**|
Brier .26; 1 of 5.

**H-robust is WITHDRAWN.** Reaching the one-input bound does not make a gain robust to fine shuffles. The F026
pattern was a coincidence of 5 cells. The blind test worked as designed: a pattern found after the fact did not
survive new cases. The contrast direction (A > M ⇒ fragile) was never testable, because no new gap cell had A > M.

**State of the *adaptivity-gap reformulation* after F020–F027** (scope correction: this is my proxy from
F019_REV3_DESIGN, "when does adaptive reading beat fixed reading?". It is **not** the conjecture's own question.
H1-F asks which invariants preserve optimal actions across domains, and whether the correspondence can be discovered
cheaply.) Every candidate property of the proxy tested this session is withdrawn, generic, or shown to hold by
construction:
- the mechanism shares (resolution-dependent);
- the zoom limits (no comparable gap in shortest paths with independent weights);
- the saddle (necessary only, standard, and its "explains every zero-gain case" is false beyond the computed cells);
- A = M (carried by observation geometry);
- the shared carrying scale (W6 missed);
- H-robust (blind 1/4).

What remains true and reusable: a validated zoom procedure, a null-model method (local shuffles), the saddle
explanation of zero-gain cases, and the exact computational tools.

## Review corrections (2026-12-19; [REVIEW_F024_F027](../../research/reviews/REVIEW_F024_F027.md): withdrawal established)
- **"A coincidence of 5 cells" misdescribes it.** Under F027's preregistered robustness criterion, H-robust already
  held in only 2/4 of F026's own A = M cells. It was formed on a looser notion (gap rate) than the one tested.
- The reviewer ran the two F010 K = 3 cells I left out of the shuffle selection: both fail as well (0/4 there).
- Provenance: the shuffle selection argument is recorded in the command line in this session only, not in a file.
  It was `[{"graph":"G2","coupling":"CAP34"},{"domain":"F010"}]`.
- The F024 `F.stderr` "DONE." line came from an uncommitted wrapper.
