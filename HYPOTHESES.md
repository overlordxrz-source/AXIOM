# AXIOM hypotheses: strong, restricted and falsifiable forms

Definitions used below (problem class Π, route r = (φ, S, ψ), cost C_total, distribution D) are in
`RESEARCH_CHARTER.md`. Each hypothesis has its own ledger in `research/evidence/`.

---

## H1 — Universal Optimality Hypothesis (UOH), today: the Vagalinski Conjecture

> **Owner's words, 2026-12-25** ([message](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md)): "VC is the idea that any problem or question you might have in the universe has an optimal N number, the most optimal and efficient ways to find an answer. Any problem, any question." And: "the other things like HRLR, FO 10 is just different manifestations or representations of it in different systems". Earlier halves of the same idea: "one or more optimal trajectories" (founding brief), shared structures "governing optimal transformations" across unrelated domains (17 December).

**Two propositions, tested apart** (the owner passed this wish on, [25 December](research/directives/2026-12-25_YES_TO_OEIS_AND_CLOSING.md); the owner's own words above and below stay as they are):
- **VC-1, best ways exist:** any question has some number N of best ways to an answer.
- **VC-2, shared structure decides:** which ways are best is decided by structure that problems from unrelated fields share. Astra would keep this as a related hypothesis unless the owner means it as part of VC; the owner's messages of 17 and 19 December say it, so it stays under VC. Neither is needed for the other: VC-1 can hold with no shared structure at all, and shared structure can help without any best way existing.

**What the first half says once it is made exact (added 2026-12-25, corrected the same day after [review](research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md), part 2; simple arguments, nothing new).**
- *One single question.* Let a route be a finite list of fully specified steps, let finitely many different steps exist, and let the bill be one number that adds up over the steps, each step costing at least some fixed amount. Then only finitely many routes cost less than any given sum. So **for every single question that has a valid route, a cheapest route exists and N is a whole number of at least 1.** ~~Here the owner's first sentence is simply true.~~ It is true under these conditions. *The exact condition (added after Astra's objection of 25 December, [note with proof](research/foundations/H1/ATTAINED_OPTIMUM.md), [reviewed](research/reviews/REVIEW_ATTAINED_OPTIMUM.md)):* every question that has a valid route has a cheapest one exactly when the prices hold no endless descent; it has finitely many exactly when, besides, no step is free and no price is shared by infinitely many steps. A floor above 0 alone is **not** enough (bills 1 + 1/n); a message to the owner had said so, wrongly. So N = 0 can mean two things: no valid route, or valid routes without a cheapest.
- *Where the conditions fail, N can be infinite, or there is no best way at all:* steps with a free number ("press button k" at price 1 + 1/k), plans that roll dice and are judged by their mean price, a bill that takes the largest step instead of the sum, steps that read real numbers. F010 is of the last kind: there, uncountably many readers can be equally good (the reviewer's argument, checked by nobody else).
- *N belongs to three things together:* the question, the price list, and a rule for when two routes count as the same. Own small case: 8 cheapest strategies that are one idea written in eight ways, so N is 8 or 1 ([SMALLEST_SUFFICIENT_STRUCTURE](research/assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md)).
- *No valid route:* N = 0. So for a question without a right answer, and, where only a proof counts, for one that the axioms do not settle.
- *When is it empty?* If a bare right answer counts, the cheapest route is to say the stored answer. Two ways out: put finding, translating and checking on the bill, or ask for a proof with the answer. ~~Only the first way was named here.~~ Then the cheapest route is the shortest proof, which is far from empty.
- *A whole family of questions.* Some families have no best method (Blum speedup, below) if "best" means best on all large inputs with the length of the method not charged. ~~So "any problem" is false, taken literally, for families.~~ Charge the length of the method and its mean price over a stated mix, and a cheapest one exists again.
- *What is open, in both halves.* First: which families have a best method, how low the least bill is, how many really different ideas reach it, and whether it can be found (to exist is not to be found). Second: whether something shared by unrelated problems decides it. ~~What can be a discovery is therefore the second half.~~

**H1-F · foundations (added 2026-12-15).** Which invariants preserve optimal actions across
domains, and can the correspondence be discovered cheaply? Compare the answer, the path,
the policy and its discoverer separately. See [the parallel theory track](research/foundations/H1/README.md)
for finite theorems and open questions. H1-S below stays closed as stated.

**Strong form (H1-S).** For every sufficiently specified problem there is a representation in which its optimal
solution is cheap to reach, and a general mechanism finds that representation.

*Status: false as stated; kept only as motivation.*
- For undecidable classes (halting) no representation and no mechanism yields correct answers on all instances.
- If "cheap" means polynomial and φ must itself be polynomial-time and uniform, H1-S for an NP-complete class implies
  P = NP (φ then S then ψ is a polynomial algorithm). So H1-S is at least as strong as P = NP, and P = NP would not
  rescue the undecidable cases.
- If φ may depend on the instance without limit, H1-S is trivially true (φ maps p to its answer) and empty.
- Existence of a *fastest* program can fail (Blum speedup), so "the optimal trajectory" need not exist.
- Hutter's algorithm M (arXiv:cs/0206022, verified) runs within a factor 5 of the fastest program that is provably
  correct, plus lower-order terms (abstract, verified). It is a genuine universal-optimality theorem. Our reading,
  tagged ASSUMED until the paper body is checked: the hidden additive constants (from proof enumeration) are so large
  that the theorem says nothing about practical cost. This is the strongest *proved* relative of H1.
  **REVISED 2026-12-14 (PI qualification, recorded on the owner's instruction):** "genuine universal-optimality
  theorem" overstates it. Hutter's result is an *asymptotic* optimality statement under *restricted formal
  assumptions*: it compares M only with programs whose correctness (and time bound) is provable in a fixed formal
  system, holds up to a multiplicative factor 5 plus additive constants that do not depend on the instance size,
  and concerns well-defined problems given by a formal specification. It does **not** establish unrestricted or
  practical universal optimality. The size of the constants remains tagged ASSUMED (paper body not read).

**Restricted form H1-R1 (existence of beneficial routes).** There exist problem classes Π, Π′ and a valid route
whose total cost is asymptotically lower than the best known direct algorithm on Π *in the same information-access
model*.
*Status: textbook-true for specific pairs in the **worst case** (e.g. 2-SAT is in P via strongly connected
components, Aspvall–Plass–Tarjan 1979; bibliographic record UNVERIFIED). Not a research claim.*
~~Used as a positive control.~~ **WITHDRAWN 2026-12-14 (E001):** 2-SAT → SCC is not a positive control for the
direct solver used. On random 2-CNF, DPLL with unit propagation already follows implication edges and stopped after
fewer ops than the translated route at every size up to n = 4096 (A1/A0 ≈ 1.45 SAT, ≈ 2.0 UNSAT). Lesson recorded
in the H1 ledger: a translation's value is relative to what the direct solver already exploits implicitly. The
replacement positive control is E001b (CNF → GF(2) on Tseitin parity formulas).
**REVISED 2026-12-14 (REVIEW_001, E001-r2):** the ratios quoted above came from incomplete per-op accounting. Under
complete accounting, random 2-SAT at α = 1.0 has no robust direction (0.8–1.24×), and at α = 1.5 (UNSAT) DPLL is
robustly cheaper (1.06–2.0×; REVIEW_001b). The withdrawal stands, because
a positive control needs a large, robust saving. E001b provides one: unsatisfiable Tseitin formulas, reviewed.

**Restricted form H1-R2 (blind route selection pays for itself).** Fix a finite route library R, a distribution D
over instances whose hidden structures come from a finite set and whose surface encodings are randomised, and a
horizon N. There is a fixed procedure M that, without access to the hidden structure, chooses or tries routes, and
whose expected total cost (recognition + failed attempts + validity checks + solve + decode + verify + discovery/N) is

    (a) ≤ (1 + ε) · E_D[min_{r∈R} C_total(p; r)]        (near-oracle)
    (b) < E_D[C_direct(p)] on a stated, non-trivial stratum of D (net saving)

with correctness equal to the direct solver's.

**Falsification criteria for H1-R2 (within a given universe).**
- FALSIFIED WITHIN SCOPE if, in a library containing a route that the oracle arm shows to be beneficial (positive
  control passes), every blind procedure tried has amortised total cost ≥ direct cost on every size stratum, with
  95% confidence intervals excluding a saving.
- CONTRADICTED if blind route selection has lower correctness than direct solving (invalid mappings slip through
  verification).
- The trivial rescue "add more routes to R" is not allowed after seeing test results.

**What H1-R2 does not establish even if supported:** universal optimality, anything about classes outside D, or
anything about routes not in R. Beating a limited library is not universal optimality.

**Restricted form H1-R3 (compositional representation). Proposed by the PI, 2026-12-14; untested.** The cheapest
valid way to solve an instance may be a *composition* of several representations rather than one: keep the
structural mappings that hold on part of the instance, send the incompatible remainder through another mechanism,
and reconcile the outputs exactly. Stated against a fixed library R of complete routes and a fixed library R⁺ ⊇ R
that also contains partial (decompose → translate part → solve parts → reconcile) routes:

    there is a stratum S of D (instances with partial structure, e.g. controlled corruption of a structured
    instance) on which a blind procedure over R⁺ has expected total cost < the best blind procedure over R,
    with correctness equal to the direct solver's, all decomposition/communication/reconciliation costs charged.

A second clause asks whether a learned procedure can decide, without being given the structural class, when to
*retain*, *partially apply*, *combine* or *abandon* a representation; and, longer term, whether that decision rule
transfers to unrelated problem families.

*Falsification criteria (within a universe).* FALSIFIED WITHIN SCOPE if, at every preregistered corruption level,
the best partial/hybrid route costs ≥ min(direct, complete translation with fallback) with 95% CIs excluding a
saving; CONTRADICTED if any partial route gives a wrong answer that passes its own verification (e.g. an incomplete
XOR group promoted to an XOR equation). Test: E003 (preregistered after E002).

*No novelty claim.* Hybrid SAT–XOR solving already exists (CryptoMiniSat runs Gauss–Jordan elimination inside
CDCL; prior-art matrix), as do algorithm portfolios and hybrid solvers. A positive result on SAT–XOR would be a
reproduction. The research target is the *general* mechanism: discovering and composing useful representations
without hand-written recognisers, and its transfer across families.

---

## H2 — Structural Intelligence Hypothesis (SIH)

**Strong form (H2-S).** Intelligence, in brains and machines, *is* the discovery and reuse of structural invariants
across domains, with connections grown and pruned to minimise the cost of correct reasoning; biological pruning
implements the same principle as H1.
*Status: not testable as a whole. The biological clause is outside what artificial experiments can establish and
is recorded only as a hypothesis for neuroscience. "Intelligence is X" is partly a definition; its empirical content
is stated in H2-R below.*

**Restricted form H2-R (computational).** On a training distribution of several domains that share hidden
structures, a topology-adaptation rule that scores connections and modules by **estimated transfer utility**
(utility on held-out *meta-validation* tasks, never on test tasks), and that grows, prunes and reuses modules
accordingly, yields higher out-of-distribution structural generalisation than:
B0 dense (same and larger capacity), B1 magnitude pruning, B2 random prune/regrow, B3 dynamic sparse training
(SET/RigL-style) — at matched parameter, training-compute and tuning budgets, and across a sweep of budgets.

**Mechanism clause H2-M.** Ablating the modules the rule marks as reusable hurts transfer more than ablating
random modules of equal size.

**Falsification criteria.**
- CONTRADICTED if the B5 – best(B0..B3) gap on unseen-encoding accuracy is ≤ 0 with a 95% CI excluding the
  preregistered minimum effect, over ≥ 5 seeds, at ≥ 3 budget points.
- H2-M FALSIFIED WITHIN SCOPE if targeted and random ablations are indistinguishable.
- Any gain that disappears when the baseline gets the same extra compute is attributed to compute, not structure.

---

## H3 — Hierarchical Relational Latent Reasoning (HRLR)

> **Owner's direction, 2026-12-17 (lightly reworded; [the owner's words](research/directives/2026-12-14_to_18_OWNER_MESSAGES.md), 20:49).** HRLR is not a replacement for conventional mathematics. Investigate it as an adaptive, higher-order relational architecture that connects and composes existing knowledge, mathematical tools and learned mechanisms across domains. Prioritise autonomous structural discovery over beating specialised solvers at their own tasks.
>
> *How we apply it.* Exact solvers are tools the system may call and reference points for what is possible; losing to one on its own task is not a failure of HRLR. The main measurements are what structure the system found without being told, how much of the gain from *being told* it recovers, and whether found structure is reused. Fair baselines, controls, full costs and kill rules stay. This sets a goal, it is not evidence for it.

> **Owner's direction, 2026-12-19 (representation, not only retrieval; [message](research/directives/2026-12-19_to_20_OWNER_MESSAGES.md), 06:12).** "Selective memory retrieval is only one component. Accumulated knowledge should also reshape the internal representation through which future problems are perceived. An intelligent system may solve an unfamiliar problem immediately because previous knowledge has changed how it represents that problem, even without explicitly retrieving the relevant memories. [...] For future experiments, distinguish improvements in searching existing representations from improvements in the representations themselves. Measure both, including acquisition costs, generalization and correctness. Ultimately, I want a system that learns how to see problems differently as a consequence of everything it has learned before."

**Two separate clauses (added 2026-12-19; a testable reading of that direction, not evidence for it).**
- **H3-Search.** With the representation fixed, experience lowers the search needed on unfamiliar families. X8 tests a form of this.
- **H3-See.** With the solver fixed and **all stored memories removed**, a representation shaped by experience lowers the evidence or computation needed on unfamiliar families, and the gain grows with the number of *different* families experienced.
  - It must beat an untrained representation of the same shape, one trained on scrambled experience, one trained on equally much but undiverse experience, and the best hand-made representation available to a practitioner.
  - **Status 2026-12-20, later (X14, reviewed).** Without any reference surface, correspondence practice helps between two unfamiliar surfaces: matching +13.1 points (plain distance), rule transfer +7.1, of which most belongs to rules near practised ones (+2.8 on clearly different rules, exploratory). Along a chain of *familiar, fixed* surfaces relations compose and follow a change of the middle link. Not shown: changed item populations. Not tested: composition across unfamiliar surfaces, a second problem type, gains that grow with experience. [X14](results/X14/READING.md).
  - **Status 2026-12-20 (X11, X12, both reviewed).** X11: more kinds of surface (1 to 12) gave no useful gain, within a 1-point margin. X12: practice with *paired* surfaces did help translation of unfamiliar surfaces into a known frame (+10.8 points), but the gain mostly vanished for clearly different item populations, and it did not beat the best conventional method. Readings: [X11](results/X11/READING.md), [X12](results/X12/READING.md).
  - **Status 2026-12-19 (X10, reviewed): not supported for new kinds of surface.** One problem type, one small network, 8 kinds. No gain on unfamiliar surfaces in two sets of 6 seeds, although the same network gains 3 to 5 points once it has met those kinds. Transfer to unfamiliar rules on known surfaces: bar met, then missed in replication. [Reading](results/X10/READING.md). Not tested: many more kinds, other problem types.
  - Acquisition cost is charged, and exactness is reported apart from average accuracy.
- Either clause can hold without the other. X8's result bears on H3-Search only.

> **Owner's words, 2026-12-25** ([first](research/directives/2026-12-25_WHAT_HRLR_IS.md), [second](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md)): "hrlr is like a latent space but for topics, which is basically an llm architecture VC but for llms … it connects topics so data and structure"; "a higher dimensional latent space where like you connect different topics. You have access to all topics and you have all the details and how they function between each other. So you see the best relation and the best way to solve or come to an answer to a problem." H3 is about this space. "Later finds get cheaper" is a possible consequence, not H3.

**Note on scale.** The expression n^n(n^n) is read as "combinatorially large implicit capacity", not a tensor
shape. A dimension count shows why it must stay implicit: a dense order-n tensor of side n has n^n entries:
n = 8 gives 1.7 × 10⁷ floats (feasible), n = 16 gives 1.8 × 10¹⁹ (impossible). Factorised forms (sparse
hypergraphs, low-rank tensor products, role–filler binding) keep parameters polynomial while the set of
expressible relational structures grows combinatorially. HRLR is only ever built in factorised form.

**Strong form (H3-S).** Adding a large higher-order relational latent workspace with next-concept/next-structure/
next-transformation prediction to a language model yields qualitatively better reasoning, cross-domain transfer
and eventually self-improvement.
*Status: not testable at AXIOM's scale; motivates H3-R.*

*Note of 25 December ([review](research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md), S6):* H3-R below asks for new surfaces of the same made-up structures. That is not "different topics" in the owner's words above. The parts that match them are (a), (b) and (c) of the [assessment](research/assessments/hrlr/ASSESSMENT.md).

**Restricted form H3-R.** In small models (≤ 10 M parameters) on the AXIOM universe, a model with (i) an explicit
factorised relational workspace and (ii) a latent transformation-prediction objective achieves higher accuracy on
held-out surface encodings of seen structures, and on unseen compositions of seen operations, than compute- and
parameter-matched (a) transformer, (b) graph network, (c) recurrent latent-reasoning model.

**Mechanism clause H3-M.** Causal interventions on the workspace change outputs as predicted: swapping the
latent structures of two instances swaps their answers; replacing a correct mapping with an incorrect one degrades
accuracy; a parameter-matched dummy workspace gives no gain.

**Falsification criteria.**
- CONTRADICTED if the accuracy gap to the best matched baseline is ≤ 0 (95% CI) on held-out encodings.
- H3-M FALSIFIED WITHIN SCOPE if interventions on the workspace have no predicted effect while accuracy stays high
  (the answer is computed elsewhere).
- Representation collapse (latent prediction loss → 0 with constant latents) invalidates a run, not the hypothesis.

---

## Unifying proposition (U)

"Intelligence is the capacity to discover, compose and exploit structure-preserving transformations across problem
spaces while reorganising one's own architecture to minimise expected cost of correct solutions."

*Status: a proposed definition plus an empirical bet.* A definition cannot be false. Its empirical content is:
**(U-E)** across systems evaluated on the same held-out structural domains, a measure of route discovery
(H1-R2-style) and a measure of adaptive reorganisation (H2-R-style) jointly predict cost-per-correct-solution
better than parameter count or training compute alone. U-E is testable only after H1-R2, H2-R and H3-R each have
data. Support for any one of H1, H2, H3 does not support U.

## Independence

| if this happens | it does NOT imply |
|---|---|
| H1-S is false | anything about H1-R2, H2 or H3 |
| the Vagalinski Conjecture fails, in either half | that HRLR is useless: links between fields can help without any best way existing *(I had said the opposite to the owner on 25 December; withdrawn, Astra was right)* |
| H1-R2 supported | universal optimality; any claim about H2 or H3 |
| H1-R3 supported on SAT–XOR | novelty (it is known); transfer to other families |
| H3-R supported | H1 in any form; a theory of intelligence; anything about brains |
| H2-R supported in ANNs | anything about biological pruning |
