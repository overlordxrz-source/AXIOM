# F010 · Review of the proposed nine-page preprint

**Recommendation — keep 17 changes as written and revise six.** Include Proposition 5.3 with the exact argument below. Its value is correct. The draft uses numerical estimates at the one step where it needs to prove two strict inequalities.

I compared the open eight-page source (`4e7725cd`) with `F010_suggested.tex` (`5331cf77`), from AXIOM commit `8519787`. Line numbers below refer to that suggested version. Neither manuscript was edited. An independent AI reviewer checked the key arguments and replayed the companion script. Human peer review and priority remain open.

## Decisions on all 23 changes

| No. | Decision | Reason |
|---:|:---|:---|
| 1 | Keep | The saving approaches 4/13 but never reaches it at a finite budget. |
| 2 | Keep | Stating the direction of the slot change fixes the sign convention. |
| 3 | Keep | The strategy now determines the slot explicitly. |
| 4 | Revise | Specify disclosure of the full deterministic query policy, with any slot randomness kept private. |
| 5 | Revise | Narrow the literature comparison, cite Kiefer through Novak and state the scalar error criterion. |
| 6 | Keep | The rounds comparison is relevant. The cited work asks how many parallel rounds an instance needs. |
| 7 | Keep | The run boundaries and their slots are now explicit. |
| 8 | Keep | The slot distribution is selected after learning the threshold. In the closed-list model, continuity and compactness justify the maximum over completions and the minimum over distributions. |
| 9 | Keep | Zero is correct when every price is known. |
| 10 | Keep | Referring to the right side avoids promising a maximizing strict completion. |
| 11 | Keep | Both parity formulas give the floor, including the empty sum at one query. |
| 12 | Keep | Restricting the finite minimum to query sets containing the forced first rank preserves continuity. |
| 13 | Revise | The one-query exception and two-round necessity hold. Specify deterministic queries and derive the 2/5 limit. |
| 14 | Keep | Measurability in the seed for fixed input is sufficient here. |
| 15 | Keep | The chosen bound makes the improvement uniform over all inputs. |
| 16 | Revise | Keep the exact two-price result. Replace the unproved numerical optimizer step with the argument below. |
| 17 | Keep | The 1/4 limiting saving is correctly restricted to a deterministic slot. |
| 18 | Keep | The new special case still leaves the general randomized-query problem unresolved. |
| 19 | Revise | Credit the recorded contributions without claiming historical priority. |
| 20 | Revise | Describe the finite adversary, exact arithmetic and reader sample separately. |
| 21 | Keep | The Erlebach–Hoffmann–de Lima reference matches the journal article. |
| 22 | Keep | The Kiefer citation metadata agree with SIAM and Novak. Use indirect attribution in the text. |
| 23 | Keep | The second Krieg–Novak–Ullrich paper and Novak 1992 both support the qualified comparison below. |

## 16 · The exact two-price value

The optimal probability of reading the first price is approximately **0.81142329937236**. The resulting minimax regret is **0.0253569781053862…**. This assumes one query and an input pair fixed independently of the reader's random choices.

**Reduction, lines 595–631.** The three extreme lists suffice. On observing the first price equal to zero, slot 1 weakly dominates slot 0. On observing the second price equal to one, slot 1 weakly dominates slot 2. Thus arbitrary strategies on the extreme lists reduce to the two conditional probabilities in the draft. The same probabilities, used according to the observed price's side of the threshold, give the upper bound on interior lists. Ignore zero-probability branches.

One way to verify the three lower bounds is to average the three displayed losses with weights proportional to \(((1-t)^2,t(1-t),t^2)\). The conditional probabilities cancel and the result is \(G_p(t)\). The two adjacent pairs with weights \((1-t,t)\) give the other bounds after dropping nonnegative terms. The four clipping cases in the suggested proof are correct.

**Replace the end of the proof, from “For fixed” through the discriminant argument, lines 633–642.** Continuity alone locates a crossing somewhere. The following replacement also proves that the competing term is smaller and that the maximizing threshold is on the correct side of \(1/3\).

```tex
Let \(M(p)=\max_{0\le t\le1}G_p(t)\), which is continuous by joint
continuity on the compact square. We have
\(M(4/5)\ge G_{4/5}(2/5)=12/475>1/40\).
For \(0<t<1\),
\[
 G_1(t)\le\frac{1-t}{32(1-t+t^2)}<\frac1{32}.
\]
The endpoint values are zero, so \(M(1)<1/32\). Thus some
\(p_0\in(4/5,1)\) satisfies \(M(p_0)=p_0/32\). In particular,
\((1-p_0)/16<p_0/32\).

For \(0\le t\le1/3\), we have \(G_p(t)\le G_1(t)\le G_1(1/3)=1/42\),
since \(t(1-t)^2\) is nondecreasing there and \(1-t+t^2\) decreases.
As \(p_0/32>1/40\), every maximizer \(t_0\) at \(p_0\) lies in
\((1/3,1)\). At that threshold the coefficient of \(p\) in \(G_p(t_0)\)
is strictly negative. Decreasing \(p\) from \(p_0\) therefore raises
\(G_p(t_0)\), while increasing \(p\) raises \(p/32\). This proves
optimality and uniqueness of the query probability.

Set \(z=p_0/32\). The polynomial
\[
 (1-t+t^2)(G_{32z}(t)-z)
 =(12z-1/4)t^3+(1/4-17z)t^2+5zt-z
\]
is cubic since \(p_0>4/5\). It vanishes at the interior maximum
\(t_0\) and has a double root there. Its discriminant is
\(-z(63280z^3-4624z^2+116z-1)/16\). Since \(z>0\), the cubic
in parentheses vanishes. Its discriminant is \(-10976000\), so
it has exactly one real root.
```

I checked the polynomial identity and both discriminants symbolically. The independent reviewer also maximized the required probability as a function of the threshold and obtained the same root by rational bisection. The decimal value is a consequence of the proof.

## 4 and 13 · Information and query rounds

**Order of moves, lines 108–112.** A policy specifies what to query for every possible history. Knowing only the first rank is weaker. With four prices and three queries, both readers in the strict-improvement proof can start at rank 1, so revealing that rank need not erase the advantage. Suggested wording follows.

```tex
If the adversary learned the entire deterministic query policy drawn
by the reader before choosing \((a,t)\), while the slot draw remained
private, the value would be \(A^*(n,K)\). Each disclosed policy faces
the deterministic-query lower bound, and an optimal deterministic
query policy with a randomized slot attains it.
```

**Round count, lines 456–465.** One round means that the reader selects every index in the batch before receiving any answers from that batch. For deterministic queries, a single batch fixes the set. Under either slot rule the positive term \(s_K/V(1)\) gives a strict advantage for \(2\le K<n\). The construction attains the optimum in two rounds. One query cannot adapt. Replace the randomized-slot comparison with the following.

```tex
For deterministic queries and a randomized slot, the best fixed set
has regret \(N^*=2^{-K}U^*(m)\). Put \(u^*=2(1-2^{-m})\) and
\(v=s_K/2^K\). Then \(1-A^*/N^*=u^*v/(1+u^*v)<2/5\), with limit
\(2/5\) as both \(K\) and \(m=n-K\) grow. For either slot rule,
exactly two rounds of deterministic queries are necessary and
sufficient when \(2\le K<n\).
```


## 5 · Related work and the linear comparison

**Kiefer and Novak.** I checked the [SIAM record for Kiefer (1957)](https://epubs.siam.org/doi/10.1137/0105009). Its full text required access. I read [Novak's own copy, listed as paper 23](https://users.fmi.uni-jena.de/~novak/schrift.html), including the introduction, Section 2 and reference 7. The [published text](https://www.researchgate.net/publication/238870154_Quadrature_formulas_for_monotone_functions) gives the same attribution. Novak explicitly credits Kiefer with the deterministic result for nondecreasing maps of the unit interval into itself with fixed endpoint values 0 and 1. Novak's Theorems 1–3 compare randomized rules by worst-case expected absolute error. The nonadaptive rate is of order \(1/n\) and the adaptive rate of order \(n^{-3/2}\). The separate average-case analysis is unnecessary here.

There is also a short direct check of the deterministic claim. Answer each query at \(x\) by \(x\). The ordered sample locations, including the endpoints, create gaps of lengths \(d_i\). The two monotone staircase completions taking the lower or upper sample value on each open gap have integrals differing by \(\sum_i d_i^2\ge 1/(n+1)\). Any estimate misses one by at least half that amount. Uniform spacing attains the bound by averaging the lower and upper sums. This verifies the mathematics independently. The attribution to Kiefer still comes through Novak.

**Operator approximation.** [Krieg, Novak and Ullrich, Theorem 1.1, equation (1.2)](https://arxiv.org/pdf/2610.33733#page=2) permits continuous linear measurements for a bounded linear target, a nonempty convex domain and bounded image. Its comparison uses different measurement budgets. In F010 the reader can inspect individual coordinates only. With arbitrary linear measurements, one measurement could return the weighted sum itself.

**Parallel rounds.** [Erlebach, Hoffmann and de Lima](https://doi.org/10.1007/s00453-022-01035-6) compare round counts to the best count for an instance. An algorithm competitive by a factor of two need not finish in two rounds. F010 gives an absolute round count for a fixed total query budget.

**Suggested replacement in the related-work paragraph, lines 158–174.** Keep the existing first-paper citation and the subsequent paragraph on approximation and sorting.

```tex
For bounded linear targets on convex sets with bounded image,
Krieg, Novak and Ullrich~\cite[Theorem~1.1]{KNU2} bound the
worst-case error of the best continuous affine algorithm of rank
at most \(2q-1\) by \(27q\) times the minimal error using \(q\)
adaptive deterministic or randomized continuous linear measurements.
Our information consists of coordinate queries and the decision is
an insertion slot chosen after the threshold is known.

For integration of nondecreasing functions from \([0,1]\) to
\([0,1]\) with \(f(0)=0\) and \(f(1)=1\), Novak~\cite[Section~1]{Novak}
attributes to Kiefer~\cite{Kiefer} the worst-case optimality of the
equally spaced trapezoidal rule among deterministic methods with
the same number of evaluations. For randomized integration,
Novak~\cite[Theorems~1--3]{Novak} shows that adaptation improves
the optimal order of worst-case expected absolute error from
\(q^{-1}\) to \(q^{-3/2}\), where \(q\) counts function evaluations.

In our model deterministic adaptation helps whenever \(2\le K<n\).
The same gain occurs for a linear target when \(K=n-1\).
With deterministic coordinate queries, the minimax absolute error
for estimating \(\sum_i\lambda_i a_i\) then equals \(A(n,n-1)\).
Indeed, if rank \(i\) is hidden in \([\ell,h]\), the possible sums
form an interval of length \(\lambda_i(h-\ell)\). Its midpoint
has worst-case error \(\lambda_i(h-\ell)/2\), exactly the
deterministic insertion regret for that transcript.
```

The last equality holds transcript by transcript and therefore survives minimization over the same readers. With two hidden prices it can fail. For \(n=2,K=0\) the weighted sum has radius \(3/16\), whereas insertion costs \(U(2)=3/20\).

## 19 and 20 · Attribution and reproducibility

**Credit.** The project note `RANDOM_READS.md` records an earlier numerical observation and credits ChatGPT with a proof. Its author also rederived the value from the numbers before reading the proof package. That record supports credit within the project. It cannot establish global priority. The final proof also includes the correction from this review if adopted.

```tex
ChatGPT supplied a proof of the two-price value. Claude developed
the argument presented in Proposition~\ref{prop:two}, and Codex
provided the exact argument locating the maximizing threshold.
```

**What ran.** The original local checks covered formula and profile arithmetic in 306 cases through \(n=18\). An earlier independent reviewer also evaluated deterministic games at \((3,2)\) and \((6,4)\). Claude's report lists seven parameter pairs through \((5,4)\), including floating-point linear programs for mixed slots. Those are different tests. For this review I ran the accompanying `F010-check.py`, which uses only Python's standard library. The following wording is supported by that replay alone.

```tex
For \(2\le n\le6\) and \(1\le K<n\), we solved finite restrictions
of the game for both slot rules by backward induction from the loss
function, using exact rational arithmetic. The 30 restricted values
matched Theorem~\ref{thm:main}. These restrictions give lower bounds.
Separately, using Lemma~\ref{lem:run}, we evaluated the two-round
reader on all sorted lists with entries in \(\{0,1/4,1/2,3/4,1\}\)
and on the witness inputs. None exceeded the claimed bound.
The general upper bound follows from the proof.
```

Run `python3 F010-check.py` with Python 3.10 or later. Each small game uses a profile, its endpoint completions and the corresponding thresholds. The instances are built from the proposed formula, so the checks are targeted. The solver itself uses the loss matrix. For mixed slots it requires matching upper and lower bounds from the two players. The reader check comprises 3,698 quarter-grid evaluations plus 170 witness evaluations, including repeats.

As a separate control, forcing the first query to be 1, 2 or 3 in a three-price finite game gives \(1/32,1/40,1/16\), respectively. The cubic check brackets the root strictly between 0.0253569781053862 and 0.0253569781053863 and rejects an altered constant. The checks do not certify every possible first query, prove the continuum theorem, establish novelty or replace human review.
