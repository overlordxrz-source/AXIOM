# Independent review of READER1 (A), THREE1 (B) and WHO_IS_THE_PARTNER (C) (27 December 2026)
Reviewer: a fresh agent that produced none of this. Own programs and outputs: `results/THREE1_review/` (`a.py`, `b.py`, `b2.py`, `b3.py`, `c.py`, `c2.py`, each with its `.txt`; own word measure, own ranks). The language model was not run again: raw values of READER1 and the kept states of THREE1 were taken as they are. Intervals: 12 kinds, t 2.2, unless said otherwise. My extra looks are exploratory.

**Verdicts.** A: **established with caveats** (labels and numbers hold; the count of half links is arithmetic of the material; three sentences go too far). B: **established with caveats** (four labels and all numbers hold; "three sorts of link need three different things" is **not supported**). C: **established with caveats** (proof, table and policy hold for exact signatures; the paragraph about HRLR claims more).

## A. READER1
|point|verdict|evidence|
|---|---|---|
|Labels read as registered|**PASS**|Criteria and program unchanged since `8f0d65d6` (only lines added). Small: the title says "before any reading", the commit message says the reading had started a minute before.|
|Main numbers|**PASS**, one part NOT RUN|From the raw file: less surprising .674 [.548, .799], says yes .546 [.440, .652], both .654 [.573, .736]; rule .718 / .721; sisters .806. Step 29 from HOLE1's kept orders: .835 (published .824, other centring). NOT RUN: the exact gain -.010, its states were outside my limits; with ranks instead I get -.020 [-.057, +.017], same reading.|
|Interval beside .718|**PARTIAL**|+.221 and +.052 belong to the row *sister rules not taken off* (.721), not to .718. The label is the same either way.|
|"Reading together was worse than comparing apart"|**PASS**|Step 29 (ranks) less both reading signs +.18 [+.10, +.27].|
|"In the inner state and not in what it says"|**FAIL as worded**|(1) The model answered *yes* to **all 456** pairs of story and far note (mean log odds +2.2); only small differences between its yeses were scored. (2) One wording, no control that this model can answer such a question at all. (3) Its own predictions, the other thing it "says", do see the kind (.674, above blind). (4) Step 29 had been picked in earlier work, the question had not.|
|Among sisters .806, "that part was shown"|**PARTIAL**|Above blind: yes. Beyond shared words: not with the same treatment. With sister rules taken off, words get .694, lead +.11 [-.08, +.30]. The log's .514 for words has no such treatment and counts ties (28 in 100) as losses; ties as halves give .635. Without taking off on both sides the lead is +.135 [+.042, +.229].|
|"The right one shows only when a candidate answer is on the table"|**FAIL as a finding**|All versions of a story are the *same text* here, so any signal made from story and note is right about sisters in exactly .5, by construction. And the solver of HOLE1 also had the observed number, which does differ between versions; the model here was not given it.|

**The count of true, half and foreign.** Numbers **PASS** (.61 / 1.26 / 4.13; words .26 / .55 / 5.18; lot .16 / .35 / 5.49; 41 and 36 cases). Sentences **FAIL**:
- *"Two in three fit only half"* and *"brings true and half forward by the same factor"* are not findings. Every story has 3 (two have 4) versions and one unchanged text, so of the notes of the right kind 1 in 3 or 4 is true **whatever finder is used**: half share .68 for step 29, .68 for shared words, .69 by lot. The finding is only: 1.87 notes of the right kind among six instead of .51.
- *"Half links gave nothing and took nothing"*: 36 cases, 5 kinds, difference .00 **+- .37**; 5 cases gained, 5 lost (land 1.00 to .57, tank .33 to .67). Neither help nor harm of up to a third is excluded. The two groups also differ in difficulty (.61 against .27 without any note), and in 32 of the 41 cases "with a true one" a half one was in view too.

## B. THREE1
|point|verdict|evidence|
|---|---|---|
|Registered before the run, labels as registered|**PASS**|Program unchanged since `a4de3190` (16:51:09); states and score 16:52. All four labels come out the same.|
|Main numbers|**PASS**|All rows recomputed to the third digit, own word measure included.|
|Blind value, leak by taking out what sisters share|**PASS**|Random vectors, 400 draws: .501 (alternatives), .503 (alone), also with a common part for each kind; a label "TELLS" by accident in 1.5 and 1.3 of 100. Shuffling which sister is true: mean .500; p = .0015 and .010 (A alone, alternatives), .0002 and .0002 (B).|
|Centring|**PASS with a condition**|Means, spreads and each note's mean closeness taken from questions of *other kinds only*: .930 and .876 (A), .914 and .845 (B), so nothing leaks. **But it is not "one look per text":** plain closeness of the two states gives only .65 and .60 for the kind and .58 and .56 against misleading notes. A set of other questions and the shelf are needed as background.|
|Taking the common part out on the **shelf** side|**PARTIAL**|That needs to be told which notes are sisters; a list of proposed rules does not give it. Done on the question side only: A .597 [.436, .758], **no longer above blind**; B .875 [.783, .967], holds.|
|"With the alternatives on the table it gets clear"|**PARTIAL**|True for B (+.20 [+.06, +.34] over alone). In A nothing is gained (+.007 [-.169, +.182]). In B the stories of a kind are word for word the same except for the rule sentence, so this isolates that sentence.|
|"Misleading ones are mostly thrown out"|**PARTIAL**|Pairwise .86 is right. But (1) these notes were not made to mislead: they share 2.4 to 2.6 word stems with the question, the true one 2.7 to 2.9. (2) They are a quarter to a third of the foreign notes; 7 or 8 questions have none. (3) Against the one foreign note with most shared words: .78 [.61, .95] and .79 [.62, .97]. (4) 3.9 and 3.7 of the first six are foreign (at least 2.8 must be), and the *nearest* note is foreign in 37 and 34 of 100. The words' .21 is low by selection and no rival; the fair rival is step 0: lead +.19 [+.08, +.31] and +.22 [+.12, +.32], so depth does help here.|
|"Words do this last job", "cheap words suffice"|**FAIL as worded**|"Not shown beyond words" is not "words do as well": B, alternatives, +.160 [-.016, +.335]; words in A, alternatives, are not above blind themselves ([.487, .875]). The .80 is from step 0, the model's own learned word vectors, not from shared words (.69).|
|Rule told nearly in the words of the note|**PASS**|Several notes come close (*news, walk, stock, fund*). Without news and walk: alone .717 and .667, alternatives .658 [.447, .869] (A) and .892 (B). Rule sentence against note by shared words alone: .667.|
|"Three sorts of link need three different things"|**FAIL**|The same states at step 29 do best at two of the three in B (.87 against misleading, .85 true against half); what changes is the comparison, not the thing. The third (is the rule true at all) was not measured here. That no single score can do all was not tested. After the common part is taken out the kind is largely lost (true note among the first six of 38: .82 falls to .53, A .79 to .26), so two *steps* are supported: first kind, then alternatives.|

## C. WHO_IS_THE_PARTNER
|point|verdict|evidence|
|---|---|---|
|Least|**PASS**|Sound. One line is missing: the readings of the other problems are independent of 1 and 2 in both worlds, so they cannot help to show the difference; then step 2 and 3 of PARTNER_UNSURE apply to problems 1 and 2 alone. Own exact count (ranks modulo a prime, all sets): 10, 11, 12 readings: 0 plans; 13: 64; told who: 0, 8, 338, 1,348, as published.|
|Program does what its text says|**PARTIAL**|`pool.py` says "whichever pair is the true one, or none" but tests only *none* beside the pair. With the other two pairs tested as well: the same 64.|
|Policy, table, 430|**PASS**|11 / 13 / 15, 694 / 697 / 700, 100*4 + 3*10 = 430; no loss if nothing is shared; 7 times 300 games.|
|"Nothing depends on the length of the list"|**PASS for readings, exact equality, no half partners**|The extra is r for every m. So is the *gain*: one pair saves 13% of the bill for 3 problems and 0.4% for 100.|
|"Not knowing who costs nothing on top of not knowing whether"|**PASS**|It is *whether* that costs: if a pair is certain and only *who* is unknown, all 8 cheapest plans (11 readings) still work in the world they are made for. The table leaves this case out.|
|"It pays whatever the length of the list"|**FAIL for a learned space**|It rests on exact equality. With an error in the signature false meetings grow with the number of *pairs*: error of a thousandth of the spread: 10 false meetings among 100 problems, 1,200 among 1,000, 120,000 among 10,000. The project's own SHELF4 has the notes at place 116 of 4,000.|
|"HRLR in the owner's sense is the first"|**PARTIAL**|By the project's own definition HRLR also *tries* links and rejects false ones; the signature is the finding half. (The owner's messages were outside my limits.)|
|"What share of the close ones share only half"|**PARTIAL**|Good question, but HOLE1's "two in three" does not answer it (see A).|

## Sentences to change
|where|now|repaired|
|---|---|---|
|READER1|"for this model a link is in the inner state and not in what it says"|"Asked in this one wording the model said yes to every note, and how strongly hardly told the kind (.546); its inner step (.82) and, weaker, its surprise (.67) did. Whether it could answer another wording was not tested."|
|READER1|"which of several notes ... is the right one shows only when a candidate answer is on the table ... cannot be told ... by a better picture of the problem alone"|"The text given here is the same for all versions of a story, so it cannot tell sister notes apart, by construction. The observed number, which differs, was not given."|
|READER1|".718 ..., against blind +.221"|".721 (sister rules not taken off; .718 with), against blind +.221"|
|READER1|"that part was shown"|"shown above blind; beyond shared words with the same treatment (.69) not shown, +.11 [-.08, +.30]"|
|READER1, commit, EXPERIMENTS line|"two in three fit only half"; "by about the same factor"|"It brings 1.87 notes of the right kind among six instead of .51. How many of these are true is fixed by the material (3 or 4 versions a story): two in three are half for any finder, lot included."|
|READER1, EXPERIMENTS line|"half links gave nothing and ... took nothing"|"With only half ones in view no difference was seen, .00 +- .37 (36 cases, 5 kinds): too few to say whether they help or harm."|
|THREE1, 1|"Misleading links are mostly thrown out"|"Against foreign notes that happen to share more words (two or three stems) the true note stands in front in 86 of 100 comparisons; still nearly four of the first six are foreign, and the nearest one is in a third of the questions."|
|THREE1, 3|"With the alternatives on the table it gets clear ... what helps is comparing the alternatives, not the depth"|"For told stories, which differ only in the rule sentence, it gets clear (.85); for near notes it does not help (.69 against .68), and without being told which notes are sisters it falls to .60 there. A lead of depth over word vectors is not shown."|
|THREE1, decision|"words do this last job; the hidden space is not needed for it. It is needed for the kind."|"By the registered rule we go on with words for this job; that they do it as well is not shown (B: +.16 [-.02, +.34]). For the kind the hidden space is better than words (+.17, +.18) and than word vectors (+.10, +.14)."|
|THREE1|"three sorts of link need three different things ... No single likeness score does all three"|"Two ways of comparing the same states did two jobs: each text against a background shows the kind; proposals for one story against each other show the rule. Whether a rule is true was not tested here. Whether one score could do both was not tested."|
|THREE1|"one look per text"|"one state per text, compared against a background of other texts"|
|WHO_IS_THE_PARTNER|"here not at all"|"here not at all, counted in readings, with exact signatures and no half partners; the gain does not grow with the list either"|
|WHO_IS_THE_PARTNER|"It pays whatever the length of the list, if the signature shows what is really shared"|"... if equal signatures mean partners *exactly*. If the signature is only close, false meetings grow with the number of pairs, and checking them comes back."|
|WHO_IS_THE_PARTNER|"HRLR in the owner's sense is the first"|"The finding half of HRLR is the first; trying and rejecting is still needed whenever the signature is not exact."|

**For a layperson:** The model's inner picture is good at seeing that two stories from different worlds have the same *kind* of twist, but to see that they have exactly the *same* twist one has to lay the possible twists side by side, and nobody has shown yet that this helps to solve anything.

*Note on my own programs:* the last column of `c.txt` ("a pair for certain") is wrong: my first version forgot that a pair can also be excluded by seeing two readings differ. `c2.txt` has it right; the other columns are the same in both. The simulation of inexact signatures is only in `c.txt`.
