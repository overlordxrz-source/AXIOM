# FILEWAYS · registered 30 December 2026, 23:50, by Claude on the second computer, before any test field was opened
**Question (VC, second half).** Two ways of representing the same thing, back-references (deflate) and a bit-wise model (LZMA), compete for the smallest version of a file. When they are nearly equally good, does structure still help, if it was learned on *other kinds* of files only? Two ways to help, from [WORTH_AT_THE_TIE](../foundations/H1/WORTH_AT_THE_TIE.md): it knows the winner in close calls, or it knows which calls are close and effort follows that.

Nearest tried: [TABLES1](TABLES1.md) and [TRYWORTH](TRYWORTH.md), different now: new material (installed system files, not number tables), two ways that each win about half the time, the judgement is made at the near-ties and not on the average, and tries may be allotted. [TIEWORTH](../foundations/H1/WORTH_AT_THE_TIE.md) did this on paper only.

**Supplied by me:** both ways, the descriptions, the learner. Nothing is discovered by a machine here. It is no test of HRLR and none of "any question": one pair of ways on one kind of object.

**Material.** Installed files of Windows and Python on this PC, 64 KB or more, none of the owner's own files. Only sizes, descriptions, names and hashes are kept. *Practice fields, seen:* programs, web, source, drivers_index. *Test fields, not opened, not measured:* resources, compiled, setup, certificates, packs, fonts, tables, sound; up to 200 files each, drawn by the hash of the name, copies removed. Programs: [measure.py](../../experiments/FILEWAYS/measure.py), [judge.py](../../experiments/FILEWAYS/judge.py), frozen with this commit.

**Terms.** A question is one file. d = mean size difference of the two ways over 64 chunks of 4 KB, in bits per byte. A try packs one random chunk both ways. *Build:* 27 numbers from one chunk, on how neighbouring bytes relate. *Look:* 10 numbers from the same chunk, on which bytes occur. *Usual winner:* the average lead in the other fields. Every chooser is trained on all fields but the one it is judged on, each field with equal weight. *Close:* the tenth of the test files with the smallest |d|. Loss = |d| if the worse way is taken; fields count equally. Intervals: 95%, 2,000 redraws of files inside each field; a second one redraws the fields too.

**What decides, learner knn (25 neighbours), all eight test fields together:**
1. **Knows the winner:** build names the better way in close calls more often than one half *and* more often than the usual winner, both intervals clear. Forecast .25.
2. **Knows what is close:** tries allotted by build's guess of closeness (about 8 a file on average, the plan fixed on the other fields) lose less than equal tries at the same average number, interval above 0. Forecast .12.
3. **Control:** with the descriptions of other files (shuffled), neither 1 nor 2 comes out. Otherwise nothing counts. Forecast .92.

**If neither 1 nor 2 holds,** this near-tie test of VC is over: no second pair, no second learner, no other cut on this material. If 1 or 2 holds only with fields fixed, it is a statement about these eight fields and no more.

**Reported beside them, deciding nothing:** the same for look; the second learner (kernel ridge, strength .1); the closest fifth; each field alone; help of build at 1 to 32 tries, free of charge and with the reading charged as one try; and the strongest rival, **tries that allot themselves** (two tries first, the rest by how close those look; no structure). Forecast that this rival beats equal tries: .90; that it beats the allotment by build: .90.

**Seen before registering** (practice fields only, [knn](../../results/FILEWAYS/practice_knn.log), [ridge](../../results/FILEWAYS/practice_krr.log)): build right in .56 [.42, .69] of close calls, look .60, the usual winner .36; allotment by build made things 15% worse; the self-allotting tries saved 45%. First menu of eight byte transformations dropped because plain bytes won nearly always; then five packers, from which I took the only pair in which each way wins about half. Three settings of the learner were looked at.
