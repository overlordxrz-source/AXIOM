# AXIOM | What should carry over?

**Research roadmap for Dimitar Vagalinski • 18 December 2026**

I used the supplied F010 PDF and your project reports through the X8 design stage. I could not inspect the live repository. I have no X8 outcomes. The propositions in the companion note are new proposals in this conversation, with no independent review or confirmed priority. This document is advice. It changes no registration or code.

## My recommendation

Give AXIOM one concrete job. **Learn which commitments still leave a good solution available.** The system should spend less effort finding a solution on a new family because it learned how choices interact elsewhere. It should also know when to abandon the analogy.

Consider someone who remembers every good opening to a puzzle. If one opening belongs to solution A and another to solution B, taking both can ruin every solution. Learning which combinations keep a solution alive is more valuable than memorising which pieces have appeared in wins. In the four-price example on page 6 of the note, every single opening works. Two candidate pairs have the same individual frequencies across minimal-cost covers. One costs twice as much as the other.

If I were allocating the next research cycle, I would give roughly half to finishing and interpreting X8, a quarter to trying to break the math in the note, and a quarter to a truly blind transfer test. If the math fails, preserve the smallest counterexample. Defer further formalisation until you know which statement is worth maintaining.

## 1. Separate three research questions

| Question | What would count | A tempting but insufficient result |
| --- | --- | --- |
| **Vagalinski, structural** | A specified map between two problem families preserves precisely defined good actions or combinations across a range of sizes. A theorem explains the boundary. | Shared success rates, or two problems with the same names shuffled. |
| **Vagalinski, discovery** | A fixed procedure finds a useful map on unfamiliar inputs without first obtaining the answer. Its cost beats a declared alternative over a declared horizon. | A human writes the map after solving both problems. |
| **HRLR, learning** | With the same tools and valid candidate plans, an agent that remembers relationships needs less work to reach verified solutions for new families. A controlled intervention removes the benefit. | A growing store happens to contain the precise algorithm needed on a test case. |

A proof for the first row can seed the other two. It cannot substitute for either. A fast solver can be a tool in all three.

### A precise working conjecture to try alongside the original

This is a proposal. Keep the owner's original wording intact. Fix a task population, admissible maps, action vocabulary, computational model, quality standard and horizon before any target results.

For task T and a commitment Y, let V_T(Y) be the best achievable loss after committing to Y and then adapting optimally. Let d_T(Y) = V_T(Y) − V_T(empty). For minimisation, Y is safe within tolerance e when d_T(Y) ≤ e. A commitment can be a forced opening, a batch, a partial plan, or a restriction on later queries. Specify which. With observations, evaluate at a stated history and define whether safety means preserving the local optimum or the starting guarantee. The two can differ on branches with slack.

**Structural version.** Across a named pair of non-equivalent families, a compact representation built without target optima lets a specified map preserve the safety of a nontrivial family of commitments. Require safe and unsafe examples. State the proportion or cost of decisions covered, including combinations. Rule out returning the empty commitment, always abstaining, encoding the full solution table, or hard-coding the task label.

**Learning version.** A learner with persistent relational memory can infer and use those maps within a fixed budget. Across new, independently chosen families, it reduces total cost to a valid result against the best preselected competing methods at the same quality. The advantage declines when the learned links alone are removed. Where the relationship breaks, the system can abstain or switch methods at a measured cost.

Neither formulation requires a single best path or a universal scalar measure of intelligence. If time, memory, information and error are all objectives, declare the constraint or tradeoff. Otherwise “most efficient” admits many incompatible rankings.

### Where the earlier evidence points

- **F010** supplies a rare exact ground truth for all budgets in one setting. The 30.77% is a limiting reduction in worst-case loss relative to fixing the whole read set. It says nothing about CPU savings. The earlier prefix reader already adapts in the last two positions.
- **F017–F027** show the danger of comparing a tie-broken path with a set, and of defining a mechanism by a particular policy representation. A failure of those proxy predictions stays a failure. It does not decide which actions are portable.
- **F028** found transfers 2.4–13 times as expensive as direct solution after review. A generic cutoff could perform as well. Charge the cost of finding the correspondence. Include generic moves as rivals.
- **X5–X7** separate having the parts, finding the correspondence and knowing the right tool. X6 never had two compatible pieces in the negative test. X7's review showed that a better baseline could decide the stalled cases. A timeout cannot diagnose an information deficit.
- **X8** is the first setup in this sequence that tests the owner's economic claim directly over time. It can reveal whether experience makes the next discovery easier. The holdout designer still knows the targets. That is a limitation even with a separate designer for the primitives.

## 2. Protect X8 while it runs

Leave every stamped file and primary metric intact. Before opening outputs, preserve any already available snapshots, candidate traces and random seeds with minimal overhead. If an extra comparison would disturb a timed run, replay it later under a separate label. If outcomes are visible already, count new evaluations as exploratory and use fresh families for confirmation. Do not send this roadmap or the proposed theorem to the blind designer before its freeze.

### The most important additional comparison

The described flat arm has whole rules and one edit. The linked library can combine pieces. A win over that flat arm can reflect a larger vocabulary of possible programs. Give a second control **the same fragments, types, assembly operations, legal complete programs, maximum depth, validation calls, search budget, and fallback**. Let it rank candidates from type constraints and single-piece frequency, without learned links. Retain the preregistered flat arm as well.

Run two different interventions if feasible.

1. **At one frozen checkpoint**, save the learned objects, then turn off only the learned ranking from their connections. Preserve the reachable candidate space. Repeat with links shuffled within compatible types while preserving degrees and usage counts as closely as possible. Report any mismatch, self-loops, isolated components or impossible shuffles. Compare against a simple conditional co-occurrence table too. This asks whether the information in the links helps now.
2. **From the start**, train the linked and unlinked systems separately on the same ordered data. Different candidate choices can change future learning. This asks whether the whole learning process helps over time. A replay cannot answer both questions.

A useful placebo replaces a source with another source matched on task size, tool frequencies and successful primitive counts. If it works equally well, the library may be exploiting general popularity. Randomise identifiers and ordering. Check for leakage through file paths, role names, objective signs, generator metadata and the text of failures.

### The curve I would want on the wall

Make read-only copies of the learner at several training stages. Give every copy the same fresh, unseen problems. Run probes in isolated clones with no updates flowing back to training or across probes. Evaluate at common sizes, on repeated and genuinely new families separately. Keep the validation set for choosing a recipe separate from the final score set. A comparison of early easy tasks with late hard tasks cannot reveal the effect of accumulated experience.

For each family show these figures.

- **Discovery** — cost and success rate of reaching the first independently checked plan on a previously unseen family. Separate first correct instance, first reusable recipe that passes fresh instances, and a proof for the entire family.
- **Use** — cost to run, check, repair and, if needed, abandon a plan on subsequent instances. Include failures and timeouts. For a capped experiment report solved fraction at the cap alongside time charged to all attempts.
- **Lifetime** — initial discovery plus all retrieval, failed trials, communication, memory updates, solver calls, verification and fallback. Give wall-clock and CPU time, peak memory and any model charges separately. On shared hardware use paired trials with random order. Include preprocessing for each arm.
- **Harm** — extra cost on tasks with no useful precedent, false acceptance, and the worst few failures. Require a verified answer or a clearly marked abstention. Give exact and approximate performance separate tables. A trap can have an optimum even if none of the allowed recipes solves it exactly.

For a fixed repeated workload with extra setup cost D and steady per-instance costs b for a baseline and h for HRLR, the simple break-even horizon is ceil(D / (b − h)) when D is positive and b > h. If the saving is nonpositive there is no break-even for that workload. For a changing stream, plot actual cumulative differences and say whether the lead persisted. If the reference time is censored by a timeout, report the censoring or a bound.

**Five training orders on the same six families do not yield 30 independent tests of domain transfer.** Report every family and order. A candidate implied by the same textbook rule under relabelling is a useful control. Give it a separate label. A near-optimal objective on examples proves neither optimality nor the validity of a general rule.

| What happens | What I would do next |
| --- | --- |
| Connected wins against whole rules only | Keep program composition. Check whether the link representation is needed at all. |
| Connected beats unrestricted flat and matched shuffles, but simple co-occurrence ties it | Use the simpler memory. Test whether the effect survives new families. |
| Links improve search, but cumulative cost stays worse | Report a discovery advantage and its price. Profile the largest cost before adding training. |
| The benefit grows only on repeat problems | Call it useful caching. End the cross-domain claim for that version. |
| It first solves a new composition faster, safely, and breaks even against strong methods | Freeze it. Have someone who has never seen the code design the next stress test. |
| The best tools already cover everything cheaply | Close the benchmark. A large synthetic search space created by padding it with bad tools would weaken the evidence. |

## 3. A test for AXIOM after X8

### What I would store

For each useful discovery store a small program plus its assumptions, a way of checking them, the commitments it permits, an example where it fails, a verification procedure, measured costs and source provenance. Record failure as narrowly as possible. A failed search, wrong symbol map, failed precondition, false proof and exhausted budget are different events. If the same components start working after changing one condition, keep that distinction.

At runtime, retrieve several candidates, state what each requires, check a cheap distinguishing condition, propose a commitment, and look for a witness that a good continuation remains possible. Save the new link only if it improves later held-out prediction or discovery after storage and search costs. Keep an exact fallback when available.

### A concrete calibration exercise

Use the companion note as public practice material once the mathematics is checked. Give a system the ability to compute a maximum-weight chain in an order and to test the result of forbidding a vertex. Ask whether a batch of early observations preserves minimax performance in the one-unread problem. The separations in the note give three levels.

1. **Compatible pieces.** Under equal weights on a chain of length four, compare the batches {1,3} and {1,2}. Both start with 1. The two possible partners occur equally often among minimum covers.
2. **A clash only visible jointly.** For any m, the two problems on page 6 have identical loss on every batch of size less than m, yet a specified size-m batch doubles the loss on just one problem. The original order is still visible. This limits prediction from the smaller scores alone. A compact graph can encode the whole answer. A graph learner can reason about a group of choices even when links are pairwise.
3. **A point where transfer should stop.** In the original n=4, K=2 example, both tasks start at the same place but need disjoint second actions at the same observation. Measure if the system reuses the first step and re-evaluates at the right point.

No claim of blind discovery can use these exact examples once their answers have been given. They are unit tests. No speed claim can rely on beating brute force when direct longest-chain computation is available.

### The next genuinely blind test

Have a separate problem author work after the search language and ranking method are frozen. Give that author the type of input and the loss contract. Keep the source-to-target map, generators, validation tests and reference answers out of the learner's context. Include unrelated tasks and pairs where an attractive partial analogy becomes wrong after one further decision. Select the evaluation families before checking which implementation wins. Record whether the task author and source author knew each other's examples.

A useful direction is transfer of **optimality certificates**. For example, in shortest paths, potentials satisfying every edge inequality supply a lower bound. A path of tight edges can attain it. In a minimum-cost assignment, row and column prices satisfying all pairwise cost inequalities give another lower bound. A perfect assignment of tight pairs attains it. In both cases individual tight edges can be incompatible. The transferable question is whether a proposed partial solution can be extended to a feasible tight solution. The remaining feasibility check is different in each problem. Charge that check and compare to direct shortest-path or matching algorithms, a general linear-programming tool, and an explicit textbook primal-dual strategy. The analogy is well known. Use it to debug the design before testing a genuinely withheld pair.

A more revealing control gives the learner correct source material with the proof or failure condition stripped away, at the same retrieval budget. If the failure examples help it reject near-misses early, that is evidence about how experience should be stored. If a hand-written precondition check solves the task, preserve it as a tool.

## 4. Mathematical review before expanding F010

Ask a fresh reviewer to work from the problem definitions and attack the proof, then compare code. The supplied draft is the reference I used. A later local manuscript may differ.

1. Check the general run formula, the residual tail estimate and all endpoint cases. Test whether a forced opening deep in the suffix escapes the modified hard-profile argument. Inspect worst loss over completions separately from loss on the witness itself.
2. Check the direct-sum argument for the interval recurrence under arbitrary interleaving. Look for an equality-boundary error. Reimplement a small direct minimax solver from the decision loss before reading the checker.
3. Check the claim about a fixed batch when labels form a partial order. A deleted candidate must remain available as a separator. Attack the equivalence to a minimum vertex cover, the four-item conflict, and the m-chain construction.
4. Check the two-objective relative factor independently, including the timing of when the goal is revealed. Test the counterexample outside the weight assumption. Reconcile the alternative two-round policy with F020–F021's definition of a skip before suggesting any change to historical readings.
5. Keep all of this on a separate branch or note. If the arguments stand, the highest-value addition to the paper is the two-batch policy and all optimal openings. The partial-order result and the price of delayed objectives may deserve their own treatment. Seek an external human specialist's critique when the owner approves sharing. The earlier Lean work covers its stated layers alone.

A priority search should include optimal recovery of monotone sequences, information-based complexity with parallel queries, adaptive sampling of isotone functions on partial orders, weighted order polytopes, algorithms with predictions for sets of optima, and minimum cuts of critical paths. Search by equivalent statements as well as the project's terminology.

## 5. Reading list that changes the decisions

- [Zhang et al., AutoKT, December 2026 preprint](https://arxiv.org/abs/2612.21047) and [the experience pool](https://arxiv.org/html/2612.21047v1). Source-solver transfer across domains is already being studied. Their repeated within-domain migrations accumulate decisions and fixes. Benchmark the incremental contribution of learned links and the cost of getting a certified result.
- [Ellis et al., DreamCoder](https://arxiv.org/abs/2006.08381) and [Mendez and Eaton, Lifelong Learning of Compositional Structures](https://arxiv.org/abs/2007.07732). Distinguish a more expressive program library from learning how to search it.
- [Sakaue and Oki, NeurIPS 2022](https://arxiv.org/abs/2205.09961) and [ICML 2023](https://proceedings.mlr.press/v202/sakaue23a.html). In their discrete convex setting, closeness to an optimal set can control computational work. This is a concrete precedent for the owner's insistence on multiple equally good solutions.
- [Abel et al., Value Preserving State-Action Abstractions](https://proceedings.mlr.press/v108/abel20a.html). Compare what is preserved, what has to be supplied, and what costs are charged for discovery.
- [MIT notes on duality](https://courses.csail.mit.edu/6.854/21/Notes/n12-duality.html), [Cornell notes on weighted independent sets](https://www.cs.cornell.edu/courses/cs4820/2025sp/notes/05-WIS.pdf), and [Jain, Klauck and Santha on direct sums](https://arxiv.org/abs/1004.0105). Background for the proposed reductions. These do not independently verify this note.

These sources help position the project. Priority remains unverified.

## Paste into the research session after the blind freeze

> Finish X8 as registered. Preserve any available library checkpoints and candidate traces without disturbing the run. Keep the next comparison separate and timestamp it before fresh outcomes. Give a control exactly the same fragments, composition freedom, reachable programs, budgets and verifier as connected memory. Remove only the learned links. Include simple co-occurrence and type-preserving rewires. At early and late checkpoints, use isolated copies on the same genuinely unseen families. Measure cost to the first verified solution separately from later reuse, charge every failure and fallback, and show total cost against the strongest conventional baselines. Report by family. If the control ties connected, keep the simpler explanation.
>
> Separately, audit the attached seven-page proof note from first principles before editing the F010 manuscript. Prioritize the claimed complete opening set, two-batch reader, and equivalence between safe query batches and minimum vertex covers. Try to refute the four-price and m-chain examples. Log this as exploratory work. A hand-derived mathematical bridge and automatic, cost-effective discovery are separate claims. Preserve the current stamps and the two-job rule.
