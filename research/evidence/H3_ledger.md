# Evidence ledger — H3 (HRLR)

| date | form | source | claim tag | verdict | note |
|---|---|---|---|---|---|
| 2026-12-14 | H3-S, H3-R, H3-M | — | — | NO EVIDENCE | Dimension count recorded (dense order-n tensor infeasible beyond n ≈ 8–10; factorised forms only). Prior art (LCM, Coconut, recurrent depth, Slot Attention) shows several H3 components already exist individually. |
| 2026-12-15 | H3-E1b training diagnostic | [report](../experiment_reports/H3E1b.md), [review](../reviews/REVIEW_H3E1b.md) | Numeric, reviewed with four dirty-tree caveats | Impairment replicated | Full prediction loss 5/6 failures vs off 0/6. Weight .1 and detachment each 0/6. Cause unresolved. No change to H3-R. |
| 2026-12-15 | H3-E2 preflight | [report](../experiment_reports/H3E2_smoke.md), [review](../reviews/REVIEW_H3E2_smoke.md) | engineering only | mechanical checks pass | 12 cells on 48 training items. No validation, stability or accuracy conclusion. |
| 2026-12-15 | H3-E2 sizing | [report](../experiment_reports/H3E2_size.md), [review](../reviews/REVIEW_resume.md) | one validation seed | design review gate passed | All three hit at 4k; 1642/3000 validation rows repeat training inputs. |
| 2026-12-15 | H3-E2 structural factorial | [report](../experiment_reports/H3E2_orbit.md), [review](../reviews/REVIEW_orbit.md) | three matched seeds | P1 failed | 34.39% training macro vs 70% gate. Orbit-disjoint, P2–5 descriptive only. |
