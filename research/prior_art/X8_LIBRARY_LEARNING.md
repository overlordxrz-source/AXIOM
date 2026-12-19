# X8 prior art: library learning, algorithm selection, transfer (abstract-level checks, 2026-12-19)

|work|what it shows|bearing on X8|
|---|---|---|
|DreamCoder (Ellis et al., PLDI 2021)|wake-sleep library learning; abstractions from solved tasks help later search|X8's accumulating library is a simplified relative: no neural policy, whole-subterm abstraction|
|Stitch (Bowers et al., POPL 2023, arXiv 2211.16605)|corpus-guided top-down synthesis of abstractions; reported 3–4 orders of magnitude faster than the earlier deductive compressor, with comparable compression|the stronger way to extract abstractions; X8's "subterms used at least twice" is cruder|
|LILO (Grand et al., ICLR 2024, arXiv 2310.19791)|LLM-guided synthesis plus Stitch compression plus auto-documentation; solves more tasks than a language-guided DreamCoder in three domains|evidence that libraries help on *within-domain* task sets|
|SATzilla (Xu, Hutter, Hoos & Leyton-Brown, JAIR 32, 2008)|per-instance algorithm selection from empirical hardness models|the conventional structure-recognition baseline (R-feat in X8_ADDENDUM)|
|MDP homomorphisms (Ravindran & Barto); MASTER (Taylor, Kuhlmann & Stone 2008)|maps that carry optimal policies; autonomously learned inter-task maps|F028 prior art|

**What none of these isolate.** As far as the abstracts show, none compares a *relational* library (fragments plus
recorded composition relations) with an *equally large flat* library and a *rewired-relations* control, on held-out
families whose building blocks were designed blind, with every cost charged against specialist and generic-solver
baselines. That comparison is X8's only possible novelty. Not checked beyond abstracts; no novelty claim until it is.
