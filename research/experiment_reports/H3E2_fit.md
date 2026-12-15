# H3E2_fit · balancing traded graph fit for bit fit

Numeric, training only, one paired seed (221), [independently replayed](../reviews/REVIEW_H3E2_fit.md). Registration and outcomes committed together, not independently timestamped.
[Registration](../preregistrations/H3E2_fit.md) · [raw counts and masks](../../results/H3E2_fit/run.json) · [packet](../reviews/PACKET_H3E2_fit.md)

Neither sampler reached 70% whole-answer exact on both training domains.

| Arm | Bit draws | Graph draws | Bits /48 | Graphs /2416 | Update CPU s |
|---|---:|---:|---:|---:|---:|
| Pooled |760|37,640|8 (16.67%)|1937 (80.17%)|23.24|
| Balanced |19,200|19,200|47 (97.92%)|102 (4.22%)|23.34|

Balanced minus pooled: **+81.25 pp bits, −75.95 pp graphs**. P1 (.8),
P2 (.6), P3 (.85) all hit. No new factorial. Balancing greatly increased
repeat exposure to the small bit set while nearly halving graph draws.
This comparison cannot separate lost graph exposure from interference or
optimization effects. CE averages nonpadding labels (5 per bit row vs 10
per graph row), so equal row counts do not equalize loss weight. A useful
next training-only control is graph-only fit at the balanced graph exposure,
with the same update clock. Do not reuse structural groups for confirmation.

Free-scale HRLR, prediction off, identical initial weights and schedule,
1,200 × 32 per arm. Unlike AX6, no zero-weight auxiliary computation,
one thread and one seed; compare within this pair, not to historical means.
Training rows audited; skipped graph sizes only advance surface RNG.
No validation/test examples scored or used for tuning. Oracle and corrupted
answers returned all and zero correct; changed allocation and short schedule
rejected. Three unit tests passed. Run exit 0, zero warning/error lines,
51.24 s elapsed. Packed mask recount agreed. Replay is not a new seed. TP loss was disabled, not construction of training surfaces. Held-out states were enumerated but not instantiated or scored.
