# HRLR: what the project's own record already holds (25 December 2026)
*A collection from the files. No new result, nothing run, not reviewed. Readings: (a) a map of structures; (b) a second space in a model; (c) answers built from several fields. Paths are from the repo root; `file:line`. R = reviewed by a fresh agent, NR = not. Bare names: X*, H3E*, AX*, E*, D* are in `research/experiment_reports/`; `X9/` etc. under `results/`.*

## Short answer
- **HRLR as the owner means it has not been built or tested.** The nine-step loop of the first brief was never run (`research/assessments/2026-12-23_HRLR_BUILD_CHECK.md:4`, NR).
- What exists are pieces, mostly with the key part supplied: the matcher, the correspondences, the joining places or the operations.
- **The one direct count of correspondences on natural material failed its gate, and links from *other* fields made things worse** (gate C).
- Real positives: practice with paired examples improves matching between two made surfaces, mainly for the practised item population (X12, X14); a frozen part can be re-aimed within made tasks (X4a, X4b, X5).
- **Not found: any run that puts a structure space beside a language model, or compares against ordinary pretrained embeddings.**

## (a) A map of structures: placed by how it is built, neighbours share a method
|item|tested; material; what was supplied|verdict, status|leaves open|
|---|---|---|---|
|**Gate C** (`experiments/loop3/GATE_C.md`)|Lean core theorems (**natural**; numbers, sequences, maps). Match statements of the same build, translate the facts used. Matcher supplied; memory = human proofs; counts needed facts, not solved problems|**Fail.** At 64 places +0.5 (numbers, :13), +2.1 sequences and maps (:26-27), 5 asked. Translated beats untranslated in 9 of 9 (:34). Other fields only: −5.5 and −0.8 points (:33). R (`REVIEW_HELP_OR_HURT`)|learned matchers, deeper structure than same build, fields that are not parts of one library|
|**X17 gate A** (`results/X17/gateA/READING.md`)|physics formula list (**natural**), counting learners, "links" = what stands inside what|**STOP** (:5). Contents/links 1.94 [0.28, 6.15] (:12). Not proof that links are useless (:18). A *supplied* change of variables saves about 14 bits (:27). R|links other than two-level nesting; a list with more structures|
|**X12, X14** (`results/X12/`, `results/X14/`)|three hidden attributes seen through **made** surfaces; correct pairs supplied in practice|X12: questions right 67.7, matching percentile 76.0 (`X12/READING.md:16`), tie with Gromov-Wasserstein (:5). X14 matching +13.1 (`X14/READING.md:11`), +10.5 over best conventional (:12). Gains mainly for the practised population (:4 of X12). R|one problem type; finding correspondences without pairs from anywhere|
|**X16** (same testbed)|changed item population|practice recovers 8% (`READING_G2.md:7`, R), other start 25% (`READING_RESCUE.md:9`, NR). Testbed closed|why the structure does not travel|
|**X9, X10, X11**|a network re-describes items; **made** items, rules named after known methods|X9: +4.4 over untrained (`X9/READING.md:21`) but logarithms 88.8 beat it, 87.9 (:13,:17). X10: −0.1 on new surface and rule (`X10/READING.md:15`). X11 flat +0.38 (:3). R|rules from fields with different item types|
|**X2, X3, X3b, X4a, X4b**|a frozen transformer body re-aimed at renamed tables (**made**, one family)|X2 works at 30% of table, unstable (`X2.md:3,5`). X3: a readout does not predict which body fits, .174 (`X3.md:3`). X3b: try nine, keep best, 97.1 (:3). X4a: rotating-wheel bodies 48.5% on renamed addition tables, midpoint bodies 7.8% (`X4a.md:12-13`). X4b: the body of the matching law wins **when one symbol table serves inputs and answer** (`X4b.md:1,11`). R|nothing is *placed*; choice is by trial. Cross-field|
|**X18, OWN12, OWN13, FORESEE**|can one see beforehand that accumulated links will help? Lean (**natural**)|X18 control failed, main question not read (`X18/READING.md:9`, R despite its title, :3). Nearness tells where memory helps; acting on it gains nothing (`ROADMAP.md:31`)|a sign of *structural* fit, not of word overlap|
|**L1, L2** (`results/LOOP/L1_L2_READING.md`)|finite tables with two operations (**made**)|once the useful laws are known, links add nothing to frequencies (:13). R|learning which laws matter|
|**D001-D003**|find new coordinates that make a rule simple; supplied grammar (**made**)|**found in 12 of 12**, did not pay (`2026-12-23_HRLR_BUILD_CHECK.md:31`, in `research/assessments/`). D reports R|finding, then getting better at finding|
|**X7**|recognise which group a table is, then solve (**made**)|knowing the group is a speed-up, not missing information (`X7/g3/READING.md:49`). R|recognition that carries across fields|
|**F018, F019, F023, F028**|which maps between made decision problems carry optimal policies|F028: the one cross-domain pass is entirely a generic threshold shape (`results/F028/READING.md:38`, R at :65). F018: which abstractions keep optimal cost, R. F019, F023 only skimmed|structure maps between natural fields|

## (b) A second space in a model, read from and written back, used for the answer
|item|tested; material; what was supplied|verdict, status|leaves open|
|---|---|---|---|
|**H3-E1** (`research/experiment_reports/H3E1.md`)|10 slots or one vector, iterated; small **made** operation tasks; operations handed in as symbols|**H3-R not supported at this scale** (:76). Unseen pairs: vector V-TP .990, slots H-TP (same, without the next-state loss) .827, H (with it) .112, transformer T .000 (:84-88). T_xdom = two-step operations on graphs practised with one step (:59): V-TP .638, H-TP .028. R, some readings withdrawn (:222-224)|no word space, no fields, no discovery of operations|
|**H3-E1b, H3-E2** (+ AX6, AX12, AX17-AX22)|why the next-state loss harms; fitting and shortcut audits|full loss: 5 of 6 seeds fail (`H3E1b.md:4`, R). H3-E2 failed to fit, 34.39% (`H3E2_orbit.md:6`, R). Implementation-level negatives|same|
|**AX23**|same 163-line model vs transformer, unseen graph class (**made**)|95.12% (transformer 100%), one fixed rewiring, "not evidence of structural reasoning" (`AX23.md:3,9`, R)|a structural shift that matters|
|**H3-M causal checks**|operation swap and state swap run inside H3-E1|op swap near in-distribution, a look-up would pass (`H3E1.md:217-219`)|wrong-mapping and dummy-workspace controls of `HYPOTHESES.md` H3-M: not found|
|**X9-X10** (nearest to "second description beside the raw one")|learned description read with and without raw readings|see (a): gain at home, none on new kinds|written back into the model that reasons: never|
|**X5**|frozen adder + separately learned "undo", **places supplied** (**made**)|26 of 32 (`X5.md:1`); nearly right false table accepted (:49); exact deduction is far better (:56). R|learned joining places|
|ROUTE1, BLOCK1, PICK (`results/DING2/`)|inner form of solutions of one made task|form and practice order change speed on new questions, R (PICK: exploratory, several forms not shown to help)|one task, no second space|

## (c) A meeting place: the answer needs pieces from several fields, found by links
|item|tested; material; what was supplied|verdict, status|leaves open|
|---|---|---|---|
|**X6 reuse**|remembered compositions in exact search (**made**)|whole reused 13-33x; wrong piece no help, composed 1.39, worse (`X6_reuse.md:1,15`). **Two correct pieces never composed** (:1). R|the core of (c)|
|**LIVE1, LIVE2** (from `ROADMAP.md:30` only for LIVE2)|own proofs as memory, real Lean engine (**natural**)|LIVE1 +1.6 per 100 over resemblance, not over a second word order. LIVE2: memory **dropped**. R|links by structure; here neighbours share symbols, one library|
|**X14 part B**|relations chained over three **familiar, fixed** made surfaces|+47.6 (`X14/READING.md:18`), at the ceiling, direct training does as well. R|chains through unfamiliar surfaces or fields|
|**Gate R** (`experiments/loop3/GATE_R.md`)|carry a problem into another number type by maps found by a supplied pattern (**natural**)|**Fail** (:35): little room (:58-60); the engine already reduces (:29). Review cited at :60|learned maps, chains of maps|
|**E001b, E002, E003, E003b**|translate (part of) a SAT-type problem into a second formalism; routes supplied (**made**)|harness works; learned route choice adds nothing robust (`E002.md:28`, R). E003: partial translation pays only at one defect; E003b: probes and repairs work (`ROADMAP.md:95-96`, R)|finding the translation|
|**Complementary pathways** (owner I-2; nearest to (c))|(1) different ways solve different problems; (2) two *failing* descriptions combined (small machines); (3) combination becomes reusable|(1) exploratory only, from LIVE2 (`IDEAS-LEDGER.md:136`). (2) **not shown**: beats blind partners +23.4 per 100 on one set, +1.5 [-2.1, 5.2] on the hard one; one older count -32 (:137). (3) never tested (:138)|synthesis from partial pieces; sources from different fields|
|**OWN7**, `WILL_MEMORY_HELP`|memory beside plain orders, Lean; a paper bound|own links +53 [6, 103] beside a better order, accumulation not shown (`experiments/loop3/OWN7.md:53`, R). Foresight between two stores saves at most a factor 2 (`research/ideas/WILL_MEMORY_HELP.md:8`, NR)|many stores, each rarely useful|
|**KEYS, WHAT_TO_ASK**|one secret rule in a **made** world; a "link" = a re-coding of an old rule|"Whether it can carry HRLR is open" (`research/designs/WHAT_TO_ASK.md:76`); no cross-domain correspondence tested (`research/reviews/REVIEW_KEYS.md:8`). R|roles not given; a second kind of domain (not built)|
|**X8, MAPS1, EXTEND1-2, STRAT1**|stored fragments, habits, self-made words in one language (**made**)|X8 memory 1.5-1.7x dearer (`X8/RUN_READING.md:8`); MAPS1 a word editor does as well (`2026-12-24_OUTSIDE_REVIEW_CHECK.md:92`); simple search rivals explain much. R|not cross-field at all|

## Rejecting false analogies (asked for, barely tested)
- X1, X1c: near misses only; unchecked transfer wrong 45-52.5%, detection cut decoy errors to 11.7% at a query cost (`X1c.md:3`); no structurally false analogy (`research/reviews/REVIEW_X1.md:77`). With cheap checking, detection was overhead (`X1.md:5`, post hoc).
- X2: at 10% of a table it rejects true and false alike; at 30% 0 of 9 false acceptances, 3 of 9 false rejections (`X2.md:34`). X5 accepted neither of two distant false laws; two of four bodies accepted a nearly right false *table* (`X5.md:1,49`). X4b tested none (`X4b.md:40`).
- MAPS1: cannot tell when nothing is shared (`research/assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md:107`). On paper, dropping wrong links is cheap once they can be listed (`research/designs/WHAT_TO_ASK.md:115`).

## The rivals: which have been faced
|rival|faced?|
|---|---|
|ordinary learned (pretrained) embeddings sort by structure|**no.** Loop V3 excludes any pretrained model (`HRLR_LOOP_V3.md:61`). Transformers trained from scratch (H3-E1, AX23) and Gromov-Wasserstein (X12, X14) are other rivals|
|likeness of wording|yes, in Lean: untranslated control (gate C), resemblance orders (LIVE1, LIVE2)|
|analogies memorised in pretraining|not faced; no pretrained model used|
|retrieval at equal budget|yes: gate C places, LIVE, X8 and D004 caches|
|extra capacity alone|partly: compute-matched H3-E1, wider baseline H2-E1|
|shared structure we generated ourselves|almost every positive is of this kind. Natural: Lean (one library), the formula list|

## Never built, only supplied, or failed (search words: pretrained, embedding, language model, LLM, second space, concept, analogy, correspondence)
1. **Never built:** a topic/structure space beside a model's word space, reading from it and writing back; relations between relations; next-structure prediction across topics.
2. **Never built:** the whole chain strip, find structure, match in another field unaided, use, translate back, check, reject.
3. **Never tested:** problems from really different natural fields placed by structure; an answer needing pieces from two or more fields; comparison with ordinary embeddings.
4. **Only with the key part supplied:** correspondence (X12/X14 pairs, gate C matcher), joining (X5), operations (H3-E1), translation (E-series).
5. **Failed in this form (do not reopen silently):** gate C matcher, gate R reduction, X17 A links, LIVE2 memory, slots over a vector, X8 fragments.

## Designed, not run or withdrawn
- `research/preregistrations/X4_draft.md` stage 1 (library: activate, test, reject, reuse): stage 0 became X4a; no library.
- `HRLR_COMPOSITION_NOTE.md`, `HRLR_DOMAIN_CHOICE.md` (discover a pipeline in one domain, reuse in symmetric SAT): not built; its own count says the gate likely fails at small size (:16).
- Loop V1 withdrawn; V3 "not to be built as written"; V4 stages 1-2 not opened. E005, E006 (`ROADMAP.md:111,113`, superseded). X13, X15 paused.
- `research/designs/COMPLEMENTARITY_CONFIRMATION.md`: fresh test of whether ways of searching complete each other; needs a download. Outline only.
- H3-S (a relational workspace added to a language model) is marked "not testable at AXIOM's scale" (`HYPOTHESES.md:160-163`, a file edited by another hand while this was written); it was never run.

## Same word, different thing
- SAME_MAP, BORDERS: maps of which method is cheapest at which *prices*, not maps of structures. LIFT, PAIRS1, ARRANGE1: joining rules for loops; about learning to discover, not HRLR (PAIRS1 recount: outcome 2, `research/reviews/REVIEW_PAIRS1.md:4`).
- "HRLR" in AX12-AX25 = the small 163-line network; in the 18 December notes = composing tools; in the loop designs = a learner with memory (`HRLR_BUILD_CHECK.md:33`).

## Not opened or only skimmed
Closed files and `research/directives/` not opened (LIVE2's verdict is from the roadmap). Most reports were read by their first lines; review files mostly not; F019, F023 barely. Structure-mapping literature (Gentner 1983) is listed as unread, access refused (`research/literature/prior_art_matrix.md:35`).
