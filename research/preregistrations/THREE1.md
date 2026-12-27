# THREE1: does the hidden space tell a true link from a half one? (registered 27 December 2026, before any state was made)
**Founding question:** HRLR. The owner, 27 December, 16:23: "investigate whether a learned representation can recognize genuine, partial and misleading relationships cheaply enough to improve actual problem solving". This is the first half of it (recognise), with the cheapest signal there is: one inner state per text, made once.
**Nearest tried:** [READER1](READER1.md) and [HOLE1](HOLE1.md), different now: there the story had a hole exactly where half links differ from true ones, so nobody could tell them apart; here both texts *say* the rule. [INNER2](../../results/INNER2/NONE_LOOK.md) (relative against look-alike, 71 of 100), different now: three sorts of link and other texts.
**Why it matters:** [HINT_WORTH](../foundations/H1/HINT_WORTH.md): half links are the ones that make checking dear. If the space separates them, a proposed answer can be compared with the whole shelf at no cost and only fitting notes are tried. If it shows only the kind of place, then it can never be more than a sieve, and telling apart has to be done by trying.
**Competing explanations:** shared words; the space sees only the kind of place.
**Material** (all from HOLE1): questions A: 38 *near* notes (another trade, rule told, one *other* rule changed, so no true link is perfect); questions B: the 38 stories with the rule filled in. Shelf: 38 *far* notes from other fields that tell only the idea. *True* = same kind of place and same rule; *half* = same kind, another rule (2 or 3 a kind); *foreign* = another kind (34 or 35).
**Signals:** local model, step 29 (fixed since SHELF1), mean over the text; rival: shared words with the same treatment. Two readings of each: *each text by itself*, and *with the alternatives on the table* (what the sister rules have in common is taken out on both sides; that needs the list of alternatives, which a solver with several proposed rules has).
**Measure:** how often the true note stands before a half one (blind .5), mean of the 12 kinds, t 2.2. Four labels: A and B, each in both readings.
|label|when|what follows|
|---|---|---|
|TELLS TRUE FROM HALF|.65 or more, lower end above .5, and lead over shared words with lower end above 0|next: order a solver's own proposed rules by the shelf before trying them, on fresh stories, with the bill|
|..., NOT SHOWN BEYOND WORDS|the first two only|words do this job; the space is not needed for it|
|KIND ONLY (by itself) / NOT SHOWN (alternatives)|lower end at .5 or below, while true and half both stand before foreign|the space stays a sieve; telling apart by trying|
|NOT SETTLED|else|say so|

Beside, no label: true and half against foreign; true against *misleading* ones (foreign notes that share more words with the question than the true one does); the other steps.
**Power** ([log](../../results/THREE1/power.txt)): true links one spread above half ones: found in 98 of 100; half a spread: in 38.
**Forecast:** A by itself: TELLS (either form) .40, KIND ONLY .50. A with alternatives: TELLS (either form) .50, beyond words .30. True before misleading ones .75 or more in A: .65.
**Limits:** old texts, written from the rules by language models; one model; no solving here.

## Result (27 December 2026, 16:52; run and read once as registered, [score](../../results/THREE1/score.txt)): four times **TELLS TRUE FROM HALF, NOT SHOWN BEYOND WORDS.** ~~Not reviewed.~~ [Reviewed](../reviews/REVIEW_READER1_THREE1.md) 17:00: **established with caveats** (labels and numbers hold; sentences struck through below went too far).
114 texts, 15,972 tokens. Share of cases in which the true note stands before the other (blind .5):
|question|signal|true before half|less shared words|true before foreign|half before foreign|true before misleading|
|---|---|---|---|---|---|---|
|A near notes, by itself|step 29|.681 [.564, .798]|+.069 [-.115, +.254]|.925|.864|**.864 [.781, .948]**|
|B told stories, by itself|step 29|.653 [.557, .748]|+.035 [-.092, +.161]|.915|.879|.866 [.752, .979]|
|A, alternatives on the table|step 29|.688 [.512, .863]|+.007 [-.239, +.253]||||
|B, alternatives on the table|step 29|**.854 [.739, .970]**|+.160 [-.016, +.335]||||

1. ~~**Misleading links are mostly thrown out:**~~ Foreign notes that happen to share *more* words (two or three stems; none was written to mislead) stand behind the true one in 86 of 100 comparisons, but nearly four of the first six are still foreign and the *nearest* note is foreign in a third of the questions. The kind of place is seen well (.92), better than by words and by plain word vectors (+.10 to +.18).
2. **Half links are told apart only weakly** (.65 to .69) when each text stands alone, and shared words do about as well (.61, .62). Among the first six of 38: .79 true and 1.32 half notes.
3. ~~**With the alternatives on the table it gets clear** (.85 in B), but plain word vectors (step 0) give .80 there and shared words .69: *what helps is comparing the alternatives, not the depth of the model.*~~ For told stories, which differ *only* in the rule sentence, comparing the alternatives makes it clear (.85; still .875 when nobody says which notes are sisters). For near notes it does not help (.69 against .68, and .60, not above blind, without being told the sisters). A lead of depth over word vectors (.80) is not shown.
**Decision, as registered:** we go on with words for this last job; ~~the hidden space is not needed for it. It is needed for the kind.~~ that they do it *as well* is not shown (B: +.16 [-.02, +.34]).
**Forecasts:** A tells .40 yes; A with alternatives beyond words .30 no; misleading .65 yes.
~~**What it says about HRLR:** three sorts of link need three different things. *Misleading* ones: the hidden space, one look per text. *Half* ones: a list of alternatives compared with one another, cheap words suffice. *Whether the rule is true at all*: trying it. No single likeness score does all three.~~ **What it says about HRLR:** *two ways of comparing the same states did two jobs.* Each text against a background of other texts shows the kind; the proposals for one story against each other show the rule. Whether a rule is true was not tested, nor whether one score could do both.
**Next, not registered:** use it. A solver's own proposed rules are ordered by the shelf before the dear step (writing and running a program for each); counted is the whole bill until the true rule is found. A ceiling first: with six proposals ordering saves at most the five needless tries.
**Limits:** as registered; intervals over 12 kinds; four labels read, none corrected for that.
