# Prior art: could a system find "search from both ends" by itself? (24 December 2026)
*Literature note, no experiment. Read level per source: **[P]** parts of the page text, through a fetch tool that summarises; **[A]** abstract only; **[S]** search listing or its summary only. Nothing was read in full, and no second reader has checked it. No novelty is claimed. "Mine" marks my own inference.*

> **Short answer.** In 26 searches, eight of them aimed at exactly this, I found **no published system that invented search from both ends as an explicit, general strategy**. That is "not found", not "does not exist". The parts have been found by machines separately: working backwards from a goal, joining partial paths, deriving inverses, and picking the best search algorithm from a language people wrote. In each case people supplied most of the rest.

## What was supplied by hand here
From [both.cpp](../../experiments/extend/both.cpp) and the [EXTEND1 reading](../../results/EXTEND/READING.md) (18.97 of 20 solved, against 16.62 for plain search and 17.33 with the self-made helper):
1. the target counts as a second starting point; 2. two inverse steps (undo φ from a reversed table, subtract a listed function); 3. the forward list doubles as an index on 12 answers; 4. an equality lookup joins the halves and rebuilds the whole expression; 5. backward steps are tried cheapest first, without repeats; 6. a budget split between the two sides.
In EXTEND1 the system can add words and re-weight which ones it tries first (learned from its solved tasks). It cannot change the procedure itself: direction, stored results, join.

## What published systems were given and what they found
|Work|Supplied by people|Found by the machine|Compute stated|Against blind search|
|---|---|---|---|---|
|**A. Search over a language of algorithms**| | | | |
|[Maes et al. 2012](https://arxiv.org/abs/1208.4692) [P]|Five building blocks (simulate, repeat, look ahead, step, select), constants, training games|The best of 3,155 listed algorithms. Significantly better than the known ones on two of three domains (91.24 against 90.63 points in Morpion), level on Sudoku|About 100 trials per candidate; CPU time not stated|**It is itself a full listing** of the space; a bandit only divides the trials. Not compared with dividing them evenly|
|[CLASS](https://gpbib.cs.ucl.ac.uk/gp-html/Fukunaga_2008_EC.html) [S], [MULTI-TAC](https://doi.org/10.1007/BF00143877) [S]|Parts of SAT heuristics; a library of generic algorithms|New combinations, on a par with hand-made ones|Not seen|Not seen|
|[Hyper-heuristics survey](https://eprints.nottingham.ac.uk/28281) [S]|Heuristics or their components|Selections and combinations|n/a|n/a|
|[AutoML-Zero](https://arxiv.org/abs/2003.03384) [P]|65 mathematical operations, a three-part program frame, tasks|A two-layer network trained by backpropagation, i.e. a known algorithm **refound from small parts**, on made data with chosen operations, which the authors say favoured known algorithms|Up to 10,000 processes, typically 5 days|**Yes.** 5× better than random search on the easiest task; on harder ones random search found nothing. The authors admit remaining bias in the space|
|[OOPS](https://arxiv.org/abs/cs/0207097) [P]|73 instructions, task order; some instructions change the search's own probabilities|A general Hanoi program, using a boost from its earlier 1ⁿ2ⁿ program|About 4 days on one PC, 9.4 × 10¹⁰ program beginnings|Without the earlier task it was run and got no further than 3 disks in a week; the factor of about 1,000 is calculated. The paper speaks of searching for search methods; what it shows is a shifted search order|
|[PowerPlay](https://arxiv.org/abs/1112.5309) [A]|Search over pairs (new task, changed solver)|A framework; experiments are in other papers|Not stated|Not stated|
|[EURISKO](https://users.cs.northwestern.edu/~mek802/papers/not-mine/Lenat_EURISKO.pdf) [S]|Heuristics, and a representation language in which small edits are meaningful|New heuristics, by the author's account|Not seen|Not seen. [Lenat and Brown](https://aaai.org/papers/00236-aaai83-059-why-am-and-eurisko-appear-to-work/) [S] put much of AM's success down to its representation|
|[KIDS planners](https://arxiv.org/abs/cs/9803101) [A]|A theory of planning plus control knowledge; semi-automatic|Derived planners that can beat classical refinement planners given the same control knowledge|Not stated|Not stated|
|**B. Language models as proposers**| | | | |
|[AlphaEvolve](https://arxiv.org/abs/2506.13131) [P], [FunSearch](https://www.nature.com/articles/s41586-023-06924-6) [S]|Scorer, starting program (FunSearch: a fixed frame with one function left open), a pretrained model|Improved programs, some of them search heuristics|"Thousands" of samples against "millions" for FunSearch, by AlphaEvolve's own table; up to about 100 compute-hours per evaluation|Removing evolution hurts AlphaEvolve (its own ablation); FunSearch was compared with a variant without a language model, numbers not seen. [Gideoni et al.](https://arxiv.org/abs/2602.16805) [P]: plain repeated sampling at $20 equals or beats one such system on 4 of 9 problems, and the search space matters more than the search. [Disputed](https://arxiv.org/abs/2609.25510) [S]|
|[Heuristics for planners](https://arxiv.org/abs/2503.18809) [S]|A fixed **forward** best-first search|Heuristic functions only|Not seen|Compared with hand-made heuristics|
|[STOP](https://arxiv.org/abs/2310.02304) [P]|A model, a first improver, a score|Proposes beam search, annealing, genetic search, bandits: mostly **textbook methods**. The authors note that some uses resemble work after the model's cutoff, and know of no earlier use of annealing for this purpose|5 runs with GPT-4; cost not stated|Only against simple improvers|
|**C. Working backwards that appeared through training**| | | | |
|[Brinkmann et al.](https://arxiv.org/abs/2402.11917) [P]|150,000 solved trees; edges as readable pairs; goal in the input|**Backward chaining from the goal**, one level per layer, plus merging of partial paths. Supported by interventions|1.2 million parameters|Not applicable|
|[Transformers struggle to search](https://arxiv.org/abs/2412.04703) [P]|Generated graphs, balanced by depth|Joins ever longer reachable sets. One model looks backward, a second mixes both directions; the authors call for more experiments|Small models, new data throughout|Not applicable. Training fails more often as graphs grow|
|[Gandhi et al. 2025](https://arxiv.org/abs/2503.01307) [P]|Examples of backward chaining written by another model|After RL on a number game it **rose** in Qwen on other tests (0.128 to 0.313) but was not seen on the game itself; in Llama it lasted under one priming and was **suppressed** under another|250 RL steps|Not applicable|
|[Stream of Search](https://arxiv.org/abs/2404.03683) [P]|500,000 traces of 12 forward searches|"Some evidence" of new strategies; no backward search mentioned|Not stated|Solves about 4% of problems that none of the 12 solves|
|**D. Two-ended search and inverses**| | | | |
|[FlashMeta](https://www.microsoft.com/en-us/research/publication/flashmeta-a-framework-for-inductive-program-synthesis/) [S], [Duet](https://doi.org/10.1145/3434335) [A], [forward/backward analysis](https://arxiv.org/abs/2304.10768) [A]|The two-way strategy; in FlashMeta also the inverse of each operation|Programs|Not seen|Duet and the third report clear gains over earlier synthesizers|
|[Alford et al.](https://arxiv.org/abs/2110.11536) [P]|The two-way strategy; the inverses too (mine, the paper does not say how they were made)|Which step to take|No total|24 Game, depth 4: 85.3% against 67.0% forward only. **No gain** on the ARC symmetry tasks. No blind baseline|
|[Tjhia thesis](https://era.library.ualberta.ca/items/37487c6a-755b-4ce7-b994-db70f9868aef) [S]|Two-ended search|Policies and heuristics, often easier to learn than for one-ended search|Not seen|Against one-ended search|
|[HyperTree proof search](https://arxiv.org/abs/2205.11491) [P]|Backward steps, i.e. the prover's tactics|Which tactic to try|1,360 A100-days for the main Lean result|Not seen|
|[PINS](https://www.microsoft.com/en-us/research/publication/path-based-inductive-synthesis-program-inversion/) [A]|The program and a **template** of its inverse|**Inverses** of 14 programs|1 second to 30 minutes each|Not stated|
|[SING](https://arxiv.org/abs/2306.04019) [P]|A rule that turns any planning action into its reverse|Reverse steps by mechanical derivation; then a learned heuristic|30 minutes per instance, one core|The better backward method depends on the domain|
|[Forward-backward RL](https://arxiv.org/abs/1803.10227) [S]|The idea of going backwards from the goal|A **learned** backward step|Not seen|Not seen|
|[Automatic attacks on AES](https://eprint.iacr.org/2012/069) [S], [later MILP work](https://eprint.iacr.org/2021/427) [S]|The meet-in-the-middle template (mine, from the listings)|**Concrete meet-in-the-middle attacks**, some better than the known ones|Not seen|Not seen|

**Library learning together with two-ended search:** Alford et al. ran the two separately and name the combination as future work. They suggest that inverses of learned words could be a synthesis problem of their own. I found no later paper that closes this loop, from one search. DreamCoder and other library learners are in [the X9 note](X9_HIGHER_ORDER_LIBRARIES.md).

## Evidence for and against "a system found it itself"
- **For, in part.** Small networks learned backward chaining and joining partial paths from solved examples alone. Goal regression can therefore emerge without being named. But (mine) an edge given as a pair can be read from either end, so the inverse was free; in a tree each node has one parent, so going backward needs no choices at all; and all-to-all comparison is built into the network. It is also a circuit for one task, not a strategy that can be moved elsewhere.
- **Against an easy yes.** The RL result goes both ways, up in one model and down in another. Those models were pretrained or primed, so (mine) this is strengthening or weakening a known habit, not discovery. In every two-ended synthesizer above, the strategy came from the authors.
- **Language models cannot settle it.** They have read about bidirectional search. [Zhao et al. 2026](https://arxiv.org/abs/2604.05716) [P] made models forget 20 known algorithms and asked for them again: without hints, 9 of 20 were never recovered by any of three models. The authors say forgetting is incomplete, so this is roughly an upper bound. Bidirectional search was not among the 20.

## The least that must be supplied (my synthesis, not a published result)
1. **The goal as data** the solver can start from, not only a yes/no test.
2. **A backward step, or the means to get one:** a finite step table that can be reversed, a rule as in SING, or examples to learn from. With one-way steps and a yes/no test there is nothing to search backwards.
3. **Memory and an equality test,** so that two partial results can be recognised as the same.
4. **The solver as an editable program** in a language with general variables for stored collections (any number, none called a frontier) and a choice of which to grow. EXTEND1 lacks this.
5. **An outer score that charges all work,** on tasks deep enough that about 2·b^(d/2) against b^d shows (b = choices per step, d = depth).
6. **An outer search** that proposes and tests changed solvers.

What need *not* be supplied: the idea "start from the goal as well", the join, the split of effort. Those three are what a test can credit to the machine.

## Which published test comes closest
- **In form: Maes et al.** An explicit language of search algorithms, scored on training problems, tested on others. This is the one that matters for the question, because the result is a strategy one can read and move. Its gaps: large ready-made blocks, no backward search, and the method is a full listing with clever sharing of trials, so it shows selection rather than invention. AutoML-Zero adds small parts and a random-search control.
- **In outcome: Brinkmann et al.** for goal regression. The AES tools do find meet-in-the-middle attacks, but inside a template made for them.

## An honest small test would have to control
1. **Can it be said at all?** A hand-written two-ended solver in the same language must run and win. Otherwise a miss means nothing.
2. **Blind enumeration first.** List all strategies by length and running time (Levin search, the method OOPS builds on) and report at which rank and total cost the first two-ended one appears. If that is cheap, the language made the discovery, not the learner. Credit the learner only for a saving over this, at equal total work. *Count this on paper before building anything.*
3. **Three inverse arms:** supplied; derivable from a finite step table; absent. Only the second tests more than recombination. In the third, any "success" exposes a leak.
4. **No ready-made join.** No block may mean "meet" or "two frontiers". Remove equality lookup as an ablation. State openly that the designer of the language knew the answer.
5. **Worlds where it should lose:** where forward search wins (strong backward branching, many goal states, shallow tasks) and where *backward only* wins. A good learner switches. Without the second kind, a pass may be plain goal regression.
6. **Judge by behaviour, fixed beforehand:** work starts from the goal, both sides grow, cost grows like the square root on new depths and new worlds. Not by how the code looks.
7. **Charge everything:** outer search, failed candidates, building inverses, lookups, memory.
8. **No language model in the main arm.** Renaming does not remove what it knows. A model arm can be run beside it, but shows recall or application, not discovery.

**What a pass would mean:** "found this strategy in a language that could express it, for less than blind listing". It would not mean that the system invents search strategies in general.

## Not checked
FunSearch's own paper (server error, browser check) and the AES papers (access refused); full texts of everything marked [A] or [S]; compute where it says "not seen". The listing for Zhao et al. says 10 algorithms, the page text 20; I used the page. Older planning work on choosing a direction was searched only once.
