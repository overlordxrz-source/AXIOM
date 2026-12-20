# Outside audit by ChatGPT, 2026-12-19, and what was done about it

The owner gave ChatGPT a snapshot at commit d1232a8 plus uncommitted work. It returned a
[read-only script](../external/chatgpt_audit_2026-12-19/AXIOM_audit_checks.py) (kept as received).
The script was read before it was run. Every finding was then checked here, not taken on trust.

**Outcome: all five findings are right.** One concerns a stamped file (X11), four concern the X12 draft.
No published or closed result changes. No X11 score had been read, and X12 was not registered.

**Running it.** On this machine it stopped halfway with an import error. Cause: the script's temporary patch of Python's module table, with this version
of NumPy. Importing SciPy first avoids it. This is a fault of the script here, not of AXIOM.

|#|finding|checked how|what was done|
|---|---|---|---|
|1|X11's scorer lacks the protocol line "uninformative if the positive control gains under 2 points"|reproduced: prints RISING with a control of +1|**The author's mistake**: the line was added minutes before stamping, the scorer was not. Stamped files unchanged. [Addendum](../preregistrations/X11_ADDENDUM_1.md) and [wrapper](../../experiments/x11/score_written_rule.py), both stamped before any score was read. It prints the frozen verdict beside the written one, and checks hashes, folds, training sets, steps and names|
|2|X12's draft verdict mixes "pairing helps" with "useful in practice"; the symmetric check is never read; variants chosen on the test families|reproduced: prints SUPPORTED for a system 7 points below a conventional one|two separate conclusions. The positive control and the leak check can now block a claim. Matching must improve along with accuracy. Variants are also chosen on trained kinds only; the best-on-test rival stays as the harder test|
|3|X12's symmetric limit was computed for other rules than the test uses|read in the code: `ceiling.py` uses 256 rules of seed 0, the test uses 10 per seed|the check uses the exact limit of each surface, for the same rules and questions. One surface counts once. A deliberate leak (symmetry given away on one surface in five) must be noticed, or the check counts as failed|
|4|X12's few-example fitter was judged by a shortcut that is not leave-one-out|reproduced: it picked a penalty with error .279 where .213 was available|rewritten. The ridge has a free intercept, for which the closed form is exact. Each fold repeats the whole fit, the choice of symmetry included. Equal to brute-force refits in [tests](../../tests/test_x12_align.py)|
|5|the `told` rival's own trained output was thrown away|read in the code|its head is saved and scored as a rival of its own (`told_direct`), beside the common read-out|

**Found here while fixing these, not by the audit.** A network that was hardly trained (8 steps) scored about 63% without examples on spent kinds, once its output was fitted to the known population.
So that fitting step alone carries signal. An untrained network is now a required control: conclusion 1 needs a gain over it.

**Numbers withdrawn.** Few-example figures (k ≥ 1) from X12 development runs before this date used the faulty fitter. They were never counted. Figures without examples are not affected.

**Taken from the audit's report, not checked here:** that all 2,281 checksums and four pairs of timestamps verified, that the F010 checker output matched byte for byte, and that X8 and X10 table values reproduced.
By its own words it did not audit the full F010 proof or its novelty, and it could not replay X10's raw arrays, which were left out of the package.

**Lesson.** A protocol line and its code must change together. The synthetic cases for each verdict now sit in `tests/`, and X12 will not be stamped unless they pass.
