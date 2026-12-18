# F019 draft · Is "what every optimal strategy shares" more stable than "one optimal strategy" in a second, structurally different domain? (draft, not registered, nothing run)

**Owner's direction (2026-12-18, pasted brief):** "Continue investigating nontrivial invariants shared across sets of optimal reasoning trajectories in genuinely different problems and domains."

**Question.** [F017](F017.md) found, in one domain (F015 test selection: finite worlds, binary priced tests, expected cost), that properties shared by *all* optimal trees survive price perturbations more often than a tie-broken optimal tree does. The reviewed like-for-like margins are +.25 at tree level and +.10 at test level. Is this a property of optimal *sets* in general, or an artefact of that model? Test it in the F010 adaptive-reading domain. That domain differs in every structural respect: worst-case regret instead of expected cost, ordered continuous data instead of finite worlds, multi-valued reads instead of binary tests, and position weights instead of prices.

**Why it is not trivial.** A coarser property is not automatically more stable. In F010 the continuous optimum has very few ties (the best first read is a₁ or a₂, with ties only at some (n,K), such as r = 1 and 3 at (6,5)). There the set and the single strategy nearly coincide, and the F017 gap should vanish. A positive result would have to come from the structure of the optimal set, not from tie-breaking noise.

**Design (to be fixed before registration).**
* Domain 2 instances: the exact grid game of [f010_adaptive.game](../../../experiments/f010_adaptive.py), generalised to weights λᵢ(1 + εᵢ), at (4,2), (4,3), (5,3), with G chosen so that the grid contains the continuous thresholds (lesson of REVIEW_F010_ADAPTIVE: grids without v₀ create spurious optima). εᵢ is drawn from a 101-point grid in [−δ, δ], with δ ∈ {.05, .2}.
* Optimal set at the root: R* = all first reads attaining the game value. Path level: the set of read indices used on every optimal path.
* Like-for-like measures, as in F017's corrected table. (i) Member: a tie-broken optimal first read stays optimal after perturbation. (ii) Set: the core (indices read by every optimal reader on every path) stays core. (iii) The unique-optimum subset reported separately.
* Controls. Positive: a perturbation that rescales all λ by one factor leaves R* unchanged (exact invariance). Negative: λ redrawn at random gives the chance rate.
* Cross-domain comparison: report F019's set-minus-member margin next to F017's +.25/+.10, with intervals. Make no claim from one number.

**Forecasts (draft probabilities, to be fixed at registration).**
* W1 (.99) positive control exact, negative control at chance.
* W2 (.55) the set-minus-member margin is < .05 at both δ: the F017 effect does not appear when ties are rare.
* W3 (.35) the margin is ≥ .10 at δ = .2: the effect generalises.
* Falsifier of the "general law" reading: W2 true.

**Prior art to read before registering.** Sensitivity and robustness of optimal policies (MDP perturbation analysis); stability of optimal decision trees; the F010 grid-artefact review (REVIEW_F010_ADAPTIVE). Search the repo (F017, F018, REVIEW_F017) for any earlier "second domain" test. None was found on 2026-12-18 (grep for "second domain", "across domains", "F019").

**Cost.** Grid games at n ≤ 5, G ≤ 10 take seconds to minutes each, so a few hundred instances is about one hour of one process.

## Prior-art pass 1 (2026-12-18, from search abstracts only; the papers are not read yet)
* **Tolerances / stability regions in discrete optimisation** (e.g. arXiv 1309.4242): the largest cost change under which an optimal solution stays optimal. F017's margin certificate is this idea, applied to properties shared by all optima. So the *certificate* is classical. The open part is the empirical comparison of set-level and member-level stability across domains.
* **Sensitivity analysis of decision trees** (Kamiński, Jakubczyk and Szufel, CEJOR 26 (2018), PMC5767274): stability of the expected-value-optimal strategy under probability perturbations, and multiple optimal strategies as a nuisance. Closest in spirit to F017's "set" view. Read it in full before registering.
* **Rashomon sets of decision trees** (arXiv 2610.04385): sets of near-optimal trees used for robustness. They are near-optimal *predictive* trees, not optimal information-acquisition strategies, but the "set, not member" stance is shared. Cite it.
* **Exact optima jump at ties; tolerance restores continuity** (arXiv 2606.18830, LPs): this predicts the F017 member-level instability from tie-breaking alone. It supports W2, the forecast that the gap vanishes when ties are rare.
Consequence for registration: claim no novelty for the certificate or for "sets are more stable". The test is whether the *size* of the set-minus-member gap tracks the tie rate across two structurally different domains.

## Design flaw found before registration (advisor, 2026-12-18); redesign required
* Perturbing the weights moves the continuous thresholds off any fixed grid. The grid game would then create ties that are grid artefacts, which are exactly the contamination being measured.
* The sharper question, which prior-art pass 1 already points to: **is the set-minus-member gap explained entirely by the tie rate?** If it is, F017's effect is the classical discontinuity of exact optima at ties. So make the tie rate the independent variable and dial it within each domain.
* "Genuinely different domains": F010 and F015 are both sequential information acquisition. A cheap, exact and structurally different third domain is shortest paths with small integer weights. "Edges on every shortest path" against "one tie-broken shortest path" is directly comparable, and the weight range sets the tie rate.
* Next: rewrite the design around tie rate (F015 trees and shortest paths first; F010 only on grids containing the thresholds), write forecasts, stamp them, then run.
