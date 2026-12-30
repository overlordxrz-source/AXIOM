# A conserved quantity can favor the wrong equation

[Proof](../../research/foundations/H1/KEEP.md) · [Initial registration](../../research/preregistrations/KEEP.md) · [Follow-up registration](../../research/preregistrations/KEEP_RATIO.md) · [Independent agent review](../../research/reviews/REVIEW_KEEP.md)

**Both original tests failed.** The scan obtained one genuine conserved quantity against a target of two different papers. The three attempted sign predictions were all wrong. They came from one paper. The follow-up explains exactly why the simpler answer misled the program in this family, then recovers valid ratios. It also checks a mismatch in one initial-value problem.

## A concrete consequence for a published formula

An independent agent spotted an inconsistency in [arXiv:2402.09842, page 23, equations (119)–(120)](https://arxiv.org/pdf/2402.09842#page=23) while checking the source. It appears in both the local text and the arXiv PDF text checked in this session. We did not check other editions or priority.

Equation (119) is z′=(z−i)³ with z(0)=1+2i. The displayed solution in (120) is z=i+2/√(1−8t). It solves the differential equation on its real branch near zero, but starts at 2+i. Taking the initial condition in (119) as given, a solution is

    z(t) = i + (1+i)/√(1−4it),

using the branch of the square root equal to 1 at zero. This follows by differentiating (z−i)^(−2), which has derivative −2. The denominator does not vanish for real time. Substitution and the initial value are checked separately in [initial.py](../../experiments/KEEP/initial.py) and [initial.log](initial.log).

There is a second check from the search. Use the reciprocal of the returned expression, extended wherever its reduced denominator is nonzero,

    J = x(y−1) / [x²+(y−1)²]²,    z=x+iy.

J is 1/4 at the requested start and zero along the displayed solution. Their paths cannot meet at any regular point. This does not tell us whether the authors intended a different initial value or a different formula. Merely plugging in zero detects the discrepancy more cheaply. The invariant certifies a stronger statement about the whole path. This was an agent-assisted follow-up, not a mistake found autonomously by the sign predictor.

## What the fresh scan actually saw

The library format probe used IDs up to 49134. Procedures were committed at dd6da954 before the fresh run. The [scan log](scan.log) includes every accepted block with field, paper ID, source offsets, expanded vector field, sign votes and basis. The local Common Pile passages were preprocessed and may differ from current papers. No abstract, author, title, explicit initial condition or conservation statement was used to select a vote.

- 6,414 eligible full documents, 10,507 possible math blocks on a loose derivative test, 33 accepted by the much narrower grammar from 16 documents. Of the 33 blocks, 22 were pairs and 11 triples. The log accounts for the remaining 10,474. This grammar has very limited coverage.
- 31 distinct signed systems after removing two exact repeats. The key is the ordered state names and expanded right sides. This is not a grouping by scientific independence or by renaming. Warnings include notation confusion, missing equations and unspecified parameters. In particular prime marks may denote different objects, or differentiation with respect to a different variable. A no-hit establishes no absence of scientific structure in a paper.
- The solver assumes any extra letters can vary arbitrarily. This makes its identities robust to those values but loses identities requiring unprinted assumptions, a particular coefficient value or dependence on a parameter. Only polynomials through degree four with rational coefficients were searched. The reported basis is for the smallest successful degree, possibly augmented by a combination using every variable. A code of 5 means no hit through four.

**One valid positive.** [Transforming Stiffness and Chaos, equation (20)](https://arxiv.org/pdf/2402.17030#page=10) has a three-component system in which x+y+z is conserved. Its derivative cancels identically. Changing the sign of the final equation destroys this sum but leaves x+y−z. Reading any one equation in isolation cannot certify the sum, since the missing derivatives are unrestricted. The simple sum rival finds it too. The squared-norm rival finds no exact match.

**One false interpretation.** In [How many Fourier coefficients are needed?, page 4](https://arxiv.org/pdf/2107.10348#page=4), primes label another interval's endpoints. The formal difference-of-squares output concerns a fictitious derivative system. This does not count toward discovery. We retained the frozen score and the record. It is an abstention for both sign selectors.

## Predicting the sign

The last right side was made canonical by a positive leading coefficient before either sign was scored. The method chose the sign with a lower minimum conserved polynomial degree, through four. A tie was an abstention. The divergence rival chose the only sign giving identically zero divergence, abstaining otherwise. The constants use the same canonical coordinate system.

| Policy | Hits | Errors | Abstentions | Hits minus errors |
|---|---:|---:|---:|---:|
| Lower degree | 0 | 3 | 28 | −3 |
| Zero divergence | 1 | 4 | 26 | −3 |
| Always positive | 19 | 12 | 0 | 7 |
| Always negative | 12 | 19 | 0 | −7 |

The sign gate required five calls, 80% accuracy and a strict net-score win. It missed every condition. The three calls all concern the complex-polynomial systems in (89), (116) and (119) of the paper cited above. For degree d≥2, [the proof](../../research/foundations/H1/KEEP.md) gives no polynomial integral at any degree for the printed flow and one of minimum degree d+1 for the flipped flow. Thus increasing the search depth cannot fix this preference.

## What ratios recover, retrospectively

The [ratio search](ratio.log) tried 192 denominator choices across seven distinct two-state records with numerical rational coefficients. It reused the original sample, including the Fourier notation error. The dictionary uses factors of the two components and their squared magnitude. [Controls](ratio_controls.log) and direct derivatives check the resulting rational identities on their domains. The polynomial comparator Q=1 reproduced the original detection flags. This step makes no new sign guesses.

- The three wrong calls yielded rational invariants on their actual printed fields. At (89) a manually derived degree-two ratio is cheaper than the degree-four one the search returned. At (116) the returned expression is undefined on the paper's x=2 trajectory. Its reciprocal (x−2)y/[(x−2)²+y²]² is regular there for y≠0. At (119) the reciprocal gives the concrete check above. The two cubic examples have exact minimum rational degree four for either sign.
- Two more ratios are valid in [Eco-Evolutionary Dynamics of Bimatrix Games, (21)–(22)](https://arxiv.org/pdf/2208.13306#page=22), each for a single environment on the open unit square. No nonconstant smooth quantity is shared by the two fields there under arbitrary switching. The proof explains why. A statement about either mode alone cannot be promoted to the switched model.
- One case had no dictionary hit. The remaining case was the Fourier misreading. The five valid identities in two papers satisfy the post hoc formal target. The original science and sign results stay failed.

## How close was the search to optimal?

[Individual degree proofs](../../research/foundations/H1/KEEP_COMPLETE.md) and a [second independent agent review](../../research/reviews/REVIEW_KEEP_COMPLETE.md) settle all six genuine numerical planar systems in this follow-up. Four returned expressions attained minimum rational degree four. One had degree four where degree two sufficed. For the last, [a rescaled subsystem, equation (7)](https://arxiv.org/pdf/2210.06119#page=6), a separate proof excludes any nonconstant rational first integral. This is a retrospective, highly selected sample. Degree measures formula complexity in this limited representation class. It does not measure evaluation time or whether a particular trajectory hits a pole.

## Costs and replay

Initial scan 25.0084 s locally, of which 1.496 s was spent in the solver and within-record comparisons. The rest includes reading, extraction and logging. The exploratory ratio pass including source reconstruction took 4.22753 s. No speed claim. See [review packet](REVIEW_PACKET.md). Use controls2.log for the final pre-scan configuration. The earlier controls.log predates combining basis elements. All source data stay in the local library. Replays use separate scratch paths. The original controls, both scans, follow-up controls and initial-condition check had zero interpreter errors or warnings. The reviewer corrected a pivot-order issue in a separate scratch implementation after two assertion errors. The final independent calculation agreed with the original logs.
