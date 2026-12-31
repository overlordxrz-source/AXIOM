# JUDGEROOM: how much can a system gain by judging connections better, and what improves the finder itself?
*Added after the run: points 1 and 3 of the argument are corrected in the [reading](../../results/JUDGEROOM/READING.md) (the ceiling holds for filtering only; s/(s + n) is no law). The text below is unchanged.*
Registered 31 December 2026 (Windows PC, branch pc2/start), before any deciding world was run. Question: learning to discover (H2: "can a system learn which connections are useful, and improve the way it judges that?"). By Claude.

Nearest tried: [HINT_WORTH](../foundations/H1/HINT_WORTH.md), different now: that note has the bill of one link for a finder of given quality; here the finder *learns*, on its own finds, and the question is how far that can go and what goes further. LOOP (order by experience, no gain from links between laws), X8 (a library made discovery dearer) and PAIRLEARN (bounded total cost of learning a fixed pairing) are the nearest tests. The wipe test is a different question, was stopped, and is not touched here.

**Why this one.** Of our tests of learning to discover, 17 say no and 4 yes, and nobody had worked out how much there is to gain. If there is a ceiling, it explains part of that and says where to look instead. If the forecast is wrong, better judging has more in it than I think, and those failures need another reason.

## The argument
Proposing a connection costs g, refuting a false one b on average, proving a true one k; one in 1/p is true. Price per find: **k + g/p + b(1-p)/p**. A judge who picks what is checked can only remove the last part. So:
1. **Ceiling.** Even a perfect judge leaves k + g/p, for ever. (Arithmetic, cannot fail; how much room that is in a real engine is an open number.)
2. **Judging better how to judge** (experience from other worlds) can only save what learning inside a world costs, so its gain fades with the number of finds.
3. **To go below the ceiling the check itself must get cheaper.** A system can learn a short check: the few cases that refuted every false connection it has met. Such a check is wrong sometimes. Leave out one false connection seen: it slips through only if it was needed for the list. At most about s of the F false ones seen are needed (s = length of the list), so a new false one slips through with chance about s/F, and among the accepted the wrong share is about **s/(s + n)** after n finds, whatever p is. (Sketch; exact only for lists that do not change when an unneeded case is left out. Known relatives: sample compression, counterexample-guided search. No claim of novelty.)

## The engine ([engine.py](../../experiments/JUDGEROOM/engine.py))
A connection = two random terms over three operations on a small number world that always give the same answer. The engine proposes (price 1), describes how the pair is *written* (24 plain descriptions, their opposites, all joinings of two or three: 17,344), checks on assignments in random order (price 1 each), proves by trying all. Rules, after 3, 10, 30, 100 finds made without a judge:
- **naive**: the description with the least price so far; **plain**: the same among single ones;
- **experienced**: naive, but starting from the finds of six other worlds, counted as 10 finds;
- **short check**: the learned list; rival **random short check** of the same length; and experienced + short check.
Judged on the other half of each world. Descriptions, operations and prices are supplied by me; which descriptions and which cases matter is found by the engine.

## Practice ([practice.log](../../results/JUDGEROOM/practice.log), six worlds)
Price without a judge = 1. Perfect judge .68. Naive 1.25 / .89 / .81 / .79; experienced .83 / .82 / .80 / .79 after 3 / 10 / 30 / 100. Experienced + short check .36 / .34 / .33 / .33. Learned check wrong in 52 / 23 / 9 / 3%, foretold 50 / 27 / 13 / 5%. Tried on practice and dropped: trusting only descriptions whose evidence exceeds the log of their number (no better). First log kept.

## Deciding: twelve new worlds with other sets of operations (listed in the program; single operations recur), once. Ranges draw worlds again.
1. **Experience from other worlds helps early and fades:** HELD if naive minus experienced is above 0 (95%) after 3 and after 10 finds and its upper limit is at most .02 after 100. FAILED if after 10 the upper limit is below .02, or after 100 the lower limit is above .02. Else OPEN.
2. **The cheaper check goes below the ceiling of all judging:** HELD if experienced + short check minus perfect judge is below 0 (95%) after 30 finds, with at most 10% wrong on average. FAILED if the difference is above 0 (95%) or more than 20% are wrong. Else OPEN.
3. **The error law:** HELD if the mean wrong share of the learned check after 10, 30 and 100 finds lies each time between .4 and 1.1 times the mean of s/(s + n), *and* a random list of the same length is worse (95%) after 30. FAILED if it lies above 1.5 times at any of the three, or the random list is no worse (upper limit below 0). Else OPEN.

**Forecasts.** 1 HELD .75. 2 HELD .85. 3 HELD .65 (both halves). Mean room for a perfect judge: price between .6 and .8 (.7).

## What it cannot show
Links between scientific fields; worlds where proofs cannot be shortened; descriptions the system would have to invent rather than join. A shorter check trades certainty for price: it finds, it does not prove. The prices are mine, so the size of the room is a property of this engine; the shape is what is tested.
