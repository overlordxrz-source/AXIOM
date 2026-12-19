# X10 draft: structure crossed with surface representation (NOT registered; 2026-12-19)

**Question (owner).** Does what a network learned from earlier problems help when the *structure* is new, when the *surface representation* is new, or when both are, against strong conventional and memory-based controls?

**Prior art in this repo.** X2 to X5: a frozen arithmetic body, new symbols (structure kept, names changed). X1: one hidden structure under three presentations. X9-R0 to R2: new rules, one fixed presentation. None crosses the two factors. Outside: in-context learners are reported to generalise to new functions of the trained class and to fail outside it ([2311.00871](https://arxiv.org/abs/2311.00871)); rule-by-attribute held-out splits exist in visual reasoning ([A-I-RAVEN](https://arxiv.org/abs/2406.11061)). Search summaries only were read. The factorial idea is not new.

## Objects
- **Hidden item** x = (u, v, w), uniform in (.05, .95)³.
- **Structure** = the rule that ranks items. Evidence: answered comparisons "which of these two goes first?".
- **Surface representation (format)** = a map from x to 24 raw numbers. No arm is given x or the map. Every format must let x be recovered (checked by a decoder), so no condition is harder only because information is missing.

## Factors
|level|structure|representation|
|---|---|---|
|familiar|a rule that was in the training pool|a format instance that was in training|
|middle (diagnostic)|a new rule of the trained grammar, near-copies removed|a new instance of a trained kind of format|
|unfamiliar|a rule outside the grammar, ≤ 95% agreement with every grammar rule|a kind of format never trained|

The owner's four conditions are the corners. The middle levels say *where* help stops.
**Unfamiliar rules and unfamiliar formats are written by a blind agent** who sees only the interface, not the training kinds or this draft.

## Arms
- **Network, direct:** in-context answer.
- **Learned representation:** the network's description of an item given the evidence, frozen, placed beside the raw numbers and read by the same fixed learner as the conventional arms. This is the H3-See measurement.
- **Conventional:** the fixed learner on raw numbers; on a kernel; on three principal components with the 12 hand-made features.
- **Memory, equal experience:** one scorer fitted per training task and stored; the best-fitting ones vote.
- **Memory, told (stronger than experience):** true rules and true format decoders, best-fitting pairs vote.
- **Controls:** untrained network; another problem's evidence; told x (ceiling).

## Fair comparisons
Two networks differ only in how many kinds of format they trained on (few, many), each trained for N and 4N steps.
- **Fixed compute:** few against many at the same number of steps.
- **Fixed exposure:** few at N against many at 4N, so each kind gets the same number of updates.

## Complementary knowledge
Every answer is stored. Measure: gain from adding the network to a fusion of the conventional and memory arms, with weights fitted on development tasks. An untrained network in the same place is the negative control.
