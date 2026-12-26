# The sample set: result
*26 December 2026, 00:31. [Rule](RULE.md) fixed before. Paper only; no solver was run. [The set after repair](../../../../results/HRLR_MATERIAL/sample_set/set_repaired.json), [first version, dictionary and check](../../../../results/HRLR_MATERIAL/sample_set/result.json), programs beside them.*

**In one sentence:** one set can be written and checked in about 20 minutes, and its likeness is exact; but no exercise in it comes from outside, and nobody knows yet whether a solver needs the help.

|part|what it is|answer|from outside?|
|---|---|---|---|
|problem|twelve data arrays go into two memory banks; some pairs save cycles when apart, others lose some|77|no: real setting (seen in search excerpts only), task and numbers invented|
|far relative|ten spins with couplings of both signs, lowest energy|-97|the *kind* of task yes (lecture notes), the numbers no|
|near relative|the same with nine arrays|47|no, invented|
|false relative|as many banks as one likes|63|no: abstract task in a source, setting and conflicts invented|
|dictionary|written by an agent that saw the two questions only|–|written for us|

**What the checker found** (own programs, every case tried): all four answers right and unique; the two tasks are the same after renaming, on all 1,024 states; the far method solves the problem; the false one gives 84 instead of 77; copying scores 0; a blind guess is right in about 2%. Level: same structure yes, method carries over yes (the closing sum must be adapted), best method probably (by hand count, not proved).
**Repaired:** the dictionary is cut from about 770 to 271 words, its names are explained, chance hits of the reserved list are gone. *My own change:* the far solution argued with a flip that leaves the energy unchanged. That is a symmetry argument in meaning, and symmetry is a reserved field. It now counts changes of direction round a closed chain, which is also nearer to what the problem needs. I recomputed the answers of problem, far and near relative from the final texts; the false relative's text is unchanged, and its 63 is the checker's.
**Where this set breaks the rule or would break T1:**
- *Nobody has rechecked the repaired texts.* What the checker says about far method and dictionary is about the versions before.
- *The dictionary is no longer blind.* I shortened it knowing the solutions. In future the blind writer gets the limit of length at the start.
- *The far relative never was blind.* One agent wrote it together with the problem and was told to show the view that solves it, and my own change moved it still nearer. That is rival 6 in its strongest form. In a real set somebody who has not seen the problem must write it.
- *Length:* the rule says 200 words per part. The dictionary has 271, the worked parts 306 to 321 with their solutions.
**Not repaired:** *nobody has measured whether a solver finds 77 without any help.* A computer tries all 2,048 cases at once; five random starts with single improvements hit it in about two of three cases. Such a trial is a model run and needs the owner's yes. **Made on 26 December, 07:09, after the owner's yes: Claude Haiku solves it alone in 10 of 10 tries ([BARE1](../../../preregistrations/BARE1.md)). Too easy; this set can show no help for this solver.**

**What it cost.** Three agent runs, about 19 minutes one after another, about 300,000 tokens. Seventy-five such sets: about a day one after another, about six hours with four agents at once, some 23 million tokens, before repairs and discarded sets. **So writing is not the wall.** What is:
1. **75 truly different builds,** each with an exact twin in a far field. We have one.
2. **The outside record.** If we invent the exercises, the *link* is somebody else's, but the wording, the numbers and the pattern are ours. That is rival 6 of the [assessment](../ASSESSMENT.md) in part. Here all three worked problems even share one pattern (one odd chain alone, two that share a pair), which a solver could copy without understanding anything.
3. **Difficulty.** It must be a problem the solver does not manage alone, but could.

|forecast|odds|outcome|
|---|---|---|
|at most two of five parts from outside|.75|yes: at most one, and only its kind of task|
|first version hits a reserved word|.7|yes, all four questions|
|at least one fault that needs a repair|.8|yes, four|
|the set stands after one repair|.65|**no**: the texts do, but one named repair is a trial with a solver, which has not been made|
