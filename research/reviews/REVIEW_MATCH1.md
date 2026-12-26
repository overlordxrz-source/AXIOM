# Review of MATCH1 (independent reviewer, 26 December 2026)
**Verdict: established with caveats.** Every number replays. Claim 1 holds as "not shown". Claim 2 holds as worded, for known links in pools that contain the partner. The *explanation* added in the file ("the gain comes from describing ... at all, not from leaving out the field's words") is not established.

## Replays (on a scratch copy)
|row|verdict|evidence|
|---|---|---|
|rule|PASS|Registered in f077837 (08:23:42); texts saved 08:28:15, picks 08:31:32. No registered line was changed later, and `match1.py`, `plan.json` and `write.js` are unchanged since. The time of the first call is not in the repository.|
|material|PASS|`clean()` gives 79; `plan.json` and `write.js` identical; "writing calls 32 \| groups 15"|
|pool|PASS|"finding calls 31"; `texts.json` identical; `find.js` equals the form in 51c561b; prompts of both forms rebuilt: 31 of 31 equal|
|count|PASS|same text as `score.txt`, no error output: "115 to 103 \| links 23 to 14 \| p 0.0939"; "58 to 50 \| links 19 to 13 \| p 0.1885"; "58 to 3 \| links 34 to 2 \| p 0.0000"|
|look|PASS|same text as `look.txt`, no error output|

**Own code.** Reader, read from the prompts instead of the plan: 155 and 142 of 206; 115 and 103 of 158; 23 to 14, p = .0939; control 20 of 20; no malformed line. Own word look-up with a cruder stemmer: bare 57, plain 50 of 158; 18 to 14, p = .30. With partners shuffled, the reader never exceeds 13 hits in 5,000 draws.

## Attack points
1. **Leaks: PARTIAL.** No mechanical leak: no call holds both sides, prompts hold names only, every pool holds the partner and leaves out only the question's field. But "no shared stem" does not make names independent: "Pooling blood samples to find few infected people" and "Finding few faulty parts by testing groups in series" tell one story. I count 22 such links of 79 (*my judgement, made after I had seen the hits*). There the reader finds 43 of 44 sides in both versions. On the other 57 links it finds 63% (bare) and 53% (plain), words 25% and 18%. Claim 2 survives, but its shares mix easy and hard links.
2. **Source of the texts: PASS for the prompts, NOT RUN for "no tool used".** All 32 prompts hold only names, fields and the instruction. The repository keeps answers, not call records; I saw no sign of tool use in the answers.
3. **"No difference shown": PASS as a phrase.** Bare minus plain, reader: +7.6 points, 95% interval about -2 to +17; words: +5, about -7 to +17. A bare advantage of 15 points is not excluded; a plain advantage above about 3 points is, for the reader. This is undecided, leaning to bare, on texts only partly bare (149 of 206 marked); it is not evidence of equality.
4. **Memory: PARTIAL.** It cannot be separated here. Bare texts hold a stem of the partner's name in 52 of 206 cases, against 17 for a random name (plain 48 against 8). Without links where that happens, the reader still finds 61 of 98 (bare) and 54 of 94 (plain), so such words do not carry the result. Recognition of a known pair by the reader stays open. The missing control is a reader given the **names only**.
5. **"Not named when asked twice": PARTIAL.** The numbers are right, the comparison is not like with like: naming was free recall of up to three answers, with quantity lists; picking is five from about 176 with the partner present. "Not named" does not mean "not known".
6. **Twenty wrong first picks (10 per version, drawn by lot, my reading): PASS, done.** Clearly the same form: 2 (134 to 127, saturation; 20 to 65, Bayesian updating). Loosely related: about 6 (such as 1 to 81, 38 to 32, 45 to 53). Not the same: about 12. So unlisted picks are mostly not hidden true links. Some texts also miss the card's law (39, 113).
7. **Sentences that say too much: FAIL for these.**
   - "The gain comes from describing the thing and its law at all, not from leaving out the field's words." The reader has no name-only arm, no arm separates thing from law, and the second half treats p = .09 as zero.
   - "against ... 2% for the names": true by construction. The 79 links were chosen because their names share no stem; all 158 similarities are exactly 0. So "bare beats the name" (34 to 2) is empty there. The fair figure is all 103 links: 86 against 46, 37 to 12, p = .0002.
   - "Haiku's one-sided sentences **are** no better address" (08:30 note, and the fixed consequence): should read "not shown to be".
   - Small: words are called an address "computed for each text alone", but the rarity weights use the whole pool. HANDOFF says "about 170"; the mean is 176.

## Caveats to carry
Known links only; one draw per version; partner always present; bareness mostly failed; a bare advantage up to about 17 points remains possible; without a name-only reader, the gain from *describing* is unproved for the reader.
