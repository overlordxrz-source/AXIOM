# Counterexample audit 001 (AXIOM-001)

Each entry: the obstruction, what it kills, what survives. Citation status follows
`research/literature/prior_art_matrix.md`; results marked [textbook] are standard and are stated without a
verified bibliographic record in this repo yet.

**1. P vs NP.** If a uniform, polynomial-time φ made an NP-complete class polynomial, composing φ, the solver and
ψ would prove P = NP. *Kills:* H1-S read as "every problem has a cheap representation found by a uniform
mechanism". *Survives:* H1-R2 on distributions D where instances have exploitable hidden structure (which is the
typical case for real and synthetic benchmarks, and the very thing that makes D non-uniform). Note also: P = NP
would not give universal solvability (item 2), and a polynomial with a large exponent need not be practical.

**2. Undecidability (halting problem, Rice's theorem) [textbook].** No route decides a non-trivial semantic
property of programs on all inputs. *Kills:* any unrestricted "every well-specified problem" claim. *Survives:*
claims restricted to decidable classes, or to semi-decision with verification.

**3. No Free Lunch (Wolpert & Macready 1997; bibliographic record UNVERIFIED).** Averaged uniformly over all
objective functions, all black-box search algorithms perform equally. *Kills:* any distribution-free claim that one
representation or one meta-procedure is better on average. *Survives:* claims relative to a structured D.
*Consequence for AXIOM:* the universe is structured by construction, so any H1-R2 success is **conditional on that
structure**. This is the strongest standing counterargument to over-reading AXIOM results.

**4. Algorithmic information theory [textbook].** Kolmogorov complexity K(x) is uncomputable, so the
shortest-description (MDL-optimal) representation is uncomputable in general. *Kills:* "find the optimal
representation" as a computable procedure. *Survives:* resource-bounded and library-restricted versions
(choose the best of a finite R; two-part MDL with a fixed model class).

**5. Blum speedup (Blum 1967; record UNVERIFIED).** There are computable functions such that every program for them
can be sped up (essentially by any computable factor) on almost all inputs; such functions have **no fastest
program**. *Kills:* "the optimal trajectory exists" as a general claim (trajectory- and meta-optimality can be
undefined). *Survives:* optimality relative to a finite route set R, which always has a minimum.

**6. Levin search and Hutter's M (Levin 1973, record partly verified; Hutter 2002, verified).** Universal search is
optimal for inversion problems up to a multiplicative constant that is exponential in the length of the optimal
program; Hutter's M is within factor 5 of the fastest provably-correct program plus lower-order terms. *Shows:* a
formal universal-optimality result **already exists**. *Kills:* any novelty claim for "a universally optimal
procedure exists" in that sense. *Survives (and is AXIOM's actual question):* whether the constants can be made
practical on structured D by learning — i.e. H1-R2 and H3.
*REVISED 2026-12-14 (PI qualification):* "a formal universal-optimality result already exists" must be read
narrowly: the result is asymptotic, relative to programs provably correct in a fixed formal system, up to a
factor 5 plus instance-independent constants. It does not establish unrestricted or practical universal optimality.

**7. Computational lower bounds [textbook].** Comparison sorting needs Ω(n log n) comparisons. A re-representation
(radix sort) beats it only by **changing the information-access model** (reading digits). *Kills:* comparing routes
that use different access models as if they were the same. *Rule adopted:* every route comparison states its
access model; a route that reads more of the input than the direct solver is allowed to read is not a fair speedup.

**8. Cost of discovering the representation.** Recognising that two encodings share a structure is at least graph
isomorphism (quasipolynomial, Babai 2015, verified) and, for "contains a known structure as a part", subgraph
isomorphism (NP-complete [textbook]). *Kills:* treating structure recognition as free. *Rule adopted:* C_recognise
is always charged; E001 measures it.

**9. Multi-objective, nonexistent and nonunique optima.** With several objectives there is a Pareto set, not one
optimum; inf over x > 0 of 1/x is not attained; many problems have many optimal solutions. *Rule adopted:*
optimality claims name a scalarisation or report the Pareto set; verifiers accept **any** optimal solution
(tested in AXIOM-002 for ties).

**10. Partial observability and sequential decisions (Papadimitriou & Tsitsiklis 1987; record UNVERIFIED).**
Finite-horizon POMDP planning is PSPACE-complete in general [as recalled; to be checked against the paper].
*Kills:* extending H1 results from fully specified search problems to sequential decision-making without new evidence.

**11. Stochastic and adversarial environments [textbook].** Against an adaptive adversary no deterministic route is
best; optimal play is minimax over randomised strategies. *Kills:* a single "optimal trajectory" in adversarial
settings. *Survives:* minimax-optimal or regret-bounded formulations.

**12. Limits of computable universal prediction [textbook].** Solomonoff induction is incomputable, and for any
computable predictor a diagonal sequence exists on which it errs at every step. *Kills:* a computable predictor that
is universally best. *Survives:* predictors that are best on a stated D.

**13. Entropy is not truth.** A model can have near-zero predictive entropy and be wrong on every item (a
deterministic wrong lookup table). Information-theoretic quantities in AXIOM are therefore always reported with an
external verifier's correctness, never instead of it.

**14. Translation can cost more than solving.** Constructed in E001: deciding k-step reachability by BFS is
O(n + m); encoding the same question as SAT is Θ(k(n + m)) clauses before any search. A blind system that always
translates pays this. This is the designed negative control.

## Net position after the audit

- H1-S: false or empty under every precise reading tried (items 1, 2, 4, 5).
- The interesting, still-open H1 question is quantitative and distribution-relative: H1-R2.
- Prior art (item 6) means AXIOM can contribute measurements and learned mechanisms on structured D, not a new
  existence theorem of universal optimality.

## Addendum 2026-12-14 (after E001)

**15. Worst-case separation ≠ advantage on a distribution.** The registered E001 positive control assumed that the
polynomial 2-SAT algorithm (SCC) would beat a generic DPLL. It did not, on any size of random 2-CNF tested: DPLL's
unit propagation is an implicit traversal of the same implication graph, and it stops at the first contradiction
instead of building the whole graph. A translation's value is relative to the strongest structure the direct solver
already exploits, and to the instance distribution. This is a concrete instance of item 3 (distribution dependence).
*Revised after REVIEW_001 / E001-r2: under complete op accounting the direction on random satisfiable 2-SAT is not robust (0.8–1.24×), while on
unsatisfiable 2-SAT (α = 1.5) DPLL is robustly cheaper (REVIEW_001b). The point stands in its weaker form: there is no large gap, because the direct solver already exploits
the structure.*
