# X9 draft: learning to search better against learning to see better (NOT registered; 2026-12-19)

**Question (owner, 2026-12-19).** Does accumulating experience across domains change how a new problem is *represented*, so that reasoning that was expensive becomes cheap or directly available, even with no memory retrieved?

## The distinction, made measurable
A solver is a pair: a representation φ (how the problem is described) and a procedure S (what is done with the description).

|gain|what is held fixed|what experience may change|measured as|
|---|---|---|---|
|**search gain**|φ|S: order of candidates, retrieval, library, guidance|evaluations to a verified answer|
|**representation gain**|S, the same fixed learner, with no access to stored rules or past data|φ only|evidence (oracle labels) and computation for the same S to reach the same exactness|
|interaction|–|both|2 × 2 design: raw or learned φ × uninformed or experienced S|

"Directly accessible" means the fixed learner needs almost no evidence on the new family. A linear readout is the proposed meaning of "direct".

**Mechanisms, and where each belongs.**
|mechanism|changes|note|
|---|---|---|
|explicit relational library|search|X8|
|amortised inference, learned guidance|search|a learned proposal for the same programs (DreamCoder's recogniser)|
|shared representation learned over many families|**representation**|Baxter 2000 and Maurer, Pontil & Romera-Paredes 2016 (both from memory, not read); [Tripuraneni et al.](https://arxiv.org/abs/2006.11650); [Du et al.](https://arxiv.org/abs/2002.09434): the gain is provable when tasks are diverse and share a low-dimensional structure|
|knowledge compilation|representation|one expensive translation, then cheap queries|
|meta-learning|either|MAML-type methods are reported to learn representations ([2202.03483](https://arxiv.org/abs/2202.03483))|

**Consequence.** That shared representations *can* cut later evidence is already a theorem under stated assumptions (diverse tasks sharing a low-dimensional structure that also covers the new task). [GOAL (ICLR 2025)](https://proceedings.iclr.cc/paper_files/paper/2025/file/826aea2253363fe04e8c4991b2a8869e-Paper-Conference.pdf) already trains one model on routing, scheduling and graph problems and adapts it to others. What is open for us: does it happen across *different problem domains* that share only a deep invariant; does it grow with diversity; does it pay back its full cost; does it stay exact; and how does it compare with retrieval at equal experience.

## Pilot X9-R0 (exploratory): index rules from different fields
Many optimal-ordering problems share one invariant: swapping two neighbours never helps once items are sorted by a *key*. The key is different in each field. The system is shown only item attributes and answers to "which of these two goes first?".

|experience families|key|held-out families|key|
|---|---|---|---|
|shortest job first|u|Johnson's flow shop (**novel**)|−1/u if u < v, else 1/v|
|Smith, weighted jobs|u/v|Weitzman search (Pandora's boxes)|v − u/w|
|stacking, weight + strength|u+v|weighted jobs with random rework|u/((1−w)v)|
|minimum starting energy|u−v|jobs with two holding costs|u/(v+w)|
|series testing|u/(1−v)|||
|discounted weighted jobs|v e^(−2u)/(1−e^(−2u))|||
|weighted jobs with setups|(u+w)/v|||

- **Supplied to every arm equally, and so not discovered:** that a key exists (the exchange form). What is learned is how to see items.
- **Fixed learner S:** ridge-penalised logistic regression on φ(x_i) − φ(x_j). Same code and same penalty rule for all arms. At test time φ is frozen and nothing else from the past is available.
- **Arms for φ:** raw attributes · logarithms (the expert choice, it makes every ratio linear) · logs plus raw plus products · random network · trained on k = 1, 2, 4, 7 families · trained on scrambled experience · trained on 7× the data from one family. Plus a kernel learner on raw attributes, as the strong conventional option.
- **Search-type arm (memory, no new representation):** keep the 7 learned keys, choose the one that best fits the evidence.
- **Measures:** pair accuracy; share of 8-item instances ordered exactly optimally; evidence needed for 95%; labels and time spent on acquisition; number of new families needed to pay it back.
- **Added arm:** *compiled*, all 7 stored keys under every role assignment, used as features. This is explicit knowledge used as a representation, and the keys are told.
- **Copy check first** ([output](../../results/X9/copy_check.txt)). Johnson is the primary family.
- **Scope.** One instance format, with the exchange form supplied. This is multi-task representation learning already covered by theory. It calibrates the accounting. It is **not** a test across genuinely different domains.

## The decisive H3-See test (to be designed after R0 and X8 are read)
It needs families with **different instance formats** (vectors, matrices, subsets, machine assignments), written blind by a second agent from an external catalogue, not by us.
