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

## AutoKT (added 2026-12-19)
N. Zhang, Y. Ma, H. Zheng, C. Wu, Z. Cao, "Automating Combinatorial Optimization Knowledge Transfer with LLMs", [arXiv 2612.21047](https://arxiv.org/abs/2612.21047), 13 Dec 2026. A web-fetch agent read the abstract, §1, §3–5 through Table 3 (partly), and the Appendix D prompts verbatim. The middle of the HTML (about 40k–140k characters) it saw only as a model summary, so claims resting on that part are marked *(summary only)*.
- **What it does.** An LLM agent migrates algorithmic knowledge from a mature source solver to a target problem in three stages: local migration, global migration, validation. It is evaluated across same-domain, cross-domain and new-domain tiers.
- **Accumulating memory: yes.** §4.1 describes an *experience pool* that accumulates across completed transfers. Each record has three layers:
  - semantic: transformation type and invariants, used for retrieval;
  - code: reusable patterns and diffs;
  - debug: symptom, cause and fix.

  Records are retrieved for new target problems and written back after each migration. The paper frames this as one-to-many transfer, repeated within a domain. Whether the pool's value grows over a long sequence of *different* problems, and what the ablation (Fig. 6) shows, was not read verbatim.
- **Costs.** Table 3 reports development time and tokens for the coding-agent baselines. AutoKT's own row, 15–78 LLM calls per run and about 0.7–1.9M tokens, is *(summary only)*. No cumulative cost across repeated migrations is reported against baselines *(summary only)*.
- **Verification.** Feasibility comes from an LLM-written validator plus objective recomputation. Quality is measured as benchmark gaps (HGS-PyVRP, best-known JSSP/FJSP, BPPLIB, CPLEX for CPMP). No exact optimality certificates appear in the verbatim text.
- **Consequence for X8.** AutoKT already has an accumulating, structured memory reused across transfers. That is the core of X8's longitudinal idea, at the scale of LLM solver migration. X8 can differ only in:
  - (i) exact verification on every use, with all discovery, translation, execution and verification costs charged and accumulated;
  - (ii) the controlled relational vs no-link (L-norel) vs flat vs rewired comparison under blind design;
  - (iii) symbolic programs small enough to count.

  The full text should be read in full before any X8 write-up.
