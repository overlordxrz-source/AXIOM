# Two familiar motions hidden in textbook equations

**The registered test failed.** The system found 21 rational changes of coordinates including three beyond affine changes. Every accepted law fit one of the two supplied methods. This leaves no natural rejection in the sample. Constructed counterexamples passed, but they cannot fill that gap. The text reader also mistook some changing quantities for constants.

[Registration](../../research/preregistrations/RELAY.md) · [Proof and cost](../../research/foundations/H1/RELAY.md) · [Two clocks](../../research/foundations/H1/RELAY_CLOCK.md) · [Independent agent review](../../research/reviews/REVIEW_RELAY.md)

## What the finder did

The two supplied laws were [constant acceleration](https://phys.libretexts.org/Bookshelves/College_Physics/College_Physics_1e_%28OpenStax%29/02%3A_Kinematics/2.05%3A_Motion_Equations_for_Constant_Acceleration_in_One_Dimension) (local 834) and [Chong's exponential example](https://phys.libretexts.org/Bookshelves/Mathematical_Physics_and_Pedagogy/Computational_Physics_%28Chong%29/10%3A_Numerical_Integration_of_ODEs/10.02%3A_Forward_Euler_Method) (6383). Both templates are coded by hand. The program checks that the formulas occur in the local copy. It searches for a rational change of the dependent variable without changing time. It does not choose the donors from the library.

The three cases requiring nonlinear coordinates are easy to check by differentiation. Here u is the state, and a prime denotes change with respect to the independent variable.

| Original | What the program found | Motion in the new coordinate |
|---|---|---|
| u′ = u² | H = −1/u | H′ = 1 |
| u′ = 1/(u+1) | H = u²/2 + u | H′ = 1 |
| u′ = u²−1 | H = (u−1)/(u+1) | H′ = 2H |

These come from [classification](https://math.libretexts.org/Courses/Lake_Tahoe_Community_College/MAT-204%3A_Differential_Equations_for_Science_%28Lebl_and_Trench%29/01%3A_Introduction/1.03%3A_Classification_of_Differential_Equations) and [two exercises](https://math.libretexts.org/Courses/Lake_Tahoe_Community_College/MAT-204%3A_Differential_Equations_for_Science_%28Lebl_and_Trench%29/02%3A_First_order_ODEs/2.E%3A_First_order_ODEs_%28Exercises%29), each with a duplicate. At the registered start u=2 in the last case, H starts at 1/3 and follows exp(2t)/3. Inverting near that point predicts the first five coefficients of u after its constant term as 3, 6, 11, 20 and 182/5. These are exact local predictions conditional on the input equation. The program was never scored on guessing measurements or recovering an author's answer key.

One interesting connection after inspection was [savings and terminal speed](../../research/foundations/H1/RELAY_CLOCK.md). The search assigned the same method to both. The human-selected comparison shows how a shared representation can yield a false prediction when the two clocks are equated. There is also a [family with an exact minimum cost](../../research/foundations/H1/RELAY.md) for computing the forward change of coordinates. Those deductions came after the scan.

## What the numbers cover

[Original log](scan.log) and [replay after parser fixes](scan2.log) give document IDs, zero-based decoded offsets of the opening math delimiter, snippets, links, maps and predictions. Of 7,220 local mathematics sections, 452 math spans had an equality and the selected derivative notation. The restricted grammar accepted 48 in 21 sections. Reasons for the remaining 404 were time or command 196, multiple matches/equalities 142, notation 12, powers 2, function ambiguity 37, zero or invalid flow 10 and scope 5. This is a tiny selected slice. The detector misses other derivative conventions entirely.

Renaming state and constants then deduplicating verbatim normalized laws left 21. Signs and coefficients can produce different entries in the same family. These are neither independent samples nor 21 distinct mechanisms. The gate required a strict gain over both simple selection rivals, a non-affine transfer for each law, and at least one source law outside both classes. Only that last condition failed.

| Rule | Formal fields covered out of 21 |
|---|---:|
| Title cosine, correct coordinate given if class right | 9 |
| Always exponential, same assistance | 12 |
| Affine changes only | 18 |
| Rational changes | 21 |
| Direct time derivatives from the equation | 21 |

Title cosine picked the line every time, including ties. It is a weak wording check. All 21 equations are separable locally away from zeros and poles by integrating 1/F. Direct differentiation also recovered all 105 coefficients. In particular this experiment gives no advantage over a solver that already knows calculus. The search does give explicit reusable coordinates and tests whether such coordinates exist.

The first run took about 8.74 s to read, scan and log the library slice, 0.043 s to choose and check maps including title comparisons, 0.011 s to specialize and predict, and 0.041 s to check the predictions directly. These are single local timings with different logging costs. There is no end-to-end speed claim or charge for human template design. Both [original controls](controls.log) and [hardened controls](controls2.log) completed. The original and both replay pairs contain zero interpreter errors or warnings.

## The reading problem

A post-run context audit flags at least 14 of 48 occurrences, involving eight distinct formal laws. These flags describe why the original score cannot be read as a count of physical or semantic transfers. No exclusions or rescoring.

- Documents 13159 and 30702 use M and N as functions. Documents 13160 and 30703 include a general characteristic equation and a concrete x varying along the path. Six occurrences. For the concrete case the program reads u′+u=x with x fixed, whereas the next text gives x=s+ξ. At s=0 both models can give the same first derivative. The varying model adds exactly 1 to u″, changing the second series coefficient by 1/2.
- Documents 30976, 30985, 37090 and 37099 use charge and current. Four occurrences of i=dq/dt do not imply constant current.
- Document 17009 contributes two answers and a related-rates datum. Document 37182 gives a substitution derivative. These four are auxiliary fragments. Other accepted equations also appear as examples or intermediate steps.

The reviewer found two additional parser counterexamples in synthetic inputs. At eb3ebb20 literal @ could be treated as a second occurrence of the derivative token and an unbraced power 02 could be taken as two. Both inputs are now rejected and covered by controls. A further counterexample joined two spaced digits into one number. The [last control](controls3.log) requires rejection in that case too. All 93 non-timing scan lines reproduce exactly in the [final replay](scan3.log). This parser is not a general TeX reader.

**Next discriminator.** Before applying a donor, identify which symbols may vary and which arguments they depend on. Withhold a nearby defining equation and require an explicit abstention or a conditional statement when its absence changes the prediction. Test against the simple rule of rejecting all unexplained symbols. The corpus gate above stays closed.

## Replay

From the repository root with the existing sibling AXIOM-Library and SymPy 1.14.0, run the two commands in the [review packet](REVIEW_PACKET.md) into new scratch logs. No network or external model is involved. Log order follows the local document database. Times vary. The proof assumes rational functions with independent constant parameters. Code and data processing limitations do not change that mathematical assumption.
