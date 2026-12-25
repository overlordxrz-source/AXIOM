# Prior work: the wipe test, finding an arrangement ("lifting"), and computation routes (25 December 2026)
*Literature note, no experiment, not reviewed. Read levels: **[T]** the relevant sections read (PDF turned into text locally, or a page through a fetch tool that summarises, marked "via reader"); **[A]** abstract only; **[S]** search excerpt only; **[E]** carried over from an earlier note of this repository, not re-read. "Mine" marks inference. "Not found" never means new.*

**Short answer.** Q1: the closest work (Hyperagents) already moves an improver to a new domain. With the improver **frozen**, the gain is large. When a fresh start is **also allowed to keep improving itself**, the transferred one ends only slightly higher, not significantly (0.640 against 0.610). Neither comparison charges the earlier runs. Q2: finding auxiliaries for divide-and-conquer is well studied, with working tools and known failures; a learner that from examples must find both the extra state and the arrangement is only partly covered. Q3: that training history picks the mechanism and changes length generalisation is published; a transfer test between two orders of computation at matched accuracy was not found.

**Kinds of statement here.** *Read* = as tagged. *Measured by me* = one small brute-force check in Q2 (16 of 22 loops). *Mine* = my inference. Nothing here is proved, and no published number was recomputed. Paper PDFs fetched for reading were turned into text in the scratch folder.

## Q1. Wipe test
The five levels asked about: (1) remembered solutions, (2) remembered operations, (3) search priorities, (4) the mechanism that builds methods, (5) carry-over to unfamiliar families.

|work|read|kept / erased|new domain?|measures cost of the *next find*?|learning charged?|levels separated|
|---|---|---|---|---|---|---|
|[Hyperagents](https://arxiv.org/pdf/2603.19461) (2026)|[T] transfer, metric, cost appendix|keeps the improver code, or the task-agent code, or both, or neither|yes: math grading, after paper review and robot rewards|yes in two forms: frozen improver, best gain in 50 tries (`imp@50`); and continued self-improvement for 200 tries|no (cost printed, not charged)|improver code against task-agent code; this is not a separation of levels 1 to 4|
|[DreamCoder](https://arxiv.org/pdf/2006.08381) (2020)|[T] ablation section|ablations *during* learning: no library, no neural guide, or solutions memorised whole|held-out tasks of the same domain|solve rate and time|no ("around a day" on 20 to 100 CPUs)|1 against 2 against 3; no wipe afterwards|
|[OOPS](https://arxiv.org/abs/cs/0207097)|[E]|keeps frozen programs and changed probabilities|next task in a sequence|yes, search time|partly (one bias-optimal budget, mine)|none erased|
|[Darwin Goedel Machine](https://arxiv.org/abs/2505.22954) (2025)|[S]|keeps the rewritten agent|other models and programming languages|task score|no|self-improvement and archive removed as ablations|
|[STOP](https://arxiv.org/abs/2310.02304), [Maes et al.](https://arxiv.org/abs/1208.4692), [AutoML-Zero](https://arxiv.org/abs/2003.03384)|[E]|keeps the found search strategy or algorithm|other tasks|task score|no, or reported only|the product *is* a search procedure|
|Learned optimisers ([VeLO, Celo](https://arxiv.org/html/2501.12670v1))|[S]|keeps the update rule; each new task starts from fresh weights (by construction)|yes|training curve of the new task|cost reported (VeLO: thousands of accelerator months)|1 erased by construction; 3 and 4 not separated|
|[DiscoRL](https://google-deepmind.github.io/disco_rl) (Nature 2025)|[S]|keeps a learned learning rule; agents start fresh|yes: unseen benchmarks|new agent's score|not against the saving (mine)|as above|
|[Meta-TTL](https://arxiv.org/abs/2604.00830) (2026)|[A]|keeps a learned self-improvement policy|out-of-distribution tasks|score|not stated|not stated|
|[Warmstarted algorithm configuration](https://arxiv.org/pdf/1709.04636) (tuning a solver's settings, reusing earlier tuning runs; [ParamILS](https://arxiv.org/pdf/1401.3492))|[S]|keeps earlier run data and tuned settings|new instance sets|time to a good setting (speed-ups up to 165 times claimed)|not found in what I saw|3 only (settings)|
|[Forgetting to learn logic programs](https://arxiv.org/pdf/1911.06643)|[S]|removes stored programs from the background knowledge|later tasks|learning performance|not found|2 (forgetting helps); no finder erased or kept separately|
|[Minton's utility problem](https://link.springer.com/content/pdf/10.1007/BF00114164.pdf) (learned search-control rules)|[S]|keeps rules|within domain|yes|**yes in part**: matching cost set against saving|3 only|

**What the closest did.** Hyperagents takes a self-modifying agent improved on two domains, then in a third freezes the transferred improver and counts how good a task agent it can make. Median `imp@50` over 5 runs (their table, read): neither part 0.000, task agent only 0.100, improver only 0.620, both 0.630. So resetting the task-agent code while keeping the improver code is **already published**.
**The fairer comparison (their Figure 4, read).** In the new domain both arms keep improving themselves for 200 iterations. Transferred start: 0.640 (interval 0.550 to 0.720). Fresh start: 0.610 (0.510 to 0.680). The authors state the difference is **not statistically significant**; they also say the transferred start progresses faster (their curve; I did not measure it). This is "carried finder against fresh finder, both free to learn", close to the owner's question, and it is weak evidence for a lasting gain.
**What it did not do.** (a) Charge the donor runs: about 83.6 million tokens for 100 iterations (their estimate for one set of domains), and donors were picked afterwards by how good their descendants were. (b) Give the fresh start that same bill (Figure 4 gives both arms the same 200 iterations in the new domain only), or a short hand-written hint. (c) One target domain only. (d) The large frozen-improver gain is from a floor of zero; the transferred equipment they describe is memory and performance tracking, which may be ordinary good tooling that a person could write (mine). (e) The transfer is described as a chain of code changes; the agents build a memory file, and I did not find a statement whether its contents travel too; if they do, level 1 or 2 knowledge can leak into "improver only" (mine). (f) The names and shape of the new world are not controlled.

**DreamCoder's ablations are not a wipe**: parts are switched off while learning, not erased afterwards. They do show library and guide both matter, and they include the memorise-whole-solutions baseline.

**Rivals this forces.** (i) Four-way transfer: nothing / operations only / search procedure only / both. (ii) Fresh start with the donor's full bill. (iii) Fresh start plus a short human-written hint or a standard logging-and-memory kit. (iv) Stored solutions whole (DreamCoder's Memorize) and stored finds with editing (already in our record). (v) Stored rules priced at their matching cost. (vi) A learned-optimiser style arm: trained procedure against a well-tuned fixed one at equal total compute. (vi-b) Ordinary algorithm configuration: tune the settings of a fixed method with the same total bill, warm-started from the old problems. (vii) Blind enumeration of procedures, with rank of the first good one (our earlier note).

**Not found in this search** (not "new"): a wipe after learning that separates all of levels 1 to 4 in one system; a pay-back count (cost of acquiring the better finder divided by saving per later find) for a self-improving system; a control world without shared structure in which the gain must vanish.

## Q2. Finding an arrangement
Words used here. *Homomorphism*: a summary of a list that can be computed from the summaries of its two halves; the step that combines them is the *join*. *Lifting*: adding extra values (*auxiliaries*) to the loop's state until a join exists. A join is what allows a balanced tree of depth about log2 n instead of n steps in a row.

**[T] Farzan and Nicolet, PLDI 2017** ([arXiv 1701.08345](https://arxiv.org/pdf/1701.08345)). Input: an ordinary sequential loop. The tool synthesises the join by solver search inside a template built from the loop body, and finds auxiliaries by unfolding the loop and rewriting with algebra rules. Table 1 has 22 loops. Not done: nothing is learned from one loop to the next; the split (cut the list in two), the template and the rewrite rules are supplied by people; one auxiliary of `max-block-1` was missed.

**[T, partly] Farzan and Nicolet, PLDI 2019** ([arXiv 1904.01031](https://arxiv.org/pdf/1904.01031)). Same for nested loops, 27 programs (evaluation section and table read). One (`bp`, the two-dimensional bracket check) was shown not parallelisable as summarised and one (`LCS`, longest common subsequence) failed. Auxiliaries that depend on a condition were out of reach of the heuristics. Again no learning across programs.

### The loop list
Table 1 of the 2017 paper prints, per loop, whether auxiliaries were needed and how many. It does **not** name them. The names below are **mine**, mostly checked by brute force on all short words (program in the scratch folder, not in the repository): with the listed values, the two halves' states always determine the whole's state; without them they do not (negative control, held for every loop that needs any); dropping any single listed value breaks it too (up to the lengths tried, 3 to 6; small alphabets; not a proof; base-3 stand-ins for `poly` and `atoi`).

*Checked by me: 16 of the 22 (not min, max, average, hamming, mts-p, mps-p). `dropwhile` and `line-sight` were checked under my own definitions, which may differ from the paper's programs. A failure without the auxiliary is a real counterexample for the function as I defined it; success with it holds only up to the tested lengths.*

|loop|what it computes (my words)|paper: aux needed, count|values to carry besides the answer (mine)|
|---|---|---|---|
|sum, min, max, length|the obvious|no|none|
|average|mean|no|sum and count (both already in the loop)|
|hamming|positions where two strings differ|no|none|
|2nd-min|second smallest|no|minimum (already in the loop)|
|mps|best prefix sum|yes, "–"|total sum (the usual loop already has it)|
|mts|best suffix sum|yes, 1|total sum|
|mss|best segment sum|yes, 2|best prefix, total (best suffix already in loop)|
|mts-p, mps-p|as above with the position|yes, 1 / "–"|total, length or position (not checked)|
|poly|polynomial at a point|no (power already in loop)|length, as the power of the point|
|is-sorted|is the list non-decreasing|yes, 1|first element (last already in loop)|
|atoi|digits to number|yes, 1|10 to the power of length|
|dropwhile|drop the leading run that satisfies a test|yes, 1|length (my reading: the output is "where the kept part starts")|
|balanced-()|brackets match|yes, 1|lowest running count (running count already in loop)|
|0*1*|all zeros before all ones|yes, 2|first and last symbol (paper says one of its two was redundant)|
|count-1's|number of blocks of ones|yes, 1|whether the piece starts with a one (end already in loop)|
|line-sight|is the last building visible|yes, 1|highest so far|
|0after1|a 0 occurs after a 1|yes, 1|whether a 0 occurs (whether a 1 occurs is in the loop)|
|max-block-1|longest run of ones|yes, 1 of 2 found|leading run and length (current run already in loop)|

The 2019 table (nested loops), counts as printed (read from the page image); the one-line descriptions are **mine, guessed from the names** except where noted. "Memoryless" = an auxiliary that only lets the inner loop start fresh, so inner passes can run side by side.

|program|what it computes|auxiliaries|
|---|---|---|
|sum|total of a table|none|
|sorted|is the table in order|1|
|vertical gradient|values rise down each column|none|
|diagonal gradient|values rise along diagonals|none|
|min-max|a test comparing row minima and maxima|none|
|min-max col.|the same across columns|none|
|saddle point|an entry smallest one way and largest the other|none|
|max top strip|best block of rows starting at the top|none|
|max bottom strip|best block of rows ending at the bottom|1|
|max segment strip|best block of consecutive rows|2|
|max left strip|best block starting at the left edge|none|
|mtls|best rectangle anchored at one corner (paper's section 2.2 example; my reading)|1|
|max bot-left rect.|best rectangle at the bottom-left|1|
|max top-right rect.|best rectangle at the top-right|1|
|bp|bracket matching over lines of text|1 (memoryless)|
|increasing ranges|each row's range lies above the earlier ones|1 (memoryless)|
|pyramid ranges|ranges nest inside one another|2|
|overlapping ranges|successive ranges overlap|2|
|max top box|three-dimensional top block|none|
|mbbs|best box ending at the bottom (running total of all entries is the auxiliary, per the paper)|1|
|max segment box|best block of consecutive planes|2|
|max left box|best block from the left|none|
|mode|most frequent value|none|
|max-dist|largest distance between entries of two lists|none|
|balanced substr.|longest well-bracketed piece|none|
|inter. ranges|intersection of ranges|none|
|LCS|longest common subsequence|tool failed|

For `bp` the solver proved that the summarised outer loop has no join; the paper's speed-up plot still includes it, which I take to come from running the inner passes side by side (my inference). The paper's table does not name the auxiliaries. Code: [benchmark repository](https://github.com/victornicolet/parsynt-pldi19-benchmarks) (not opened).

### Other close works
- **[T, first part via reader] [AutoLifter](https://arxiv.org/html/2202.12193v4)** (Ji and others). Splits the search for auxiliaries and join into smaller synthesis tasks; 96 tasks over 6 divide-and-conquer-like schemes, 82 solved (read). Worked examples read: `mss` needs best prefix, best suffix and sum (the same as my list); second minimum needs the minimum. It is said to find fewer auxiliaries than ParSynt ([S]). Full task names not extracted. Not done: the user still picks the scheme and the grammars; I saw no knowledge carried between tasks.
- **[S] [Sato and Iwasaki, PLDI 2011](https://unpaywall.org/10.1145%2F1993498.1993554)**, and Morihata and Sato 2021. Loops that are linear over a *semiring* (an arithmetic with its own "plus" and "times", for example max and +) become matrix products, which are associative. The extra state comes for free; the loop must be of that form.
- **[S] [Morita and others](https://cs.ox.ac.uk/publications/publication2365-abstract.html)** (third homomorphism theorem: a function computable both left-to-right and right-to-left has a join). The person supplies both directions.
- **[S] [GraSSP, PLDI 2017](https://maaz139.github.io/papers/pldi17.pdf)** (Fedyukovich and others): synthesis of parallel versions of array loops by trying set schemes.
- **[S] [Ladner and Fischer 1980](https://projects.csail.mit.edu/jacm/References/ladnerf1980:831.html), [Hillis and Steele 1986](https://ece757.ece.wisc.edu/uw-only/06_cacm86_data_parallel.pdf)**: all prefixes of an associative operation in about log n depth. My inference (standard): any loop with a *finite* state has a join at once, by carrying the whole table "start state to end state". So for finite-state loops there is nothing to find, only a smaller state to find.
- **[A] [Shortcuts to automata](https://arxiv.org/abs/2210.10749)** (Liu and others; abstract-level here, more in our depth note): logarithmic-depth solutions exist for every finite automaton and trained Transformers often find shortcuts; brittle beyond the training distribution.
- **[A] [Divide and Conquer Networks](https://arxiv.org/abs/1611.02401)** (Nowak and Bruna): learns both the split and the merge from input-output pairs, with computing cost as a penalty. The recursive frame is supplied.
- **[A] [Neural Data Router](https://arxiv.org/abs/2110.07732)**: a modified Transformer that learns its own routing of operations and is reported to generalise to greater depth on ListOps (nested list operations).
- **[A] [Learnable commutative monoids](https://arxiv.org/abs/2212.08541)** and **[A] [log-depth recurrent units](https://arxiv.org/abs/2605.26035)**: a learned join pushed to be associative, arranged in a tree **that people chose**; the latter reports 100% on 18 of 21 regular-language tasks at longer lengths. My inference: their hidden state is a learned auxiliary state.

**Is there a benchmark list?** Yes, in effect: the two ParSynt tables above, and AutoLifter's 96 tasks (their sources include Farzan and Nicolet; names not extracted). The 2019 authors say no standard set existed for nested loops.

**What none of the above did (in what I read):** learn, from input-output examples alone, both the extra state and the arrangement, then show the gain carries to *other* loops after the found joins are erased.

**Rivals this forces.** ParSynt and AutoLifter on the same loops; semiring matrix form; carrying the full state table (finite-state loops); a learned join in a supplied balanced tree (does the network need to find the tree at all?); left-to-right with a plain recurrent net; and the bill: more auxiliaries mean more work per element, so depth is bought with work and both must be reported (the 2017 paper says the same about cost per iteration).

## Q3. Routes and transfer
Question: same task, same accuracy, same kind of representation, different internal **order of computation**: is transfer to a new task different?

- **[T, via reader, including a second pass on the end of the appendices] [(How) do language models track state?](https://arxiv.org/html/2503.02854)** The closest. Transformers on S3 and S5 (all orderings of 3 or 5 things) learn a tree-like scan, or a variant that first uses parity (whether the ordering is even or odd). One kind of intermediate training (predicting parity first) or another (next-word training on state-tracking text) steers which one. The tree-like one generalises better and converges faster. Not done: matching accuracy and total data between the two kinds is not addressed in the parts read; **no transfer to a new task**, only longer inputs.
- **[A] [Shortcuts to automata](https://arxiv.org/abs/2210.10749)**: the same data can give a parallel shortcut or, with step-by-step training biased to recent items, a sequential solution that holds at longer lengths. Outcome is length, not new tasks, and the training signal differs.
- **[A] [Mechanistic mode connectivity](https://arxiv.org/abs/2211.08422)** (Lubana and others): equal-loss networks can rest on different mechanisms, and plain fine-tuning tends not to change the mechanism. Image-type synthetic data; mechanisms are which cue is used, not order of computation.
- **[E] Concentrated against spread addition circuits** ([2611.19477](https://arxiv.org/abs/2611.19477)): same algorithm, about 2.4 times faster move to subtraction, accuracy 99% against 97%. Not an order difference.
- **[E] 278 pretraining seeds** ([2611.28777](https://arxiv.org/abs/2611.28777)): matched loss, sevenfold spread in later generalisation. Route not identified.
- **[E] Reversed task order** ([2609.37836](https://arxiv.org/abs/2609.37836)): same data totals at the end, different representations, nearly equal readouts.
- **[A] [Joint task training](https://arxiv.org/abs/2505.18369)**: what is practised first changes the smallest model that can learn a later operation. History changes learnability; routes not compared at matched accuracy.

**Rivals this forces.** Representation difference in place of route difference (swap or freeze the symbol encodings and repeat); concentration of circuits and unused neurons; weight size; margin (confidence) at equal accuracy; what each practice had already revealed of the new task's answers; the spread between seeds *within* one route, which may be larger than between routes; a twin with the same data but shuffled order. The route must be shown by intervention (patching), not only by probes.

**Not found in this search:** matched accuracy, matched total data, matched representation, two different orders of computation, then transfer cost to a new task. About 6 searches; absence proves little.

## Status table
|question|novelty status|named rivals|
|---|---|---|
|Q1 wipe test: better finding after erasing the finds|**partly** (improver-only transfer published; full level separation with charged cost not found)|Hyperagents four-way transfer; DreamCoder ablations and Memorize; learned optimisers / learned update rules; priced rule matching; fresh start with the same bill; short hint|
|Q2a finding auxiliaries and join from program text|**known**|ParSynt (2017, 2019), AutoLifter, semiring matrices, GraSSP, third homomorphism theorem|
|Q2b a learned network finding a log-depth arrangement|**partly** (learned joins in given trees; learned split and merge; learned routing; transformer shortcuts)|Divide and Conquer Networks, Neural Data Router, log-depth recurrent units, shortcuts to automata, full state table|
|Q2c what is learned about lifting carrying over to other loops after erasing joins|**not found in this search**|AutoLifter run fresh; rewrite-rule search; any library learner over joins|
|Q3 history picks the order of computation, with effects on generalisation|**known** (length generalisation)|parity-first against tree scan; shortcut against scratchpad|
|Q3 order of computation alone changes transfer to new tasks at matched accuracy|**not found in this search**|circuit concentration, seed spread, representation form, joint-training effects|

## Search log
25 December 2026, neutral words only: **26 web searches and 17 page fetches**. One fetch returned "not found" and several PDFs came back unreadable (then turned into text locally).
Searches, in short: ParSynt benchmarks; Hyperagents; AutoLifter; third homomorphism and semirings; log-depth learned operators; language models for join synthesis; Sato-Iwasaki; shortcuts to automata; learning the reduction order; GraSSP and symbolic aggregation; DreamCoder ablations; learned learning rules; learned search control transfer; Darwin Goedel Machine; utility problem and Soar; learned optimisers; self-improver with memory reset; synthesis with library removed; same accuracy, different algorithm; mechanistic connectivity and curricula; order of composition; intermediate supervision and transfer; curriculum and learned algorithm; neural divide-and-conquer on loops; Ladner-Fischer and Hillis-Steele; algorithm configuration transfer.
Some returned nothing on their target: the Raychev paper on symbolic parallel aggregation was **not retrieved**, Soar chunking transfer was not covered, and no language-model work on join synthesis was seen. A second reader has not checked this note.
