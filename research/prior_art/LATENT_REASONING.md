# Latent reasoning: what is known, and the cheapest open question (24 December 2026)

Covers sections 1, 3 and 5 of the [assignment](../directives/2026-12-24_LATENT_REASONING_AND_BEFORE_THE_DING_II.md). Web reading only; nothing was computed. No novelty is claimed: "not found" means not found in about fifteen searches.
**How each source was read:** **T** = I read the relevant text; **P** = a page reader summarised it for me, so its numbers are second-hand; **A** = abstract only; **S** = search excerpt only. "Mine" = my own reasoning, not checked by anyone.

## Result
1. The four claims about METR's report are in the report. It gives no mechanism, says that relevant context was removed, and so cannot tell systems A, B and C apart.
2. Extra meaningless tokens give more *parallel* work, not more *steps in a row*. That follows from fixed depth and is formal under stated assumptions. Separately, interventions in two large open models show that work done at such tokens is really used.
3. In small networks, A, B and C can be told apart by how the *smallest sufficient* number of steps grows with the problem, plus interventions. Decoding alone cannot do it.
4. In the one group tested cleanly, a looped network works at the pace its training demands. "It now needs fewer steps" is therefore no sign of discovery unless a twin without that demand is run beside it.
5. Recommended test: does practice in *stepping through* a rule help a network find the shortcut, beyond the answers that the practice itself gives away?

## A. METR's report, checked against its text (T)
Source: [METR, 22 December 2026](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/), about 730,000 characters. I searched all of it by keyword and read the passages found, not the whole.

|claim in the assignment|verdict|what the text adds|
|---|---|---|
|Putnam: full marks on all 12 problems, five attempts, no chain of thought|confirmed|AI graders; no human marking is mentioned. Model 4 averaged 65% and Mythos 5.2 22% of problems. Full proofs were written, capped at 1.5 times the length of a very compressed reference proof, so some work could still happen in the answer. I found no contamination check specific to Putnam|
|Disproof of the volume conjecture for all knots, starting with "False."|confirmed|The conjecture is shown as a statement about every knot; the full prompt is not. Model 7 *usually* found a counterexample; the number of tries is not given. The answer is a dense argument of about 900 characters, not one word|
|Earlier models needed 80,000 to 125,000 reasoning tokens|confirmed, for this problem only|It is the exception: 2,000 to 20,000 was typical for the other open problems Model 7 solved. (50,000 and 120,000 belong to a software-exploit task)|
|Filler tokens were supplied|confirmed|A "large number" was the best prompt format found for Model 7, also used in the examples. **Neither the count nor the gain over no filler is given.** That filler adds capacity is our reading, not METR's statement|

- **Was it already solved?** Yes. METR says a November 2026 preprint had settled it. It gives no link; the probable match is [Hang, 6 November](https://arxiv.org/abs/2611.09063) (A), which also uses cables of sums of figure-eight knots.
- **Contamination.** METR kept problems whose solutions seemed neither trained on nor memorised, and checked its cited examples with special care. It says it could not fully exclude *nearby* problems. One nearby result is old: [Le and Tran, 2009](https://arxiv.org/abs/0907.0172) (A, read directly) showed that for two-strand cables with an even parameter the limit depends on the parity of the colour. Those cables are links of two components, not knots, so this is a precursor and not the disproof.
- **What "False." shows.** About one bit, on a set chosen for having short proofs or disproofs. It does not show that the argument existed inside before it was written (mine).
- **The most useful line for A against B** is a footnote. On artificial, highly serial tasks, such as long chains of look-ups, Model 7's no-chain-of-thought horizon was roughly 1 hour, and 5 to 15 minutes for about a third of the task families. On most non-synthetic task sets it was several hours. (Horizon = task length, in human time, solved half the time.) That fits a limit on steps in a row, but does not prove one.
- **What the report does not say.** Nothing on architecture, loops, depth, response time, energy or total computation, and no experiment on Model 7's inner states for these results. It states that context important to the no-chain-of-thought jump was **redacted**. Its silence is therefore not evidence that nothing special is there. METR also calls its capability estimates very noisy.

## B. Primary papers

**Filler and pause tokens**
- [Let's Think Dot by Dot](https://arxiv.org/abs/2404.15758) (P): a 34M-parameter network solves a three-number matching task at 100% with dots and about 66% without. Dots worked only after training on *parallel* worked steps; training on serial steps failed to transfer in 8 of 9 runs.
- [Pause tokens](https://arxiv.org/abs/2310.02226) (A): a 1B model gained on 8 of 9 tasks when trained *and* used with them.
- [Recent large models gain without special training](https://blog.redwoodresearch.org/p/recent-llms-can-use-filler-tokens) (P): Opus 4.5 went from 45% to 51% on easy competition maths. Repeating the question did as well. [Thirteen models](https://arxiv.org/abs/2607.22925) (A): gains up to 13 points.
- [Reading Between the Dots](https://arxiv.org/abs/2607.03502) (T, main parts): in two open models, intermediate values can be read at the dots, and swapping only the dots' stored states moves the answer towards the donor's. Complete swaps were a minority, 13% and 6%. **Hidden work at filler is thus causal there, on short tasks.**

**Continuous thought (COCONUT) and its critics**
- [COCONUT](https://arxiv.org/abs/2412.06769) (A): feeds hidden states back in place of words; beats written steps on search-heavy logic.
- [Do Latent Tokens Think?](https://arxiv.org/abs/2512.21711) (P): swapping latent tokens left accuracy unchanged (60.9 to 61.0%), while swapping written steps cut it from 62.8 to 43.4%. These are 7–8B models on other tasks, so it is a critique, not a replication.
- [Weak and strong supervision](https://arxiv.org/abs/2602.22441) (P): heavy noise on the latent steps left the logic task at 99% but cut school maths from 37 to 21%. So they are idle on one task and used on the other. No faithful breadth-first search was found.
- [Are latent models interpretable?](https://arxiv.org/abs/2604.04902) (A): often the same answer without the latent steps. [Illusion of superposition](https://arxiv.org/abs/2604.06374) (A): several candidates held at once only in models trained from scratch. [Do latent models think step by step?](https://arxiv.org/abs/2602.00449) (A): yes on short chains, on longer ones they compress or lose the thread. I found no independent replication of the original numbers.

**Turning written steps into fewer or hidden ones**
- [Distillation into hidden states](https://arxiv.org/abs/2311.01460) (A) and [removing steps gradually](https://arxiv.org/abs/2405.14838) (A, parts T): GPT-2 Small reaches up to 99% on 9-by-9-digit multiplication with no written steps; ordinary training fails beyond 4-by-4. Removing steps too fast breaks training. [CODI](https://arxiv.org/abs/2502.21074) (A) does the same with 3.1 times compression.
- [What such a network learned](https://arxiv.org/abs/2510.00184) (T, introduction): a tree of stored partial products. That is B, a parallel layout of the same work, not C. A running-sum hint taught it equally well without written steps.
- [Skipping steps](https://arxiv.org/abs/2411.01855) (A): models can be trained to skip. [Kinetics of Reasoning](https://arxiv.org/abs/2510.25791) (T, introduction): written steps speed up late generalisation on some tasks and not on others.

**Loops (depth-recurrent networks)**
- [Looped transformers](https://arxiv.org/abs/2502.17416) (A) nearly match deeper ones and can simulate written steps. A [3.5B recurrent model](https://arxiv.org/abs/2502.05171) (A) improves with more loops, but a [probe study](https://arxiv.org/abs/2507.02199) (A) found little sign of step-by-step reasoning in it.
- **Closest to our question:** [When Does Recurrence Become an Algorithm?](https://arxiv.org/abs/2607.20594) (T, main text) trains small loops on products in groups, including addition mod 60 and A5 (60 elements each). On S4, speed follows the training budget almost exactly (exponent .98). Tightening the budget sped up 4 of 4 networks against unchanged twins. The law was *not* clean for mod 60 or A5.
- [Looped generalisation](https://arxiv.org/abs/2609.33144) (T, first sections): interventions show two different mechanisms, and right answers on longer problems can come from shortcuts.

**Grokking (sudden late generalisation) and early signals**
- [Power](https://arxiv.org/abs/2201.02177) (A) found it. [Nanda](https://arxiv.org/abs/2301.05217) (A) took apart modular addition: the working circuit grows gradually before accuracy jumps. [Barak](https://arxiv.org/abs/2207.08799) (A) shows progress on parity that loss and error do not show. [Clock and Pizza](https://arxiv.org/abs/2306.17844) (A): the same data can yield different algorithms.
- Forecasts: [entropy](https://arxiv.org/abs/2604.13123) (P), with ten main seeds and no held-out loss among the listed rivals; [weight size](https://arxiv.org/abs/2605.18845) (A), 17.7% mean error on 26 held-out runs. **The second is a simple rival that Before the Ding must now beat.**
- [Injected structure](https://arxiv.org/abs/2607.04333) (A): the true structure led to generalisation in 22 of 30 runs, a *wrong but related* one in 14 of 15, a random one in 0 of 20. A related wrong structure is therefore an essential control.

**Decodable against used**
- [Control tasks](https://arxiv.org/abs/1909.03368) (A): a strong probe can learn the task itself. [Amnesic probing](https://arxiv.org/abs/2006.00995) (A): how well something is decoded does not track how much it is used.
- [Patching practice](https://arxiv.org/abs/2309.16042) (A): results change with metric and corruption. [Subspace illusion](https://arxiv.org/abs/2311.17030) (A): a patch can work through a normally dormant path. [Causal scrubbing](https://www.lesswrong.com/posts/JvZhhzycHu2Yd57RN/causal-scrubbing-redwood-research) (S): tests a stated explanation by resampling, but can pass a wrong one.
- [How do language models track state?](https://arxiv.org/abs/2503.02854) (T, parts): on products of permutations, patching tells step-by-step, parallel and tree-like methods apart. It found tree-like ones, some with a parity shortcut. **This is a ready method for A against B.**

**Theory** (all under stated precision and uniformity assumptions)
- Fixed depth, with polynomially many filler tokens, stays in TC0 (constant-depth threshold circuits). [Padding reaches exactly uniform TC0, and log^d n loops reach TC^d](https://arxiv.org/abs/2505.18948) (A). [Pause tokens add real power at fixed depth](https://arxiv.org/abs/2505.21024) (A).
- [Written steps give serial power](https://arxiv.org/abs/2402.12875) (A): T steps simulate circuits of size T. A [logarithmic number barely helps](https://arxiv.org/abs/2310.07923) (A).
- [Shortcuts to automata](https://arxiv.org/abs/2210.10749) (P): every finite-state process has a log-depth shortcut; those with solvable groups have constant depth; the others do not, unless TC0 = NC1. The learned shortcuts were brittle on unusual or longer inputs. For k look-ups in a row, [depth about log k](https://arxiv.org/abs/2402.09268) (A, S) suffices, and is needed under a standard conjecture.
- [Opaque serial depth](https://arxiv.org/abs/2603.09786) (A) already names and bounds the longest chain of hidden computation in a network.

**Answer known before it is spoken**
- [Correctness can be read before the first token](https://arxiv.org/abs/2505.24362) (A); [early exit saves 24%](https://arxiv.org/abs/2504.05419) (A). [Reasoning Theater](https://arxiv.org/abs/2603.05488) (A): early for easy recall, much less for hard questions. [Commit Then Explore](https://arxiv.org/abs/2612.09047) (T, introduction): decodable at a median 18% of the chain; later steps matter less, but still matter. [CALM](https://arxiv.org/abs/2207.07061) (A): early exit per word, up to 3 times faster.

## C. Telling A, B and C apart in a small network (mostly mine, built on the sources above)
A fixed network does the same arithmetic on every input of one length. Its run time therefore cannot separate B from C. Vary the resources and find the *smallest* amount that still works.

|measurement|A: step by step|B: hidden parallel|C: relationship found|separates?|
|---|---|---|---|---|
|smallest sufficient depth (layers × loops) as k grows|about k|about log k for chains, constant for independent parts|constant|yes, if k spans a wide range; B with independent parts looks like C|
|smallest sufficient width or filler|constant|grows|constant|yes, together with depth|
|total work|about k|k or more|small only if k is given compactly ("apply it k times"); if k items must be read, at least k|partly|
|swap an inner state|answer follows the intermediate step|answer follows a block of steps|answer follows one coordinate, for every k|yes, with a planted-algorithm control|
|held-out combinations, larger k|works with more loops|fails beyond its width|works where the relationship holds|needed: excludes look-up|

**Cannot separate them:** the answer, accuracy, number of visible tokens, time to first word, a probe on its own. An intermediate value that can be read does not prove B; one that cannot be read does not prove C.
**Known already:** the growth laws, the patching signatures, and, on S4, that training pressure sets the pace. **Learning cost is a separate bill:** C is cheap to run and may be dear to find, so it must be charged.

## D. The seven questions of section 5
|question|status|
|---|---|
|1. Available inside before visible success?|**Answered yes** for the modular-addition circuit (Nanda) and for answers in long written chains (Commit Then Explore). Parity (Barak) shows hidden *progress*, not a ready answer. **Open:** does a hidden signal forecast better than held-out loss, margin *and weight size* on fresh runs?|
|2. Useful partial structure before the complete answer?|**Answered yes** in toys (Nanda; partial products in the multiplication network). Ill-posed until "useful" is fixed as a saving on a named later task|
|3. Do failed pathways hold complementary information?|Ill-posed as stated: choosing among sources and combining them differ, and something must tell right from wrong ([assessment](../assessments/2026-12-22_REASSESSMENT.md)). Not surveyed further here|
|4. Does experience reduce computation?|**Yes for written steps at use time, training not charged** (removing steps gradually). The one such network taken apart was B, so this is no evidence for C. **Open:** does it happen without pressure, and by C?|
|5. Can inner relationships be manipulated causally?|**Answered yes** for disrupting and steering (Reading Between the Dots; How do language models track state?). Improving: a late-to-early patch is reported to repair up to 66% of wrong two-step answers (Biran and others, second-hand from Reading Between the Dots)|
|6. Can a system discover that its representation is inadequate?|Ill-posed until a signal and a rival (plain error rate) are named. Not surveyed|
|7. Can it build one that removes computation?|**Answered yes when trained on the task itself** (Nanda's circular code; Shortcuts to automata). Open without that pressure and at a full price|

### Recommended test: does stepping teach the shortcut?
**Task.** A hidden rule f moves 59 opaque symbols around one cycle. Question: where is x after k moves (k = 1 to 58, so 3,422 answers)? A takes k steps; doubling takes about log2 k; C gives each symbol a place on a circle and adds k once. That is modular addition in disguise, so C is known to be learnable. 59 is prime, which avoids the collisions seen with 48 symbols in [X4a](../experiment_reports/X4a.md).
**Procedure.** Phase 1: a small looped network sees x and k ≤ 8 and must show each intermediate symbol, one step per loop. Phase 2: direct answers for some pairs with k > 8, with only two layer-passes, too few to chain look-ups for large k. Score only unseen pairs with k > 8. Count the direct answers needed to reach 95%; report updates of both phases.
**Strongest trivial explanation.** Phase 1 gives answers away: chains up to 8 reveal 59 × 8 = 472 of the 3,422 pairs, and the first 59 already fix all the rest. Add a longer warm-up. **Its control, the main twin:** the same 472 answers, equally often, with equal updates, as unordered direct questions, never chained. Only the chaining then differs.
**Other controls.** (a) A twin given only the 59 one-step facts. (b) Stepping on a *related* wrong rule (a power of f: same circle, wrong step) and on an unrelated cycle. (c) No phase 1. (d) A twin whose loop budget is never tightened. (e) An independent random table for each k: unseen pairs must stay at chance. (f) Hand-built stepping, doubling, circle and look-up networks, which the measurement must name correctly. **Intervention:** swap only the circle planes (there may be several frequencies) between two symbols: the answer must become the donor's for every k. Swapping everything *except* those planes must change nothing. Swapping the whole state proves nothing, since a look-up network passes too.
**Stop.** If stepping does not cut the direct answers needed by at least 1.5 times against the main twin, over 20 networks per arm with an interval excluding 1, then chaining adds nothing beyond its answers here. Networks that never reach 95% count at the cap, and the share that succeed is reported too; in X4a many fits failed. My odds that it passes: 25%.
**Cost.** One-layer networks, eight trained arms, about 160 runs. I guess a few hours on this Mac; this is unmeasured, so time one run first. The main twin against stepping alone is 40 runs and should go first.
**What it cannot show.** The person chose the task, the rule and the removal of steps. A pass would show A turning into C once, in a world where C exists. It would not show autonomous discovery, nor anything about Model 7, HRLR or the Conjecture.
**Prior art for it.** Inside the project, X4a is closest: bodies first trained on a rotating wheel learned opaque addition tables mod 48 (7 of 16 fits reached 90%; untrained 0 of 16). Outside: step removal, Kinetics of Reasoning, the loop-budget paper and the injected-structure paper. I found no study with the same-answers twin. Each needs a full reading before registration.
**Runner-up.** Before the Ding on modular addition, already designed in the [review](../reviews/REVIEW_ANSWER_GEOMETRY.md), now with weight size as an extra rival. It needs runs whose jumps are widely spread in time.

## Not done
Most papers were read as abstracts. Theorem conditions were not checked in full texts. The disproof itself was not checked. Program synthesis and library learning are in [X8](X8_LIBRARY_LEARNING.md) and [X9](X9_HIGHER_ORDER_LIBRARIES.md). This file has not been independently reviewed.

## Added 24 December: copying a network to see when the jump is decided (three searches, listings and their summaries only)
- **The method is known.** Copies of one checkpoint continued with different random draws have been used to study how stable training is. Neighbours: [two-phase learning dynamics](https://arxiv.org/html/2505.13900v1) (tiny changes matter early, less later), [latent state models of training](https://arxiv.org/abs/2308.09543) (seeds take different paths, with detours).
- **Forecasting the jump is known:** [from the loss curve](https://arxiv.org/abs/2306.13253), [from dropout variance, embeddings and sparsity](https://arxiv.org/abs/2507.11645); starting scale and weight decay set the delay.
- **Not found:** copies used to measure at which update the *time of the jump* is settled, and that compared with what is visible by then. Not found in one search is not "new".
- **Self-use of a found strategy** (STRAT): nearest are [STOP](https://arxiv.org/abs/2310.02304) (a language model's improver applied to itself) and DreamCoder's loop. No case found in which a *found* two-ended search was run on the search for strategies. One search.
