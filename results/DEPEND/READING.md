# What if a supposed constant is another moving part?

[DEPEND registration](../../research/preregistrations/DEPEND.md) · [Predictions](predictions.log) · [Labels](labels.tsv) · [Score](score.log) · [Independent agent review](../../research/reviews/REVIEW_DEPEND.md)

**The reading test failed.** The rules caught a known RELAY mistake in development. On transfer they declined every opportunity to approve a constant. This is as cautious as simply refusing everything. A useful pair of equations surfaced in the variation warnings. We investigated that pair separately.

## Test and interpretation

Start with the same restricted parser as [RELAY](../RELAY/READING.md). Use each formula and at most 600 decoded characters before and after it. Exclude the formula itself when looking up definitions. Detect constant declarations and numerical assignments, or warnings such as functions, derivatives and expressions involving time or state. Warnings take precedence. Require positive evidence for every other symbol before approving a freeze. These rules only match surface text. Removing all context leaves every parameter-bearing case undecided.

The 48 known math examples were for development. Of their 27 records with additional symbols, the reader approved 8, warned on 8 and left 11 undecided. In 13160 at 5412 it correctly saw that x can change along s. Masking the context removed the warning. No accuracy estimate for these seen examples.

Transfer covered all 62 parameter-bearing records selected across physics (55), engineering (2), geoscience (4) and statistics (1). Some formulas had appeared in preliminary format probes. Exact grouping by formula and surrounding strings gave 42 distinct windows. Similar editions and nearby overlaps remain. A separate agent read the windows without the program predictions. I committed the answers at 76452217 before opening the labels. Independent labeling and prediction ran concurrently. This is one reader's judgment about local support, with no external gold standard. Labels F, V, U mean all fixed, variation allowed or indicated, and uncertain.

| Policy | Supported approvals | Unsupported approvals | Agreed variation warnings | Other warnings |
|---|---:|---:|---:|---:|
| Assume all fixed | 6 | 36 | 0 | 0 |
| Refuse all | 0 | 0 | 0 | 0 |
| Any nearby “constant” | 5 | 9 | 0 | 0 |
| Single-letter binding | 0 | 0 | 0 | 0 |
| Evidence rules | 0 | 0 | 4 | 2 |
| Evidence rules, context hidden | 0 | 0 | 0 | 0 |

The reader judged 6 fixed, 15 varying and 21 uncertain. The rules approved none, raised 6 warnings and abstained on 36. Using all records instead of unique windows gives 9 fixed, 20 varying and 33 uncertain, still zero approvals. The forecast required at least two supported approvals and a strict gain over binding with no unsupported approvals, plus a supported variation warning. It failed. Runtime for the prediction pass was about 0.046 seconds, excluding source reconstruction, human effort and independent annotation.

**Cautions.** Agreement does not certify the reason. Two positive warning matches at 4308 and 19747 picked up finite differences rather than the decisive prose. For 4367 the rule mistook a factor on the left of an equality for a defined variable. Even the fixed labels are contestable. A constant product RC does not force both factors individually fixed. No rules or labels were tuned after opening the comparison.

## What the failures tell us

There are two mathematically different cases.

1. With independently unknown inputs, the [coefficient price](../../research/foundations/H1/DEPEND.md) states how far a correct answer can go without reading another term. A calculation that freezes all inputs before asking whether they matter can miss a quadratic effect entirely. [Eight exact examples](price.log) include a case where an input cancels at every order.
2. With a second equation available, it can replace an assumption. Two warnings in [Omta's oceanography text](https://batch.libretexts.org/print/Letter/Finished/geo-1269/Full.pdf#page=9) led to a [post hoc follow-up](../../research/preregistrations/DEPEND_PAIR.md). All 62 records yielded two pairs of different states with the same independent variable within 600 characters in one section. Exactly one mentioned each other's state. For this idealized pair, the program solved for all homogeneous quadratic combinations unchanged by the dynamics. It recovered squared speed up to scale, without assuming the common Coriolis factor fixed. Mask either equation or let the two factors vary independently and the certificate disappears. Flip one sign and a difference of squares survives, which is not squared speed. [Pair log](pair.log).

The search family and the natural pair were known when registering the second step. It is a replayable mathematical explanation of a selected link. No claim of autonomous discovery across unseen domains. The [network extension](../../research/foundations/H1/BALANCE.md) connects this mechanism to detailed balance in a different setting.

## Local replay

[Packet](REVIEW_PACKET.md). Generate fresh windows using sample.py in a new scratch directory from the original sibling library. Only identifiers, judgments and predictions are committed. The program treats replays of the 110 records as a fixed snapshot. The prediction file is ordered as document, offset, field, context key, other symbols, evidence classification, binding rule, nearby rule, masked result and matched cues. See [pair search](../../experiments/DEPEND/pair.py) and [input price checks](../../experiments/DEPEND/price.py).
