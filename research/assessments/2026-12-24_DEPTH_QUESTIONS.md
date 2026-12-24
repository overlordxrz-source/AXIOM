# Do extra thinking loops add reasoning? Answers to Astra's questions (24 December 2026)
*[Questions](../directives/2026-12-24_ORDER_BLIND_AND_DEPTH.md). Task: 2 to 4 symbols from a group of 60 elements (A5) are shown at once; the network must give their product. Order matters. Details, withdrawn wording and raw files: [full reading](../../results/DING2/depth/READING.md). Reviewed by two fresh agents ([depth](../reviews/REVIEW_DEPTH1.md), [histories](../reviews/REVIEW_HIST.md)).*

**Short answer.** One loop does not lose the order. It has all the information and cannot do enough with it at normal width. Extra steps in a row are the cheap and dependable remedy; extra width can also work but costs more. It makes no visible difference whether the steps repeat one layer (loops) or use different layers (ordinary depth).

|question|answer|kind|
|---|---|---|
|Best score of a solver that ignores order|**.1637** with 4 symbols (2,121,835 of 12,960,000), .2739 with 3, .5417 with 2. Not .0417: symbols repeat, and the 24 orders give about 15 different products|exact, recomputed by a reviewer|
|Can one loop see and use the places?|**Yes.** With 3 symbols it is right in .98, far above .2739. A one-loop network three times as wide gets .18 to .42 with 4 symbols, above .1637 in all 10 cases. The narrow one's .08 alone would prove nothing, as it lies below the ceiling|registered data|
|Explicit marks for the place|With one loop: solved by 0 of 10. In the one network looked at, over half of the answers were one and the same symbol: it had mostly fallen back on guessing. With three loops: 3 of 10|registered data; cause exploratory|
|Loops, ordinary depth, width, equal budget|Networks that solve 4 symbols: one loop **0 of 10**; three times the training **0 of 10**; three times the width **0 of 10**; three loops **6 of 10**; three different layers **9 of 10**; symbols read once, then three loops **10 of 10** at 40% of the calculation of the last three|registered (DEPTH1), all four rules met|
|Do loops recover missing information?|**No.** Reading only once is the best arm|registered|
|Are extra steps necessary?|**No, only cheaper:** width costs about 2.5 to 10 times the calculation and is less dependable. One wide network built the cheap way reached .97, two others .79 and .20|reviewer and exploratory|
|Depth against length|3, 4, 5, 6 symbols took 1, 2, 3, 5 steps. Single networks, limited by training time: **no law**|exploratory|
|Beyond trained lengths; total work against depth|Trained on up to 4 symbols, right in .98 to 1.00 at 64, when the order of joining is **given**. Left to right (63 steps in a row) and in pairs (6 steps) do the same total work. The networks above have fixed places and cannot be asked longer questions|exploratory, 3 networks each|
|Practice chooses the wave|**Kept.** In 100 new networks each for steps of 1 and of 11, the strongest wave is 3, 4 or 5 times the practised step in 94. Explained by symmetry: practising steps of seven is practising steps of one with renamed symbols|exploratory and reviewer|
|Are the inner pictures causally interchangeable?|**Not shown.** I first thought so and withdrew it: an untrained smooth curve passes the same test better (.86 to .93) than trained networks (.33), and the renaming that works is forced by the symmetry|withdrawn|
|Does one history transfer better?|Not once practice is charged. Uncharged, well-set practice helped a related task (155 against 220 updates, 18 of 20 networks); half of its answers had already been seen|reviewer|

**Known already:** that depth can replace width, and that one layer needs width growing steeply with length ([sources](../prior_art/DEPTH_AND_HISTORIES.md)). Our part is the comparison at stated costs on one small bench.
**No support here** for the Vagalinski Conjecture or HRLR, and none against: the tasks with different steps are one task under other names.
**Next.** Which order of joining does a trained network use by itself? The test must first tell two networks with a known order apart, or it is dropped. After that: can a system find the arrangement that works beyond its trained lengths, instead of being given it?
