# SHELF3: does a shelf that nobody wrote for us hold the missing rules? (registered 27 December 2026, before any search in it)
**Founding question:** HRLR, the shelf itself. In HOLE1 a rule told in another field was used when it lay in view, but every note had been written *from* the rule. If a natural collection holds hardly any such rule, a finder has nothing to find and the bottleneck is the material; if it holds many, the bottleneck is finding.
Nearest tried: [HOLE1](HOLE1.md), different now: the texts were written by strangers for other purposes; [LIVE2 and gate R] natural links stated by people, failed, different now: wanted is not a stated link but a rule that a machine can test.
**Material.** The manuals on this Mac (manual pages of sections 1, 3, 4, 5, 7, 8 and 18 info books), cut into 71,896 different passages of 40 to 170 words from 3,388 sources. One far field (software) for harbour, beetle and piano. Left out by page name and line NAME only: everything on the reserved fields (time, games, geometry, records, text, symmetry, linear algebra), `file` and `magic`. Seen before registering: five passages by lot, for the form.
**What is looked for.** The 19 rules that Haiku missed in HOLE1's first round.
**Search, by words only, no model:** for each rule the 5 passages nearest to the rule as told in the story, the 5 nearest to its far note, the 5 nearest to a wording in the language of such manuals (`experiments/shelf3/queries.json`, written by me before any search). This asks whether the thing *is there*, not whether the inner step finds it, so good search words are allowed. What the words miss is not counted: the number is a lower bound.
**Judges.** Claude Sonnet reads all passages found, mixed with HOLE1's 38 far notes and 30 passages by lot, without marks, and names for each the rule it works by (of all 38, so that the sister rules are wrong answers) as WHOLE, PART or NONE. Every WHOLE goes, mixed with others, to a second judge (Claude Opus) with the same sheet. Counted is what both call WHOLE for the same rule.
**Controls:** the first judge gives at least 30 of the 38 far notes their own rule as WHOLE and calls at most 1 of 30 passages by lot WHOLE. Otherwise nothing is read.
**Reading:** k = rules of 19 held WHOLE by at least one passage.
|k|label|what follows|
|---|---|---|
|10 or more|RICH|second step: does step 29 of the local model bring these passages to the front for the holed story, against shared words and blind order, among all passages of the shelf?|
|5 to 9|IN BETWEEN|reported; no loop on these stories|
|4 or fewer|POOR|this way ends for this shelf; a wider one (many fields) needs a download, which is the owner's decision|

A yes here does not lead straight to another loop on the same twelve stories: HOLE1 had the own note in view in half of the cases and the loop still was not settled.
**Forecast:** RICH .15, IN BETWEEN .40, POOR .45; controls hold .75.
**Limits:** one field; the stories and the search words are ours; the judges are Claude models; WHOLE is a judgement.

## Result (27 December 2026, 14:38, [log](../../results/SHELF3/read.txt)): label POOR by the rule, **and the label is worth nothing**
Controls of the judge hold: 36 of 38 far notes given their own rule as WHOLE (one another rule), none of 30 passages by lot. Of 256 passages found, one was called WHOLE (`git update-index --replace`: old entries in conflict with the new one are removed), so k = 1 at most and the second judge could not change the label; that reader was not asked.
**But the search was blind.** A positive control that I should have registered and only made afterwards ([log](../../results/SHELF3/sense.txt)): the 19 far notes, which do hold the rules, planted in the same shelf, are not brought among the first five by either wording (0 of 19 and 0 of 19; middle places about 2,000 and 5,000 of 71,915). And the manuals do hold at least one of the rules that were "not found", word for word the *all or nothing* of the paint story: "git apply by default fails the whole patch and does not touch the working tree when some of the hunks do not apply"; also `git push --atomic`. The search had not shown these passages to the judge.
So: ~~the shelf holds few of the rules~~ **not known.** What is learned: shared words do not find such relatives in a long shelf of strangers' texts, not even with search words chosen for the purpose. That is the place where a finder that sees the build would have a job. Next: [SHELF4](SHELF4.md).
