# ORIGIN1: what makes a practised network fast or slow, and does an ordinary setting repair it? (registered 24 December 2026, before any run on these starts)
**Background (all exploratory, on starts 201 to 224 and 401 to 412).** World and program as in [CROSS1](CROSS1.md), whose verdict "undecided" stays. The other account found: noise of one part in a million *before* practice moves the time of the jump up to sevenfold; exchanging the optimiser's memory (the remembered squared gradients of AdamW) between twins exchanges the time. Added this evening:
- **The accident is the moment at which practice is cut off.** In practice the loss jolts now and then. A jolt fills the memory, afterwards it fades by .73 (log2) per 50 updates, as the forgetting rate .98 says. Network 212: stopped as registered, memory 1.6, time 4,300; stopped 50 to 300 updates later, memory 7.1 fading to 3.5, time 600 to 750.
- **What a full memory does:** it holds the old weights back for some hundred updates, while weight decay goes on shrinking them. Hold without shrinking does not help (211 and 409: never within 2,000). Shrinking without hold does: old weights multiplied once by .3, all five known hard and easy states at 250 to 700.
- **So the ordinary suspect is the size of the weights,** known to move such jumps ([note](../prior_art/JUMP_TIMING.md), rival 1; shrinking a pretrained network before new training is a published trick). Then a plain stronger weight decay should do as well: 4 instead of 1 gave a median of 400 on 401 to 412.

**Design.** Fresh starts 501 to 540, question set 21, one order. Each start is practised twice (steps of one), the twins differing by noise of one part in a million put on before practice. 13 direct runs per start, cap 2,000 updates, time = first look (every 50) with 95% on unseen questions: twins with their own memory (2) and with each other's (2); fresh optimiser (2); memory set to size 6 (2); fresh optimiser and old weights times .3 (2); fresh optimiser and weight decay 4 (2); no practice, weight decay 4 (1). Doses were chosen on 401 to 412 and are frozen. **Slow** = later than 1,500 or never. Unit: the start.

|question|rule|
|---|---|
|**Q1** does the time follow the memory or the weights?|only starts whose twins differ at least twofold; in each, is the memory's part of the 2 x 2 exchange larger than the weights'? One-sided sign test, p at most .05. Fewer than 6 such starts: undecided|
|**Q2** memory set to 6 against own memory|fewer slow runs; one-sided sign-flip test over starts, p at most .0125|
|**Q3** old weights times .3 against fresh optimiser alone|same|
|**Q4** weight decay 4 against fresh optimiser alone|same|
|**Q5** does practice still pay when both sides have weight decay 4 and practice is charged by calculation (one practice update = .191 of a direct one)?|cheaper in more starts; one-sided sign test, p at most .0125|

Secondary, no verdict: decay 4 against the other two repairs; restarting with another twin after 1,000 updates, all charged. *Not charged anywhere: the search for the doses on 12 development starts (about 150 runs).*
**What it cannot show.** Nothing about large models; one world, one size of network. A repair by weight decay would be ordinary tuning, not a system steering its own learning.
**Stop.** One run. If the program fails for a start, all of its runs are repeated once.
