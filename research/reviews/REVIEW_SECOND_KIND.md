# Review of section 6 of "Learning what to ask": the second kind of domain (24 December 2026)
*Independent reviewer, no stake, own code, new random numbers. Reviewed: [design, section 6](../designs/WHAT_TO_ASK.md), [two_kinds](../../experiments/ask/two_kinds.py), [objects](../../experiments/ask/objects.py) and their outputs. Scripts are temporary: `/private/tmp/claude-501/s/578582102183/scratchpad/review_second/`. No rule text was read or printed, except parts of the development file `msdos`. An automated advisor saw my notes and suggested several checks; the numbers are my own runs.*

**In short**
1. **Not building the announced world: right.** Its outcome follows from arithmetic. But three of the reasons given are wrong or too strong, and one hides the most useful result.
2. **A short list of links is not needed.** With 119,040 links (124 times more links than keys) the old rule still more than halves the bill *in questions* over 12 domains (calculation comes on top).
3. **Parking the file rules: defensible, but the count is too low.** Not about 7 lineages: 8 to 10 by the narrow definition, 14 to 16 by the wide one behind the "10%". The stop is less clear than written.
4. **"Neither confirmed nor refuted with what is on this Mac" is too broad,** and "does not depend on how we draw rules" is not right.

## 1. The made world
Bills averaged exactly over the object and ties. Fresh start: 1,452 per domain (their 1,400 to 1,470 is luck).
|links|one holds: theirs / mine|"all mislead": theirs / mine|mine, if really no link gives the key|lives in which a "misleading" link is right by luck|
|---|---|---|---|---|
|4|26 / 24|1,490 / 1,475|1,481 (+2%)|0.4%|
|16|62 / 63|1,510 / 1,514|1,538 (+6%)|2%|
|124|288 / 286|1,690 / 1,676|1,871 (+29%)|12%|
|496|770 / 787|1,590 / 1,612|2,131 (+47%)|41%|
|3,968|1,270 / 1,311|1,420 / 1,460|2,304 (+59%)|98%|

- **The table is reproduced. "Harm at most 16%" is right only as an average that includes lucky hits.** When every link is truly wrong it is up to 59% here. **"Never more than about twice" holds on average** (largest value 1.99); in single lives whose first bit is 1 it reaches 3.9, because the arm mixes chances; only strict turn-taking caps every life at about twice. Harm falls on the first one or two domains, so over 12 domains it is about 0 to 1% against a fresh start and up to 6% against a rule-former (lucky hits included; against fresh, the longest list left out, where luck turned it into a gain).
- **"1 in 961" is not general.** The right rule with the two names swapped gives the same key whenever the names are equal: 1 in 31. A wrong shift of the right rule never survives. And many links leave several survivors: 3,968 links about 4 or 5, 119,040 about 127. The second domain removes nearly all. This changes the wording, not the decision.
- **"Only the first domain matters" is true for harm, wrong for gain.** Whole bill for 12 domains (60 lives per row, standard error up to 80):

|links (one holds)|old rules + fresh start|forms its own rule, 5 words, no old rules|told "it is a line"|
|---|---|---|---|
|4|161|4,219|2,939|
|496|929|4,206|2,939|
|3,968|1,433|4,267|2,939|
|14,880 (8 rules, all 930 re-codings a·u+b)|1,615|4,186|2,939|
|119,040 (64 rules, same re-codings)|1,850|4,283|2,939|

- With 3,968 links their table shows a gain of 9%. Over the life it is a factor of 3 against the rule-former. One solved domain divides the list by about 961, so a list far longer than 961 is affordable *in questions*. The price is calculation: about 50 link evaluations per question saved in the last row. **So "stripping two domains down until a short list contains the right one" is not where the difficulty lies here.** What is needed: the right link is somewhere in a list that can be computed, and one re-coding serves both halves. If each half had its own re-coding, the old rule would say no more than "it is a line".
- **Partly valid links** (one half of the key follows an old rule, the other is new) are not mentioned. With whole links only, nothing is gained: 1,462, 1,452, 1,452. If "only this half" is also on the list (2 rules): 513, 82, 58. Again arithmetic, but it decides whether a half-true analogy is worth anything, and HRLR asks for it.
- **Is anything open?** Not in the announced world. Inside a domain a half-right key gives no signal; across domains each half can be checked, as just shown. I found no variant whose *question* bill is open independently of what the designer puts in. *Nearest and smallest open one:* two kinds, the link is not listed but must be written by the system from old rules and small steps, and the full list exceeds the calculation budget. Open is the *calculation* bill of a stated search against blind enumeration of the same language. Unnoticed errors are a second variant, largely covered by X1c.

## 2. The file rules
- **Counts confirmed:** 19,348 lines, 329 files (333 exist, 4 hold no rules), 1,905 in 92 files, 42 families, 13 with hits, 10 with three or more.
- **"Questions" and "10%" are too generous.** 1,147 lines are not comparisons (naming, calling, default, reset, restart) and 2,741 are always true. Of the 1,905, 742 read a pointer; about 720 to 810 start where a match of variable length ended; 350 to 450 start after a match of fixed length, so their place is a constant. Truly dependent: 1,460 to 1,550 lines (about 8%) in 80 files.
- **The hit test is sound for what it reports, with two holes.** (a) A family tested alone loses blocks named in another file. `cafebabe` got only error messages; with its partner file it has **585 hits** (universal binaries). In `archive`, 302 of my 323 hits rested on such an error; with the partner file all 323 stand. (b) `file` answers for compound documents from built-in code before it reads the rules; with that switched off `ole2compounddocs` has **15 hits**. Order of rules hides nothing else: asking for all matches gave the same counts, and in the whole collection the cuts change the answer too (up to 60 files per family). Two exceptions: the first answer never changes for `zip` (the lineage is carried by `archive`) and for compound documents (built-in code answers first).
- **More samples:** 47,157 files chosen by first bytes and by ending out of 1.19 million, plus 21,147 chosen by content. Otherwise no real new family. `windows` has 7 hits, 6 of them voice files that match by accident. All 284 RIFF files give 0, though two sound files I made do hit: the test works, the samples lack the layout. The two `.ogg` hits are one file twice.
- **Lineages with three or more samples:** ZIP, Windows programs, TIFF/JPEG, fonts, colour profiles, translation tables, old Macintosh files, universal binaries, compound documents: **9**, or 10 if Windows icons count separately; one less if compound documents, invisible in normal use of `file`, are left out. With single samples (Ogg, PGP, floppy images) 12 or 13.
- **The other 50 files were never tested.** They count in the "10%" but not in the 42; 38 of them have a truly dependent place. Six more lineages have 20 or more hits there: PDF, RTF, WebM, MATLAB, `.vcf` files, finite-state tables. That makes **14 to 16**, and up to about 20 with single samples. These are weaker questions ("look where the search ended"), and I did not check for accidental matches.
- **The floor of 20 to 31 is borrowed.** It is for showing that a cost *halves*, with each unit measured with and without experience, for a scatter nobody has measured. It fits a claim about ability 3, not a smaller claim such as "a pointer rule learned in some formats pays in another". With the same formula 9 units can show a saving of about 2.8 to 3.6 times, 16 about 2.2 to 2.6 times. Lineages used for learning come on top. So: "too small to show a halving", not "too small". Parking is still reasonable; the reason should name the effect.

## 3. "What follows"
- **"In made worlds we build the answer in"** takes back a correction accepted in section 5: *is it true of nature* needs worlds not drawn by us, *can a system do it at all* does not, if a mixture of builder and editor is an arm and the crossover is reported. Only the first is blocked.
- **"With what is on this Mac"** covers one collection, one sampling and a threshold not registered for it. The Vim patterns were never counted; the laws of one operation are parked undecided. Fair: "not with the one collection counted so far, for an effect of a factor of two".
- **Noticing and enlarging the language is not independent of our choices.** Which rules lie outside the language, and how many words away, is drawn by us; GATES1 says the share of the right helper is set by the supplied language, and requirement 11 asks for two languages for that reason. *Noticing* is short arithmetic too: one name that returns with the same key shows a rule (chance 1 in 961). *Enlarging by size* has a known price in KEYS (26,496 against 284,652 combinations). Open, and worth a test: enlarging by something other than size, against exactly that rival, in two languages, calculation charged. The same objection applies, only less strongly.
## Not checked
Rule contents; whether the accidental matches go beyond those named; noise in answers; whether lineages are independent in authorship; literature. The rule-former in my table did not know the roles, but got the right class of rules.
