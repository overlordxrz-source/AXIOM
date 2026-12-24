# Different inner solutions: interchangeable? Better for new questions? (25 December 2026)
*Registered part: [BLOCK1](../../research/preregistrations/BLOCK1.md), 36 new networks, run once ([reader output](block1_read.txt), raw files `block1/` committed before scoring). Exploratory: `carry/`, `block/`. Reviewed by a fresh agent: [report](../../research/reviews/REVIEW_BLOCK1.md), [its programs and output](block1_review/). Numbers and B1a confirmed, headline withdrawn; corrections struck through or in italics.*

**Short answer.** Networks that solve the same task equally well can hold it in really different forms. A linear translation from one form to another did not work, ~~and the form decided whether a certain new question was learned at all, although every network had the information needed.~~ *Withdrawn after review.* **The form decided how fast a certain new question was learned (with a new linear output layer), not whether.** *At the registered step size block 3 did not get there within 3,000 updates; at a ten times smaller step 6 of 7 did, in 6,980 to 17,590. A table of 60 entries behind the old answer solves it at once from any form.* There is no evidence of a form that is best in general.

## 1. The forms
A5 has four basic building blocks in which a complete solution can be written: 3, 3', 4 and 5 (irreducible representations). 3 and 3' are the same under a symmetry of the task; 3, 4 and 5 are not. Measured with the exact projectors ([program](../../experiments/ding2/blocks.py)): ~~the final state of a network lies~~ *the class means of the final state (one mean per product) lie* almost always in **one** block (.9 or more). *The product explains only .30 to .44 of the state's variance; 2 of 18 solved networks were mixed.* *Known:* networks choose different blocks from run to run ([2302.03025](https://arxiv.org/abs/2302.03025)).

## 2. Can one network finish another's work? (exploratory)
A linear map translates the inner state; it is fitted to the state itself or trained on the answers. 14 pairs of solving networks *(ordered pairs from only 6 networks, translated after steps 0 to 2, none in block 5)*: **3 of 3 pairs with the same block** work at least in part (.15, .21, .59 before the first step), **0 of 11 with different blocks** (.02, chance). Same route or different route (ab first, bc first) did not matter for this. ~~For a least-squares linear map this is forced by mathematics (Schur's lemma).~~ *Forced only after the last step and for exactly pure, different blocks; here it is a measurement. A curved translator works after step 2 (.99 to 1.00), but equally well into an untrained network, so it says nothing about a shared form (reviewer).*

## 3. New questions (registered)
The block was given at the start by projecting the starting codes; nothing was held fixed. All 36 networks kept it. New question **5pt**: where does g = abcd send one of 5 points (lives in block 4). **6pt**: one of 6 points (block 5). All weights free, new output layer.
|start in|learned abcd|then 5pt (.95 within 3,000 updates)|then 6pt|
|---|---|---|---|
|block 3|12 of 12|**0 of 12**|10 of 12 (410 to 2,510)|
|block 4|7 of 12|**7 of 7** (40 to 90, one 640)|3 of 7 (1,120 to 1,410)|
|block 5|3 of 12|1 of 3 (1,710)|3 of 3 (10, 980, 1,440)|

- **B1a, 5pt faster from block 4 than from block 3: yes** (exact rank test, p < .0001).
- **B1b and B2, comparisons with block 5: undecided.** Only 3 block-5 networks learned abcd, the rule asked for 4. So "no form is best for both questions" is **not shown** as registered.
- **The information was there.** A table of 60 entries behind the network's own answer solves both new questions at once, right in .98 to 1.00 for all solved networks. *A small learned layer behind the 60 answer scores gets there in 10 updates from either block.* *This is also the strongest rival: whoever may use a table needs no further training.*
- At the larger step size (.003) block 3 learned 6pt in only 2 of 12, block 4 never. How retraining is done matters a lot. *That should have warned us: the retraining was tuned for no block.*
- *Reviewer, exploratory:* block 4 stayed ahead under every variant with a new linear output (15 to 37 times faster where both arrived, two pairs with the same start). Trained on 5pt from scratch, without short questions, block 4 learned in 2 of 3 starts and block 3 in 0 of 2: the starting codes alone already favour block 4. 3 of 5 block-4 networks that had not solved abcd still learned 5pt.
- *The reader stopped on a formatting error at the first call and was repaired; the rules are unchanged (commit after the raw data).*

## 4. By-product: the starting block largely decides whether learning works
12, 7 and 3 of 12 (block 3 against 5: p = .0002, forecast at 75%, not a registered rule). It explains earlier unexplained failures only in part: 3 of 5 failed METHOD1 networks with left practice sat in block 4 or 5 (forecast at least 4, missed).

## 5. What it means, and what not
- *Answer Geometry:* for this one task: equal answers, different inner forms, and the form decides ~~what can be learned next~~ *how easily a new question is learned, for a given way of retraining*. That is the kind of effect the idea speaks of; it is one group, and the new questions were **chosen to fit a block**.
- *Not shown:* a form that is better in general; that a system can choose its form; HRLR; the Vagalinski Conjecture.
- *Practice route and block are two separate choices.* Practice set the route (METHOD1). The block came from the starting numbers.
