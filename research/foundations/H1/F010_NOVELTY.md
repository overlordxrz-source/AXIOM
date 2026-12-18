# F010 · Prior-art ledger (2026-12-16) — novelty still unconfirmed

Read through search and a fetch agent; proofs not checked by us. No priority claim follows from this note.

|Source|What it has|Relation to F010|
|---|---|---|
|DeVore, Howard, Micchelli 1989 (via citations)|Continuous nonlinear width; Borsuk–Ulam lower bounds|**F010's lower-bound method is standard.**|
|Katende, arXiv 2609.21523v2 (main sections read by agent; experiments and references by summary only)|Continuous k-number state stored before the task is revealed; exact frontier for families of **linear** tasks in the unit ball: σ_{k+1}, rank partitions|**Closest found.** Same timing and encoder class. No prices, regret, sorted inputs, decision trees or nonlinear task.|
|Qureshi, arXiv 2611.19345v2 (about 60% read)|Continuous summary of a history stored before a parameter change; exact counts, singular values|Same timing, linear targets. No regret or ordering.|
|Krieg–Novak–Ullrich 2412.06468; Ullrich 2610.33781 (abstracts)|Adaptive continuous measurements of vectors|No overlap on abstracts.|
|"Marc", arXiv 2612.20521 (search summary only)|Borsuk–Ulam bound for optimizer-state compression|Method overlap only.|

**Not novel:** "what must be stored before the question is known" as a problem; continuous encoders with Borsuk–Ulam bounds; exact values for linear tasks.

**Possibly original, still to be checked:** an exact worst-case value for every (n,k) in a **nonlinear, order-constrained** decision problem (regret of a scheduling choice), attained by overlapping neighbour sums plus a small share of the next price.

**Not searched:** Pandora's-box and search-ordering literature with compressed priors; sketching for ranking and scheduling; robust or minimax scheduling with partial information; widths of order simplices; parametric and online optimization with limited advice. Required before any paper claim.

## Second search, 2026-12-17 (search summaries only; nothing read in full)

|Area|Found|Relation|
|---|---|---|
|Message-space dimension: Hurwicz; Mount and Reiter 1974, 1977; Segal 2007; "Finite approximations of mechanisms whose message spaces are continua" (Hurwicz–Marschak line)|Least dimension of a *continuous* message sufficient to reach a goal, with a regularity condition against "smuggling" many numbers into one|**Closest classical ancestor of the question.** No approximate-loss value for ordered parameters surfaced. **Must be read before any paper.**|
|Urysohn / Alexandrov widths (e.g. 2009.04558, 1510.07221)|Smallest fibre size of continuous maps into k-dimensional complexes; exact for balls|F010 is a width with a task-specific fibre cost in place of diameter. Exact simplex values were not found.|
|Min–max regret scheduling with interval processing times (Pereira 2016; 1412.4273; 2402.19259)|One schedule minimising worst regret when costs lie in intervals|A fibre of F010 is such an uncertainty set, so the k=0 problem is a special case in spirit. No retained-message trade-off found.|
|Pandora's box and robust search (2512.21192; 2205.13114; survey)|Regret under unknown rewards or learned costs|No stored-message dimension found.|

**Read locally 2026-12-17 (keyword search plus selected passages, not cover to cover):**
* Segal 2007 (JET 136, 341–378): least continuous message dimension to *verify* a social choice; approximation appears as allowed waste with exact verification. The passages read contain no value for k numbers below the sufficient dimension.
* Marschak, *Organization Structure* (2006 handbook), §2.3: finite approximations of continuum mechanisms, citing Marschak 1987 and Hurwicz–Marschak 2003a,b, 2004. They minimise **worst-case error for a given budget of finitely many messages**. This is closest in spirit to V(n,k), but the budget is discrete messages and the goals are sums or allocations. No sorted parameters, ordering regret, or raw-versus-combined comparison in the passages read.

Still to do: obtain and read the Mount–Reiter and Hurwicz–Marschak approximation papers and the full texts above; ask a domain expert. Verdict unchanged: **unconfirmed, no contrary result found.**

## Third pass, 2026-12-17 (primary source, partly read)

* **Mount and Reiter 1974** (JET 8, 161–192; public scan, read pages 161–168: introduction and their own summary of results; the theorem sections were not read). They define the informational size of a *topological* message space and ask for the smallest message space with which a process can achieve a performance *exactly* (Pareto-satisfactory allocations). Results stated there: lower bounds on size for exact performance (Theorems 31, 35; Corollaries 32, 34, 36), under upper semicontinuity or privacy, for pure exchange economies; a footnote and an example after Lemma 10 address encoding many numbers into one. They describe the performance–size "efficiency frontier" as the goal and say their results "in this direction are only partial". **No quantitative loss for messages below the sufficient size, no ordered parameters, no regret** in the pages read. So this ancestor asks F010's kind of question at the threshold of exactness, not the value below it.
* **Hurwicz and Marschak 2002** (Minnesota DP 314; published as Economic Theory 21, 2003, 545–572 and 783–841): the open repository refused access (HTTP 403). From abstracts only: finitely many messages, worst-case distance error, comparisons of Walrasian and direct-revelation approximations, asymptotics in dimension. Not read.

Verdict unchanged: **novelty unconfirmed, no contrary result found.** Still needed: Mount–Reiter Sections II–III in full; the two 2003 Economic Theory papers; a domain expert.

## Fourth pass, 2026-12-17 (search listings and abstracts only)

|Source|Found|Relation|
|---|---|---|
|Hurwicz and Marschak, "Comparing finite mechanisms", *Economic Theory* 21(4), 783–841, 2003 (IDEAS/EconPapers abstract); companion "Finite allocation mechanisms: approximate Walrasian versus approximate Direct Revelation", ET 21(2), 545–572|Finite mechanisms compared by number of equilibrium messages; error = largest distance between continuum and approximating action; bounds on that error|Identified correctly (earlier passes used a working-paper title). Budget is a **count of discrete messages**, error is a distance; no ordered parameters, no regret, no k continuous numbers. Full text still not read.|
|Learning-augmented search with untrusted k-bit advice (arXiv 2312.17539); binary search with point or distributional predictions (2411.16030; NeurIPS 2024)|Consistency–robustness trade-offs for search given k bits or a prediction|Discrete advice and query counts; F010 stores k **real** numbers before the challenge and pays a weighted regret. Same spirit (advice before the query), different budget and cost.|
|Minimax-regret ordering of selection operators (arXiv 1507.08257)|Minimax-regret order is a sort by interval endpoints|k = 0 flavour only; no stored message.|

Verdict unchanged: **novelty unconfirmed; no contrary result found.** Still required before a paper: full texts of Hurwicz–Marschak 2003 and Mount–Reiter Sections II–III; the advice-complexity literature for *real-valued* advice; a domain expert.

## Fifth pass (2026-12-18): the adaptive-reader result
Searched for the closed form of the adaptive reader (1/A = 1/B + 8J_{K−3}, J = A000975) with generic terms only. Two standard web searches: "adaptive querying of sorted values worst-case regret message size …" and "Lichtenberg sequence A000975 optimal adaptive strategy query bound". Nothing matched. Nearest results, read from search abstracts only, not the papers: sorting under uncertainty with adaptive vs oblivious queries (arXiv 2012.09475, advice bits ⌊n/2⌋ and ⌈(n/3)·lg 3⌉), noisy adaptive computing (arXiv 2306.11951), threshold-query CDF estimation (arXiv 2301.05682), and A000975 surveys (Hinz, Fibonacci Quarterly 55; Stockmeyer, arXiv 1608.08245), which concern puzzles and recurrences, not query problems. **Verdict unchanged: novelty unconfirmed.** A search that finds nothing is not evidence of novelty. Next: read 2012.09475 in full (closest model: values known in intervals, adaptive queries) and the 2003 Hurwicz–Marschak paper.
