# Review of KNOWN_PIECES section 6 (A) and SEEK1 (B), 27 December 2026
Scripts and logs: `results/PIECES_review2/`.

|point|verdict|evidence|
|---|---|---|
|A1 replay|PASS|all 8 outputs identical|
|A2 factor 800|PASS against memory|150 own worlds, depth 9: memory 728,154 (median 727,906), right view 839 (827); median ratio 856, 10-90% 685 to 1,072. No single world carries it|
|A3 rivals|FAIL for 800 as the link's worth|Depth 9: leaving places in random order 191,284; **two-ended search 17,566**; **finding which operations can be exchanged, nothing known of sums, 4,150** (facts read forwards only). Factors 219, 20, 5. Two-ended at depth 6: 6; at depth 3: 1. Beyond depth 3 none reaches the view. Used part by part the view needs only 119 looks|
|A4 bill|PARTIAL|List finder never gives up early; dropping hopeless views gives the same three in 1,050 of 1,050 worlds for 10,800 / 28,000 sums, not 35,748 / 103,068. A list "sum" is three multiplications, a direct "sum" one. Scoring places in the view is not billed. Also told: exactly three parts. 12 probes suffice|
|A4 "6 to 9 down to 3"|FAIL|Giving up early, the list pays at depth 6 in both sizes and breaks even at 5 (31 symbols). Direct at depth 3 pays in 71-84% of worlds, with scoring billed in 33-35%; always from 4. Against two-ended search the list never pays up to 9, direct from 5 (7 with scoring)|
|A5 control|FAIL, too easy|Harder: amounts depending on other parts, or two parts moved by the same amount: claimed in 200 of 200 without independent parts (the view still helps). One of 12 operations moving two parts: claimed in **0 of 200**, though the view is there and pays (40,552 to 190)|
|B1 counts|PASS|own code: 0, 2, 4, 7 of 8, spoiled 3, none wrong; same machines, shelves, text|
|B2 timing|PASS|registered 18:55:38, tasks made 18:55:50; amendment committed 19:05:02, repeat made 19:05:03. Message in 8 of 8 spoiled tries, 0 of 16 later, 0 of 142 earlier. Repeating all 8 was fair: 3 and 2 both read UNDECIDED; at 3 *placebo* would have run too|
|B3 split|PASS|11, 12 fixed addition; 13 to 18 both notes; machine 16: 15 of 16 entries read|
|B4 p values|PASS, wrong test|all five replay. Same machines, so paired: form against nothing .016, against *habit* **.063**|
|B4 other day|PASS, exploratory|same model and client; 5 of 8 "nothing" tries lacked the ban on help (none called it)|
|B4 "speaks against"|PARTIAL|below|

**"Speaks against".** 0 of 6 *opened* is right (upper 95% limit 39%), but the question was *finding*. The link was found once in the clean arm (16) and twice in the spoiled one (13 opened, 17 named): 3 of 12 against 5 of 6 with the form (p = .04). The result section omits that the more strongly urged arm opened one of the six. Not all looked: of the other five clean tries two (14, 17) tested only whole notes, one (15) only fixed additions, two (13, 18) joined notes *one after the other*, the wrong sort. In *pointer* 13 the solver's program printed the true pair as fitting; it overlooked it.

**Verdict A: established with caveats.** The saving against memory and both finders' success hold; 800 as the link's worth, borders and control do not.
**Verdict B: established with caveats.** Counts, timing and UNDECIDED stand; the interpretation is too strong.

**Change**
- "saves a factor of about 800": add "against memory; 20 against two-ended search, 5 against exchangeability".
- "breaks even at depth 6 with 31 symbols, and loses in the other two rows": withdraw.
- "moves that border from depth 6 to 9 down to depth 3": from 5-6 to 3-4, against memory only.
- "nothing claimed in 500 worlds without parts": "with changes by pure chance"; add the exception failure.
- "Every shown symbol is a sum of all three hidden parts": untrue in 24% / 16% of worlds.
- "every bit of knowledge about the link seems to help": without *form* the trend rests on the two fixed-addition machines (other six: p = .11).
- "probably more than the *habit* sentence (p = .04": paired .06.
- "What it speaks against": "weakly; it found the link in 1 of 6, and not every try looked".
