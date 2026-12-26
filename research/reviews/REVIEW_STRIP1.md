# Review of STRIP1 and RECALL1 (26 December 2026, independent reviewer)
**Verdict: established with caveats.** STOP holds by the frozen rule, and still holds after I repaired a reader fault that the run missed. The second half of the claim ("our rules do") and the reading "a bare build can be an address" say more than the numbers.

## Rows
|row|result|evidence|
|---|---|---|
|rule|PASS|dc09fb1 07:53:13; answers first appear in 604635b (08:03:28). Since then the rule file has only gained lines. `make` rebuilds questions.json and ask1.js byte for byte|
|items|PASS as replay, **FAIL as reading**|`grade` gives the same four items.json and the same key. But see the fault below|
|count|PASS|`D1 names 106 of 206 … D2 115 … build 95 … reworded 113 … ourrule 111`; `build against D2: more in 7 links, less in 9, p 0.7728 … 9, 17, p 0.9622`; `our rule alone against D2: 21, 9, p 0.0214`; `controls hold \| VERDICT STOP`. My own code agrees|
|side numbers|PASS|identical to beside.txt|
|RECALL1|PASS|`situation link named 41 of 103`, `rule link named 64 of 103`, `TOO FEW UNNAMED`; the reader lost nothing there|

Not checkable from the repository: that the model was Haiku and that no call used a tool (the output of keep.py is not committed).

## The fault: 78 names never reached the graders
Three calls (D1_2, build2_10, reworded2_13) wrote one line per name ("1 | first", "1 | second", "1 | third"). `lines()` overwrites, so only the *last* name was kept, for 13 questions each. D2 and our rule lost nothing. The note "the reader now takes these as well" misses this layout. I marked the 78 names with the arm hidden (I had seen the first lines of these calls before):

||D1|D2|build|reworded|our rule|
|---|---|---|---|---|---|
|committed|106|115|95|113|111|
|repaired|112|115|98|119|111|
|beyond D1, repaired|–|20|17|27|33|

Build against D2 stays 7:9 (p .77): **STOP**. Our rule against D2: 20:9, p .031. Leaving the questions of the three lists out of every arm: STOP again, our rule 17:8, p .054. The marks are one reader's; fresh graders should confirm them.

## Attack points
1. **Prompts: PARTIAL.** The naming instruction is the same but for "situations" / "short descriptions of situations"; every arm gets the field to avoid. The *writing* instruction is a real weakness. It asks "what kinds of things there are, what acts on what" and never for the law, while the naming call asks for "exactly the same mathematical form". Example (134): our rule says "potential field that solves Laplace's equation", the build "takes in the substance at a rate limited by how many sites it has". So a miss may mean "asked for the wrong thing", not "Haiku strips badly".
2. **Blind grading: PASS.** 30 items by lot: 415 of 418 names marked alike; 3 of 120 question-arm cells differ; same picture.
3. **Does our rule give the partner away? PARTIAL.** In 75 of 206 questions the rule holds a word stem found only on the partner's side. Without them our rule still leads, 15:6, p .039 (unrepaired). The larger problem: **our rules are not bare.** By my hand list 35 of 103 hold a formula or a field word ("hoop stress", "Laplacian", "osmotic", "RT"), which Haiku was forbidden and for which its own texts were flagged. Among the other 68 rules: 12:7, p .18, and in total 69 named against 80 for asking again. "A bare build can be an address" is therefore not shown.
4. **Power: PARTIAL.** Simulated with the real gaps (D1 misses 100, D2 finds 23%): with no difference STOP comes up 53% of the time; a true build share of 30% beats D2 in only 28% of runs; 38% passes in 63%, or 34% if reworded is at 29%. The registered 72% assumed a doubling. Observed build minus D2: −3, 95% −11 to +5 partners (repaired, links resampled; one draw of calls, so the true range is wider). Large gains are ruled out, small ones are not.
5. **Overclaims: FAIL**, see below.
6. **Is "stop" right? PASS.** D1 leaves about 95 partners open and our rule reached 33 of them, so there was room. It stops *this wording with this solver*.

## Sentences to correct
- Packet and HANDOFF, "our rules … do": true only *beyond D1*. In total our rule names 111, asking again 115 (27 links to 26). It finds *other* partners, not more. D2 repeats D1's prompt, so "beyond D1" favours any different text; against *reworded* our rule leads only 17:13, p .29 (repaired).
- "So a bare build can be an address …, and Haiku's own are bad ones": withdraw (points 1 and 3).
- "at least as well as any other way (113)": false as committed, D2 has 115.
- "by no other way of asking" 4, "by reworded alone" 14: these leave out our rule; with it 3 and 9.
- "Taking the field's words away cost partners": holds against D2 (28:11) and reworded (35:16), borderline against D1 (25:14, p .054; repaired). The cause may be the missing law, not the missing words.

RECALL1: no objection to 41, 64 or its verdict.
