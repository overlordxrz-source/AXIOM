# Review: numbers from other people's papers in the HRLR assessment (25 December 2026)

**Reviewer:** a fresh agent that wrote none of it. **Method:** I fetched each arXiv PDF, turned it into text and read the tables myself. Pages are PDF pages. "Mine" marks my own reasoning. No page refused.
**Files:** `ASSESSMENT.md` (A) as it stood at 16:12, line numbers from then (it was edited while I worked), and `LITERATURE.md` (L).

## Verdict
**Nearly all copied numbers are right. Several readings of them are not.** One number is wrong (L27). One source is a reply to objections, not an objection (A23). One study is used for a point it does not support (A77). One fact about who did what is missing (A25). And the comparison that test T1 wants has been published inside mathematics; it bears on T1's stop rule.

## Must change
1. **A77, Relevant or Random (2404.12728).** Claimed: relevant examples did worse than "random correct ones", as support for "far relatives do not help to solve". The clause itself is right: 52.4 against 56.3 and 56.4 for fixed random examples checked by hand (Table 8, p. 7; the same on four more models, Table 9, p. 8). The use made of it is not:
   - The relevant examples were *near* ones, self-made problems of the same kind. The study has no far relative.
   - They were less often correct: 62%, against 72 (not applicable) and 86 (random), 50 checked by hand (Table 5, p. 6). The authors name correctness as the key factor.
   - With corrected answers they were level on the easy set (75.2 against 75.6 and 75.6) and *ahead* on the harder one (44.4 against 41.2 and 40.0; Table 7, p. 7; no error bars).
   - On the other side: checked biology examples did as well as checked maths examples on average (Table 8), and the authors conclude that relevance does not matter. But those sets were fixed, not chosen per question.
   So it speaks against *self-made, unchecked near* examples. L67 already says that correctness mattered; A77 dropped it.
2. **L27, Cross-Pollination Retrieval (2610.25678).** Claimed: with ordinary training pairs ".13 at most". That is the smallest model only. The means are up to .127, .188 and .288 for the three models (Table 15, p. 32). The conclusion survives: .288 is still far below .70.
3. **A23, "objections are still being discussed", link 2611.37492.** This paper is not an objection. It tests one (by Nielsen) and rejects its reasoning: "This paper rebuts an argument for invalidity" (p. 8). It is a draft without peer review, did not examine all points of the critique, and says it is not a certification of the proof (p. 1). Name it as a reply.
4. **A23 to A26, the Riemann case: the model's part is missing.** A25 says the human names the analogy as his own. True (2612.09198, p. 7). But the same paragraph says that the suggestion to take a chain of about root X lifts *came from Claude*, and that the author's note singles this out as the astonishing line. 2612.00887 reports the same (pp. 8, 13). The chain is what imitates vanishing to high order, so the model is credited with a part of a *repair* (mine; the papers do not say who first thought of theta lifts). "They do not examine the model" is true, but alone it misleads. Also left out: this step (G31, repeated lifts) is one of the 3 of 58 for which *neither* a whole earlier use *nor* a derivation from earlier parts was found (p. 4, p. 21). That fits the author's inference in A26. Both papers rest on the human author's own account.
5. **A40 (T1), A77 and L98: the comparison exists inside mathematics.** Two papers compare solving with a structurally similar, a look-alike and a random example:
   - 2411.16454, Table 2, p. 4: random 18.6, look-alike 27.6, same structure 34.3 (0.5B); 66.3, 72.8, 74.4 (70B). L28 leaves the random arm out.
   - 2606.13680 (not in L), Table 3, p. 8: ordinary embedding 38.5, retriever trained on shared solution strategy 47.4. Swapping in a random example of the same problem type at test time: 37.6. No example at all: 43.3 (Table 1, p. 6). A language model judged "shared strategy", and only between problems of the same coarse type (p. 5), so these are *near* relatives.
   - **This touches T1's stop rule.** In that paper the good example, merely handed to a solver not trained to use examples, made it *worse* (43.3 to 37.7; Table 4, p. 13). After training with examples it helped (47.4). A40 rightly says "with this solver" and has a near-relative arm. What is missing (mine): that arm must be *seen to help* before a "no" for the far relative may stop the line. Otherwise a failed T1 may only mean "this solver cannot use examples".

## Should change
6. **A5, A20: "by how they are built", "the right far relative".** The labels are thinner. A right answer is a paper that the authors *cited*, that shares no topic label, and for which a language model found at least two matching objects and one shared relation and judged it usable (pp. 4 to 5). About 20% come from the *same* field; 45% differ at the top level (p. 6). Better: "ideas usable from another topic". L82 "checked by people (.84 to .92)": it was *one* person, an author, on 100 items; the figures are kappa (Table 4, p. 23). A trained space could also learn "looks like a method paper"; I found no control for that (mine).
7. **A20, "best ready-made address .26"** holds for the question as written. If a language model first drafts an imagined answer text, plain *word overlap* reaches .44 without any training (HyDE with BM25, p. 8). T2 needs this cheap rival.
8. **A76, .81 against .70.** Right, but not "reading pairs" against "a place" alone. The reader is a different, general language model; it picks from lists of about 20 and then scores ten singly, 20.2 calls and $0.071 per question (p. 27). "Cost not compared" is true, but the paper does state it. L105 already warns that the budgets differ.
9. **L106, "help from structure shrinks as models grow".** True against look-alikes (6.7, 6.4, 3.2, 2.6, 1.6 over the five sizes). Against random examples it is 15.7, 19.5, 8.1, 9.1, 8.1 (my subtraction): it halves up to 3B and then stays at 8 to 9 points. L68 also leaves out the main result of 2604.05396: examples from *other* test sets helped *more* as models grew. Harmful directions with embedding search: 13 of 25 at 4B, 5 of 25 at 27B (Table 1, p. 4; first count mine, second also in the text). That study has no random-example arm, so it does not show that structure is the cause.
10. **L38, L104, Transfer follows approach (2610.00331).** Numbers right. "Ordinary models already use it" is too strong: this is transfer *after fine-tuning*, and the paper says the result does not identify the inner mechanism (p. 9). Only the *questions* were compared for likeness, not the worked solutions the models were trained on. I found no arm that shares neither topic nor method.
11. **A23, 48 of 58.** Right. Add that the steps were picked in hindsight, that familiar techniques were easier to pick and match, and that an older rule gives 44 (pp. 3 to 4). No blind raters. 803,528 of 807,003 formal declarations have no assignment (p. 12).
12. **A6, "nobody was found to have joined".** The nearest case is in L58 but not in the assessment: 2605.11258. There a model finds the far field itself, and four of its ideas were built and scored on outside tests, some with best results (pp. 7 to 9). What is missing there: a rejection step, and a test that the analogy, not the coding agent, made the gain. One "promising" idea per problem was chosen; the choice is not explained.
13. **A50, renaming.** ContraCode does train on renamed variables: right. But renaming with *solving* as the measure exists too, for school maths: 2411.16454 trains on problems rewritten with other names, numbers and wording and the same graph (37.1 against 33.7 untrained and 39.2 with labels, Table 5, p. 8). In ContraCode's own test, leaving renaming out cost least: 52.65 to 51.94% (Table 6, p. 9). That is a warning for T3.
14. **L39, Emergent analogical reasoning (2602.01992): "needs an explicit translate token".** Wrong for the version I read (v5). Without the token it still emerges, at lower accuracy (Appendix Q, p. 28).

## Table
|number in our text|in the paper|verdict|
|---|---|---|
|26 fields, 1,300 questions, 151 candidates, 10,573 pairs|same (pp. 1, 6)|right|
|chance .07, best ready-made .26|.07; .26 for two single-vector embeddings (Table 2, p. 7)|right|
|.12 to .50, .17 to .69, .25 to .70|same (p. 7; Table 10, p. 29)|right|
|.13 at most with ordinary pairs|.127 / .188 / .288 (Table 15, p. 32)|**wrong for two of three models**|
|reading model .81|.81; another model, not an embedding (Table 2)|right|
|left-out areas .12 to .33, .13 to .50|same, small model; the 4B model .16 to .54, .18 to .72 (Table 17, p. 34)|right|
|left-out areas really unseen?|pairs with question *or* answer there were removed; the fields of false examples were not checked (p. 34)|essentially yes|
|.69 to .49 without hard false examples|.689 to .487; the 8B model .700 to .444 (Table 18, p. 35)|right|
|labels by a language model|three OpenAI models; the reader is from another maker (MiMo)|right|
|whether the idea solves anything was not tested|only finding is tested; "solves a query" there means "ranked high" (p. 34)|right|
|10.8 points, 8.2 to 16.2, 20 of 20, second set 14.3|same (pp. 1, 6); 40 of 40 over both sets|right|
|only mathematics; problems and labels by models|yes (p. 5)|right|
|71.5 against 75.1 to 76.3; all six models|same (Table 2, p. 5; Table 9, p. 8; Table 15, p. 14); six models on one set only|right|
|63.2 against 56.4 to 61.7|same for the random arms; "not applicable" had 61.9 (Table 1)|right|
|48 of 58; 7 of the other 10; whole still conditional|same (pp. 1, 4, 13)|right|
|dictionary; analogy, not part of the proof|"heuristic ... an analogy and not a statement of the Lean source" (p. 7)|right|
|theta lifts for multiplicity; one finite set; correction per pair|same (pp. 7 to 8); the paper adds that it is not known whether the correction must vary|right|
|"shows two holes"|Banks says it "ends at the Frobenius map"; the other gap is from the author's note|minor|
|"the Lean organisations certified it"|they *reported* that the statements are the standard ones and that the Lean kernel accepts the proof (2611.38669, p. 1; also 2611.37492, p. 7; both second-hand)|minor: say "checked"|
|2611.38669|not cited in A or L; first page read, nothing to correct|-|
|34.3 / 27.6 and 74.4 / 72.8|same (Table 2, p. 4)|right, random arm missing|
|67% and 86%|same (Table 3, p. 17); four raters, 50 pairs, weak agreement on the 67% (kappa .155)|right, weak basis|
|83%, up to 38%|82.9% (p. 6); 38.1% *of those still wrong after a first repair* (Table 1, p. 5)|right, minor|
|.666 against .667; up to +12.3|.6658, .6671 (p. 15); +12.3 (Table 1)|right|

## Own search (five short queries, general words only)
- 2510.13905 varies how similar the example is and mentions examples from the wrong field. I read it only in part; a word search found no random arm.
- Near relative against look-alike and random, with solving: **yes, in mathematics** (point 5).
- *Far* relative from another field against both controls, with solving: **not found**. This gap still stands.
- A separate structure space against an ordinary one of equal size, for finding or using analogies: **not found**. Five queries prove little.

## Not checked
All other rows of L (excerpt-only sources, the psychology papers, HOL4, BRIGHT, MathNet, ARC Prize and more); the new OEIS passage in A66 to A70; the author's note and the Lean organisations' statement themselves; the mathematics of the proof; whether any of these preprints is itself correct. Our own numbers (gate C, H3-E1) were not part of this task.

## Follow-up: the author's edits as they stood at 16:18
The author corrected A and L while I was still writing, partly from an **earlier draft of this file**. In that draft I had gone too far in two places, and both were copied. Points 1 to 5, 7 and 10 to 14 are taken up in substance, 6 and 9 in part (A20 still says "the right far relative"). I saw the changes as a diff and did not review the new text in full. Still open:
- **My error, copied into A (section 7, row 2):** "a much larger model". I have no source for its size. Write "a different, general language model"; about 20 calls per question is right.
- **My wording, copied into A (section 3):** "credited with a key part of a *repair*". The papers credit the model with the *length* of the chain only. "Repair" is my reading; mark it so.
- **A (section 7, row 3) and L67:** add the other side, which my draft had left out: checked random *biology* examples did as well as checked random maths ones (56.4 and 56.3, Table 8).
- **L68:** the result that examples from other test sets helped more as models grew is still missing.
- **L82:** "checked by people" is still there; it was one person, an author, on 100 items.
