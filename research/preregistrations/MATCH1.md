# MATCH1: do two descriptions of linked situations, each written alone, find each other?
*Registered 26 December 2026, 08:23, before any text was written. Program: `experiments/known/match1.py`. Follows [STRIP1](STRIP1.md) (stop) and [RECALL1](RECALL1.md).*

**Question.** RECALL1 and STRIP1 asked what Haiku can *name*, that is what it remembers. HRLR's first step is another one: things are filed by how they are built, each on its own, and things built alike then lie near each other. *Is a description without field words a better address for that than one in the field's own words?* This tests the address only, with **known** links: not new links, not their use, not HRLR as a whole.
**Relation to T2** of the [assessment](../assessments/hrlr/ASSESSMENT.md): a small forerunner without "none of these" and without chosen false relatives. It can give neither T2's pass nor its stop.

**Fault of the material, found while testing the program.** The cards list quantities for both sides, written by an author who knew both, often in parallel ("orifice area; pressure drop" and "valve area; pressure gradient"). By shared words alone the quantity lists find the partner among the first five in 90 of 206 cases (chance 6), STRIP1's bare texts, made from them, in 103. So here only the **name** of a situation is given to the writer, and only the **79 links whose two names share no word stem** decide (names alone find 3 of 158 there; chance about 5). *These numbers were seen before registration; no text of this test was.* STRIP1 compared ways of asking on the same cards, so its comparison stands; its shares may be too high.

**Texts.** All 206 names, two versions, each by fresh Haiku calls of 13, never both sides of a link in one call. One instruction for both (what acts on what, *and the law*: how the quantities depend on each other, what stays the same, what is largest or smallest; at most 40 words; no names of laws or persons, no formulas). The one difference: **bare** = no word of any field; **plain** = the ordinary words of its field. The reviewer's objection to STRIP1, that the law was never asked for, is met.
**Finding.** The pool: all texts of the same version from *other* fields (162 to 203). Five answers per side. *Right* = the partner or a situation with the same law (grouped by an agent that sees only the 103 rules, before any text is compared).
- **Words:** rarity-weighted shared word stems; a true address, computed for each text alone.
- **Reader:** a fresh Haiku sees up to 20 texts and the whole pool and picks five. Same groups and same order in both versions. It is no address (it reads everything) but shows what the texts hold.

**Rule.** Per link the number of its two sides found; one-sided sign test over the 79 links, .05. Two separate verdicts, never "one of the two":
- **Reader:** *bare better* / *plain better* / *no difference shown*, bare against plain.
- **Words:** *bare is the better address* only if it beats plain **and** the bare name; otherwise not shown.

**Void** if fewer than 16 of 20 situations find themselves (bare text to plain texts, reader), or if a wrong text drawn by lot is "found" more than twice as often as chance. Missing or broken calls are repeated once.
**What it can see** (simulated): from 50% to 65% in 81 of 100 cases, from 15% to 30% in 93; from 50% to 58% only in 35.
**Beside:** all 103 links; without texts that hold a field word (marked by a fresh agent); the partner alone.

**What follows, fixed now.** *Reader bare better:* a one-sided description holds the likeness and field words hide it; next a confirmation on fresh links with stronger ordinary addresses. *Words better, reader not:* bare filing helps a cheap look-up only. *Neither:* field-free sentences by Haiku are no better address, with or without the law; **this line then rests, no third wording.** A learned address, a fixed form instead of sentences, and larger models stay open.
**Known weakness.** The links come from Claude agents and may be known to Haiku. That helps *plain* in the reader more than *bare*, so "plain better" may be memory. Haiku writes the law from its own knowledge of the name; if it is wrong there, both versions suffer.
**Forecasts** (ledger): reader bare better .08; reader plain better .62; words better than both .25; control holds .88; the reader finds at least 30 of 100 from bare texts .65.

## Run (26 December 2026)
*08:24, before any text was compared:* the 103 rules form 102 groups; only 007 and 181 count as one law.
*08:28, before any text was compared:* 32 of 32 writing calls answered, no tool used, all 412 texts there. The file with the questions was too large for the tool; it now builds the same 31 questions itself (checked: 31 of 31 equal, letter for letter).
*08:30, before any result was seen:* a fresh agent, told to be strict, marks **149 of the 206 bare texts as holding a word that points to a field or a kind of real thing** (channel, vessel, image, chain). Only 9 of the 79 deciding links have two unmarked texts, too few for a verdict of their own. So "bare" means *Haiku's attempt* at bareness: fewer field words, not none. A "no difference" therefore says little about truly bare descriptions; it says that Haiku's one-sided sentences are ~~no better address~~ *not shown to be a better address*. The rule and what follows from it stay as they are.

## Result (08:32; not reviewed yet): no difference shown, both ways
Controls hold: 20 of 20 situations find themselves; a wrong text drawn by lot is found 2 to 7 times of 206 (chance about 6); 31 of 31 calls answered, 206 of 206 lines well formed in each version. ([score](../../results/MATCH1/score.txt))
|79 links, 158 sides, partner among the first five|name only|plain|bare|bare against plain, per link|
|---|---|---|---|---|
|**words** (address)|3|50|58|19 to 13, p = .19: *not shown*|
|**reader** (Haiku reads the pool)|–|103|**115**|23 to 14, p = .09: *no difference shown*|

Chance is about 5 of 158. All 103 links: reader 155 bare, 142 plain, of 206; words 86, 83, name 46.
**[Reviewed](../reviews/REVIEW_MATCH1.md) (08:36): established with caveats.** All counts replayed and recomputed. Bare minus plain for the reader is +7.6 points (95% about -2 to +17): *undecided, leaning to bare*. By the reviewer's reading 22 of the 79 links have names that already tell the same story (reader 43 of 44 sides); on the other 57 the reader finds 63% bare, 53% plain. Of 20 wrong first picks about 2 have clearly the same form, 6 loosely, 12 not. **No reader ever saw the names alone, so whether the descriptions help a reader at all is open** (addendum below).
**By the rule:** Haiku's bare one-sided sentences are not shown to be a better address than plain ones. As fixed beforehand this line rests; no third wording. Bareness was only partly reached (149 of 206 texts marked).
**What the table shows besides, not a registered question:** *either* description, written from the name alone by a call that never saw the other side, brings the partner among the first five in 65 to 73% for a reader and in 32 to 37% for plain word overlap, against 3% by chance ~~and 2% for the names~~ *(2% is so by construction: these links were chosen for names without a shared stem; fair is all 103 links, 86 against 46 of 206, p = .0002)*. ~~The gain comes from describing the thing and its law at all, not from leaving out the field's words.~~ *(not shown)* A cheap look-up finds half of what reading finds.
**Looked at afterwards, exploratory** ([output](../../results/MATCH1/look.txt)): of the 74 sides whose partner Haiku did *not* name when asked twice in STRIP1, the reader finds 46 from bare texts and 38 from plain ones *("not named" does not mean "not known")*; of the 35 named in none of five ways, 21 and 16.
**Limits.** Every pool holds the partner, and only 162 to 203 texts; picking from a list is easier than naming. The links are known ones, chosen by agents who saw both sides, and the names may still be parallel in sense. Nothing here says that a pick *not* on our list is a true link, that a link is used, or that anything new is found.
**Forecasts:** reader bare better (.08) no; plain better (.62) no; words better than both (.25) no; control (.88) yes; at least 30 of 100 from bare texts (.65) yes. *I had expected the field's words to help the reader. They did not.*

## Addendum: the reader sees the names only (registered 08:36, before the run)
The reviewer's gap. Same groups, same pools, same order, same words of the question; instead of a description only the name of each situation. 15 calls. *Descriptions help a reader* if bare or plain, each tested alone against names (one-sided sign test over the 79 links), has p ≤ .025. If names do as well, the reader's 65 to 73% may be recognition of the things, and only the figures for word overlap show a gain from describing. Beside: the same over the 57 links whose names do not already tell the story (the reviewer's list, made after the hits were seen). Forecast: bare beats names .55; plain beats names .35; names find at least 79 of 158 .50.

### Result of the addendum (08:40; not reviewed)
|sides found by the reader|names only|plain|bare|
|---|---|---|---|
|79 links, 158 sides (decides)|**98**|103|115|
|57 links whose names are not alike in sense, 114 sides|57|60|72|
|all 103, 206 sides|141|142|155|

Bare against names 21 to 9, p = .021: by the rule (.025) *descriptions help a reader*, narrowly; plain against names 18 to 12, p = .18: not shown. ([output](../../results/MATCH1/names.txt), the reviewer's list was committed before scoring.) ~~**So most of what the reader finds, 62 of the 73 in a hundred, it finds from the names alone, by knowing the things.**~~ **Most of what the reader finds from bare texts, 85 of 115 sides, it also finds from the names alone,** probably by knowing the things ([review](../reviews/REVIEW_INNER1.md), 26 December, 12:30: addendum established with caveats; one line with four instead of five numbers could undo the p = .021; one reader pass per side). ~~The descriptions add at most a little, and only the bare ones measurably.~~ The bare descriptions add about 11 points (95% 2 to 19), at the edge of the limit. Plain ones are not shown to add. The figures for word overlap (3 to 58) concern a look-up that knows nothing. Two of 206 lines had only four numbers. Forecasts: .55 yes, .35 no, .50 yes.
