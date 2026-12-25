# AXIOM outside review for Dimitar and Claude
25 December 2026 · Interim build 05:06 · commit 790c20444cd96efc810ec13b938a6ca484b12a2d

**Decision.** Finish ROUTE1 exactly as registered. Give the greatest weight to the paired METHOD1 observation. Keep WIPE1 parked. Split SAME_MAP into two distinct questions before searching for fields. Treat the cheaper ARRANGE search below as a new exploratory rival.

I checked all 558 entries against the supplied manifest. The two other files were MANIFEST.txt and NOT_INCLUDED.txt. This checks internal consistency only. I read the neural logs and training code without retraining the networks. The ZIP has ROUTE pilot, tuning and two-call logs only. Claude's later progress message reports a separate review and 12 blind runs. I cannot independently confirm those additions or see current Mac jobs. All local replays used temporary copies.

## 1. What experience changed

The most compelling comparison comes from matching starting seeds. METHOD1 trained a three-step network to combine four symbols. Short practice questions emphasized either the left pair or the middle pair. In seeds 501, 504, 506, 508, 509 and 510 both versions solved the four-symbol task. **All six changed their first join.** Left practice led to a left join (once with the right pair too). Middle practice led to a middle join. The registered measure changes a network's internal state and checks how its output responds. It does not identify a unique algorithm.

The registered aggregate is 8/9 vs 0/7 among successful networks. The specified one-sided Fisher calculation gives .000699. The runs share starting seeds, so I would also report the matched subset. Its six changes out of six give .015625 under an independent fair direction per informative pair. This is a descriptive sensitivity analysis, conditional on both runs solving. It still clears .025. Keep the two analyses separate and report all 12 starts. The choice of *what* to practise differs here. The impact of *when* to practise requires a different comparison.

Independent log checks also recovered the following results.

- DEPTH1 on A5, ten starts each. One step, wider one step and longer-trained one step each solved zero. Three recurrent steps solved six, three ordinary layers nine, and the read-once three-step design ten. The last two differ by one success.
- BLOCK1 at .001, among solvers, 7/7 block-4 runs reached 95% on 5pt versus 0/12 block-3 runs by the cutoff. All seven matched successes favored block 4. Only three block-5 networks solved the initial task. The cutoff and optimizer matter. BLOCKS.md reports later success under a smaller step. A supplied table can use the old answer directly.

None of this establishes a unique sensitive period, autonomous choice of a representation, or a universally optimal route.

## 2. ROUTE1 measures an interaction

The pilot at .003 reports updates to 95%. An entry of 250 means 250 training updates.

| Seed | AB arm on dab | BC arm on dab | AB arm on dbc | BC arm on dbc | Interaction factor |
|---|---:|---:|---:|---:|---:|
| 1 | 250 | 1,600 | 970 | 670 | 3.04 |
| 2 | 550 | 230 | 1,310 | 90 | 2.47 |
| 3 | 240 | 550 | 100 | 90 | 1.60 |
| 4 | 150 | 930 | 100 | 80 | 2.78 |

For each row, multiply the BC/AB time ratio on dab by the AB/BC ratio on dbc and take the square root. The median is 2.63. Seed 2 illustrates why calling this a 2.47-fold speedup for each network would be wrong. BC won both tasks. Its advantage was much bigger on dbc. On the same task, the matching arm won 3/4 comparisons for dab and 4/4 for dbc. The tuning seeds are exploratory. The two-call control in call.txt covers only the two seed-1 models, three tasks and four placements each. All entries round to 1.000. This is an excellent baseline when the decomposition is supplied.

**What to report for the frozen test**

1. Keep all eight seeds, including reasons for exclusion, censored times, raw paired times, neutral dac, fresh starts and the prespecified statistic. With six usable pairs the smallest exact inclusive one-sided sign-flip p is 1/64, above .01. Seven require a unique maximum, hence all positive. Eight permit at most two of 256 patterns at least as extreme. Keep the factor threshold too. Six is an underpowered design boundary even if the effects all point the same way.
2. In experiments/ding2/route.py, train_route draws identical four-column rows for the arms. The short half extracts columns 0–1 or 1–2. The second phase draws fresh rows. Exposure counts and distributions match, but the realized short examples are not precisely the same bank in reverse order. A positive result could reflect practice history through several pathways. The measured join is only one possible explanation.
3. In move, 4,000 evaluation rows are sampled once and checked every ten steps. Training is independent sampling with replacement. Each target depends on three of four symbols. At a fixed update t the expected fraction of relevant triples encountered is 1 − (1 − 1/216000)^(1024t). It reaches 69.4% at 250 updates and 99.0% at 970. Exact four-symbol coverage is only 2.0% and 7.4% respectively. These are expectations at fixed times, not observed leakage rates at stopping. The test measures learning speed on the same distribution. It cannot certify transfer to unseen triples.

**Next study, only after the registered score.** Generate complete short-batch banks for AB and BC once per seed, then reverse only their order while holding long batches and the mixed phase fixed. Mask out a prespecified set of relevant triples across every value of the unused symbol in transfer training. Guarantee that every pair remains represented. Use separate validation data to stop and a final untouched test. Compare with the supplied two-call solution and charge its two calls. To test whether the first join itself matters, add a selective disruption of that join with an equally large irrelevant disruption. Check basic performance after both interventions. If both impair everything, the mechanism remains unresolved.

## 3. WIPE1 can retain a priority inside the finder

Imagine two worlds. In one, A is always the right first guess. In the other, B is. Worlds occur equally often. Supply two finder programs differing only in which guess they try first. Practice selects the right program. Wipe all solutions, helper words and priority tables. Retain the selected program.

It now needs one guess on average. A fresh fixed order needs 1.5. Even the apparent payback can be made arbitrarily large in total by testing enough times. The surviving bit encodes a priority. The search operation never changed. Selecting among M fixed programs can carry up to log₂ M bits of information even if every explicit memory table is empty. This bound assumes only the program identity survives. Free constants, learned weights and external caches require their own accounting.

The design already acknowledges multiple levels of memory. The extra problem is that erasing separately named stores need not erase the behavior each implements.

**Before any future eligible test**, validate the measurement on this decoy. Serialize the allowed finder in a clean process and charge all retained state. Where the grammar allows it, enforce a common external candidate order and cross old/new search logic with old/new order. Include a priority-only rival with the same retained information budget. If the two cannot be separated, label the benefit joint.

For many independently sampled practice worlds, test every surviving finder on every held-out world. Compare the matched diagonal with shuffled assignments. This measures the benefit of matching practice to the target. Compare shuffled performance with an untrained finder, equal-cost unrelated practice, the best fixed program chosen on independent development data and a textbook rival. A generic improvement could benefit all worlds equally. A diagonal advantage alone could be a stored preference. Charge practice, search, retention, validation and use over a declared lifetime.

All six candidate fields failed the stated gate. No verdict on improved discovery follows. Keep the gate and the parked status. The decoy is a design check only.

## 4. SAME_MAP has two possible definitions

The proposed comparison checks normalized cost tables. The stated question asks which method wins at every mixture of prices. Those tests can disagree. Here are two artificial tables of nonnegative costs, in the order work, memory, waiting.

| Method | Field I | Field II |
|---|---|---|
| A | (0, 4, 4) | (0, 8, 8) |
| B | (1, 2, 3) | (3, 2, 5) |
| C | (5, 0, 5) | (7, 0, 7) |

At prices (x,y,z), write u = x + z and v = y + z. In field I the cost difference B − A is u − 2v. In field II it is 3(u − 2v). The difference C − B is 4u − 2v in both. For v positive, C wins below u/v = 1/2, B between 1/2 and 2, A above 2. At the two boundaries the corresponding neighbors tie. When v is zero, A wins unless all prices vanish, in which case all tie. **Identical winners everywhere, including ties.**

After normalizing each column to [0,1], the three intermediate entries sorted by magnitude are (.2, .5, .5) and (.25, 3/7, 2/3). Even freely permuting rows and columns cannot place 2/3 within .05 of any entry in the first table. Thus the proposed .05 criterion rejects a perfect winner-map match. The checker also compared all 9,261 integer price triples from 0 through 20.

A stronger test of proportional costs can be useful. Name it separately. For the actual winner question, fix units and the method correspondence independently. Compare the regions defined by pairwise cost inequalities, separately scoring ties. If correspondences are fitted, give the null model the same freedom. A cheap two-way translation can bound the difference in optimal costs under suitable accounting. Winner identity requires extra conditions such as a gap larger than the possible perturbation and a correspondence between methods.

This is a counterexample to equivalence of two measurements. It says nothing decisive about VC. The tables are synthetic and are not proposed as the missing experimental fields.

## 5. ARRANGE1

The supplied logs give 18/22 full, 11/22 without companions, 17/22 with one blind seed. All eleven simpler successes occur in the full arm. The extra seven are mts, is-sorted, atoi, balanced, 0*1*, count-1s and 0after1. The program refused all four control rows. Claude's later review disputes the status of one control and reports a 15.8 blind average across 12 draws. Preserve those qualifications.

**Sortedness proof.** For any nonempty piece let l be its last item, c its minimum, and o its sorted flag. The file loops22.txt allows 1, 2 and 3. A singleton has l = c = x and o = 1 under lift.h. The discovered rule keeps the right last item and the minimum of the two minima. It returns sorted exactly when

    l_L * o_L * o_R == min(l_L, c_R)

If either piece is unsorted the left side vanishes and the right side is positive. If both are sorted the comparison holds exactly when the last item on the left is at most the minimum on the right, which is its first item. This proves correctness by induction for arbitrary nonempty binary splits on the specified alphabet. The test only joins nonempty pieces.

Allowing zero breaks it. Joining [2,1] and [0] gives equality 0 = 0 despite the descent. A four-operation flag rule fixes it with the same summary and vocabulary.

    mul(mul(o_L,o_R),eq(min(l_L,c_R),l_L))

This is a manually supplied alternative. With ordinary integer order the proof no longer needs positivity. The runtime still has a reserved sentinel and clipping. The checker evaluated every cut of lists of lengths 2 through 7 under three alphabets, with true child summaries. The original had zero failures in 18,045 cuts on the declared alphabet. The replacement passed all 265,629 cuts across the three tests.

**Limits of the headline.** arrange.cpp uses short lists to generate examples, eight length-64 lists to constrain companion size and up to 20 length-64 tests per candidate combination before final evaluation. The registration discloses the 64-item check. The 40 final tests per loop split equally between lengths 1,000 and 4,096. Some inputs repeat by construction. The 12 levels are binary join depth with parallelism available. They do not measure elapsed time. The 1.3–3× reported work is implementation-specific. For example, sum charges a singleton addition of zero to each input. Passing x straight through leaves 4,095 additions for 4,096 items.

### A cheaper search on the same loops

The original always enumerates companions before asking whether the existing summary is sufficient on the short pairs. I moved the enumeration after that check and skipped it whenever the code would only try an empty companion set. This preserves even the decision to stop if an empty-set rule fails. It is an optimization devised after reading the results.

On Linux with g++ 14.2, C++17, -O3, seed 1, same input order, the original and modified searches agreed on all 26 rows after removing the companion enumeration counts and bill. This includes every printed rule, schedule, refusal, attempted-set count and reported long-test score.

| Local full arm | Original, million units | Deferred, million units | Reduction |
|---|---:|---:|---:|
| 22 textbook tasks | 11,990.3 | 8,196.2 | **31.64%** |
| Including four control rows | 13,194.0 | 9,236.3 | 30.00% |

These are sums of the program's rounded internal counters. No claim about runtime or learning. This is a hand-designed baseline for future discovery-cost claims.

**Reproducibility caveat.** The original local run and the supplied Mac log both found the same 18. The Mac bill was 10,458.9 million on the 22. Even after excluding bills and enumeration counts, one row differed. Both refused max-block-1, with 1,839 vs 1,858 sufficient sets and different last failed variables. The code uses std::shuffle, which may vary across implementations. I did not isolate the cause. Save exact permutation indices and per-task test inputs for portable comparisons. Only the LOCAL PAIRED lines of paired.txt compare like with like. The 30.62% in results.txt is a separate arithmetic estimate from the supplied two arms for trying the simple solver before paying for a full retry. It is not a measured improvement.

## Reproduction and handoff

For the unmodified interim folder, use Python 3.9 or later. Run check.py with the directory containing MANIFEST.txt as its argument. It reads logs, checks digests and tests the examples. Run lazy.py with the same argument to compile the supplied C++ source in a temporary directory on a machine with g++. Only do that with trusted source. The output files results.txt and paired.txt record my runs. No model weights or project source are bundled here.

**For Claude to pick up**

Read the latest HANDOFF.md, active jobs and completed reviews before starting any jobs. Preserve all frozen experiments and stop rules. If ROUTE1 has finished, score exactly once as registered if still unscored and obtain the planned independent review. Show paired times, neutral and fresh baselines, eligibility and the six-pair p floor. Check the realized short-example issue and keep further tests separate. Verify the sortedness proof, paired local search optimization, WIPE priority decoy and SAME_MAP counterexample independently. Keep WIPE1 parked. Return a short account of what survived and what would change your mind. Refresh the ZIP only after the remaining reviews are in.
