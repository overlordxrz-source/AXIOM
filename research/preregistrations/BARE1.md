# BARE1: does a small model solve the sample problem without any help?
*26 December 2026, 06:45. Frozen by the commit that adds this file. Nothing has been run. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md).*

**Question.** Only this: is the [sample problem](../assessments/hrlr/sample_set/RESULT.md) (12 data arrays, two memory banks, right answer 77) hard enough for Claude Haiku 5.5 that an example *could* help? It says nothing about HRLR, about other problems or other models. The checker of the sample set had asked for this trial before the set is used.
**Run.** Ten separate agents (model "haiku", ordinary effort of this setup), each gets the question text alone, word for word from [set_repaired.json](../../results/HRLR_MATERIAL/sample_set/set_repaired.json), plus: work it out without any tool, last line "ANSWER: number". At most four at once. No example, no dictionary, no hint. **A try in which a tool was used is thrown away and repeated once;** the transcripts are searched for tool calls.
**Known flaw:** every agent of this setup also sees the project's start-up text. It speaks of the project's questions, not of this problem or its answer.
**Reading, fixed now.** Right = the last line says 77.
- **7 or more of 10: too easy as it stands** for this model; the set shows no help here.
- **1 to 6: room left.** - **0: room left, but it may be out of reach with help, too.**
Ten tries are few: 7 of 10 fits a true share anywhere from 35 to 93%.
**Forecast:** 7 or more right: .60. No try right: .10.

## Result (26 December 2026, 07:09)
**10 of 10 right. By the rule: too easy as it stands.** ([all answers](../../results/BARE1/tries.json)) No try used a tool (the transcripts show only the call that hands the answer back). Each took about ten minutes and 11,000 to 21,000 tokens of thinking, and most found the key by themselves: an odd number of saving pairs round a closed chain forces a loss.
**What follows.** With this problem no example could show any help: there is nothing left to gain, and the solver already has the view the far relative was meant to give. The true share of right answers is at least 69% (95%). It says nothing about whether HRLR works. For the [coarse look](../assessments/hrlr/COARSE_LOOK.md) it moves the wall: *not only different builds are needed, but for each a problem that today's smallest Claude model fails alone and could solve with the other field's method.* Ways: larger cases of the same build (trying and hand search grow quickly, the right view does not), less room to think, or a weaker solver. Each must be fixed before it is tried.
**Forecasts:** 7 or more right (.60): yes. None right (.10): no.
