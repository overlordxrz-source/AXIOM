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
*08:30, before any result was seen:* a fresh agent, told to be strict, marks **149 of the 206 bare texts as holding a word that points to a field or a kind of real thing** (channel, vessel, image, chain). Only 9 of the 79 deciding links have two unmarked texts, too few for a verdict of their own. So "bare" means *Haiku's attempt* at bareness: fewer field words, not none. A "no difference" therefore says little about truly bare descriptions; it says that Haiku's one-sided sentences are no better address. The rule and what follows from it stay as they are.
