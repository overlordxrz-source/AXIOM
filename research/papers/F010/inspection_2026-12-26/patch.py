"""Makes F010_suggested.tex from Astra's F010.tex (left untouched). Every change is one entry here; each old text must occur exactly once."""
import hashlib,sys
P='/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/F010.tex'; s=open(P).read(); assert hashlib.sha256(s.encode()).hexdigest().startswith('4e7725cd'),'another version of the preprint: check every change again'
C=[]
def sub(why,a,b):
    global s; assert s.count(a)==1,(why,s.count(a)); s=s.replace(a,b); C.append(why)
sub('abstract: supremum not attained',"has sharp supremum \\(4/13\\).","has supremum\n\\(4/13\\), which is not attained.")
sub('intro: direction of the move',"Moving the threshold\npast entry \\(i\\) changes the loss by \\(\\lambda_i(a_i-t)\\). Thus the decision is where to stop in a sequence of weighted comparisons.",
"Moving from slot\n\\(i-1\\) to slot \\(i\\) changes the loss by \\(\\lambda_i(a_i-t)\\). A slot\ntherefore has zero loss when it separates the entries below \\(t\\)\nfrom those above it.")
sub('definition of A',""" A(n,K)=\\inf_{\\text{strategies}}\\ \\sup_{a,t} c_a(j,t)
\\]
for deterministic queries and a deterministic slot. Write \\(A^*(n,K)\\)
for the corresponding value with deterministic queries and a randomized
slot, replacing loss by expected loss.""",""" A(n,K)=\\inf_{\\pi}\\ \\sup_{a,t}\\ c_a\\bigl(j_\\pi(a,t),t\\bigr)
\\]
for deterministic queries and a deterministic slot, where
\\(j_\\pi(a,t)\\) is the slot that strategy \\(\\pi\\) chooses from its
transcript on \\(a\\) and from \\(t\\). Write \\(A^*(n,K)\\) for the value
when the queries are still deterministic but the slot may be drawn from
a distribution depending on the transcript and on \\(t\\), and the loss
is replaced by its expectation.""")
sub('order of moves',"""In all randomized games the
pair \\((a,t)\\) is fixed independently of the random choices.""","""In all randomized games the
pair \\((a,t)\\) is fixed independently of the random choices. If the adversary learned the entire deterministic query policy drawn
by the reader before choosing \\((a,t)\\), while the slot draw remained
private, the value would be \\(A^*(n,K)\\). Each disclosed policy faces
the deterministic-query lower bound, and an optimal deterministic
query policy with a randomized slot attains it.""")
sub('related work',"""Here the
input set is convex, but the decision is a discrete slot for a
threshold revealed after the measurements.""","""For bounded linear targets on convex sets with bounded image,
Krieg, Novak and Ullrich~\\cite[Theorem~1.1]{KNU2} bound the
worst-case error of the best continuous affine algorithm of rank
at most \\(2q-1\\) by \\(27q\\) times the minimal error using \\(q\\)
adaptive deterministic or randomized continuous linear measurements.
Our information consists of coordinate queries and the decision is
an insertion slot chosen after the threshold is known.

For integration of nondecreasing functions from \\([0,1]\\) to
\\([0,1]\\) with \\(f(0)=0\\) and \\(f(1)=1\\), Novak~\\cite[Section~1]{Novak}
attributes to Kiefer~\\cite{Kiefer} the worst-case optimality of the
equally spaced trapezoidal rule among deterministic methods with
the same number of evaluations. For randomized integration,
Novak~\\cite[Theorems~1--3]{Novak} shows that adaptation improves
the optimal order of worst-case expected absolute error from
\\(q^{-1}\\) to \\(q^{-3/2}\\), where \\(q\\) counts function evaluations.

In our model deterministic adaptation helps whenever \\(2\\le K<n\\).
The same gain occurs for a linear target when \\(K=n-1\\).
With deterministic coordinate queries, the minimax absolute error
for estimating \\(\\sum_i\\lambda_i a_i\\) then equals \\(A(n,n-1)\\).
Indeed, if rank \\(i\\) is hidden in \\([\\ell,h]\\), the possible sums
form an interval of length \\(\\lambda_i(h-\\ell)\\). Its midpoint
has worst-case error \\(\\lambda_i(h-\\ell)/2\\), exactly the
deterministic insertion regret for that transcript.""")
sub('related work: rounds',"""values sufficiently to order the items.""","""values sufficiently to order the items. Erlebach, Hoffmann and
de Lima~\\cite{EHL} aim to minimize the number of rounds when several
such queries are made in parallel.""")
sub('Lemma 2.1: order of quantifiers',"""interval of
unqueried indices.""","""interval of
unqueried indices. The value interval of the run \\(\\{i+1,\\ldots,i+m\\}\\)
is \\((a_i,a_{i+m+1})\\), and its boundary slots are \\(i\\) and \\(i+m\\).""")
sub('Lemma 2.1: statement',"""For either choice of \\(V\\) in Theorem~\\ref{thm:main}, the least
guaranteed loss given the transcript, maximized over thresholds and
consistent lists, is
\\begin{equation}\\label{eq:run}
 \\max""","""Let \\(V\\in\\{U,U^*\\}\\), and let \\(\\mathcal C\\) be the set of sorted lists
that agree with the transcript. Let \\(\\sigma\\) range over point masses on
slots when \\(V=U\\) and over all probability distributions on slots when
\\(V=U^*\\). Then
\\begin{equation}\\label{eq:run}
 \\sup_{t\\in[0,1]}\\ \\min_{\\sigma}\\ \\max_{x\\in\\mathcal C}\\
 \\E_{j\\sim\\sigma}\\,c_x(j,t)
 =\\max""")
sub('Lemma 2.1: empty maximum',"with empty maximum zero. For any one run","where an empty maximum is zero. For any one run")
sub('strict lists: reference to the value',"conditional value remains \\eqref{eq:run}. This expression","conditional value remains the right side of \\eqref{eq:run}. This expression")
sub('sum equals s_K',"This geometric sum is \\(s_K\\), including the empty sum for \\(K=1\\).","It equals \\((2^K-1)/3\\) for even \\(K\\) and \\((2^K-2)/3\\) for odd \\(K\\),\nwhich is \\(s_K\\) in both cases, including the empty sum for \\(K=1\\).")
sub('strict lists: first queries',"""same lower bound as a supremum, irrespective of how the reader selects
its queries.""","""same lower bound as a supremum, irrespective of how the reader selects
its queries. The same argument, applied to the list for \\(M'\\) and to the
query sets containing the given first index, shows that the possible
first queries of optimal readers are unchanged as well.""")
sub('two rounds are needed, K=1, random slot',"""Thus \\(4/13\\) is the supremum of the fractional saving from adaptation.""","""For \\(K=1\\) we have \\(s_1=0\\), so \\(A(n,1)=N(n,1)\\) and adaptation saves
nothing. Hence \\(4/13\\) is the supremum of the fractional saving
\\(1-A/N\\) over all \\(1\\le K<n\\), and it is not attained. The argument for
fixed sets uses only that \\(V\\) is increasing and \\(V(m)<2V(1)\\). 
For deterministic queries and a randomized slot, the best fixed set
has regret \\(N^*=2^{-K}U^*(m)\\). Put \\(u^*=2(1-2^{-m})\\) and
\\(v=s_K/2^K\\). Then \\(1-A^*/N^*=u^*v/(1+u^*v)<2/5\\), with limit
\\(2/5\\) as both \\(K\\) and \\(m=n-K\\) grow. For either slot rule,
exactly two rounds of deterministic queries are necessary and
sufficient when \\(2\\le K<n\\).
Here a round is a batch of queries chosen before any of its answers
is seen. One batch is a fixed set, which is strictly worse because
\\(s_K>0\\).""")
sub('measurability',"""with
all choices measurable in the seed for each fixed input.""","""where,
for each fixed pair \\((a,t)\\), the queries and the slot are measurable
functions of the seed.""")
sub('eta explicit',"""is at most \\(r+\\delta/(2D)=D-\\eta\\) for some uniform
\\(\\eta>0\\).""","""is at most \\(r+\\delta/(2D)=D-\\eta\\), where
\\(\\eta=D-r-\\delta/(2D)>0\\) does not depend on \\((a,t)\\).""")
if 'noexact' not in sys.argv: sub('exact two-price value (optional)',"""Averaging over the reader's random
choices preserves this lower bound.
\\end{example}""","""Averaging over the reader's random
choices preserves this lower bound.
\\end{example}

\\begin{proposition}\\label{prop:two}
The value \\(A^\\circ(2,1)=0.025356\\ldots\\) is the real root of
\\(63280z^3-4624z^2+116z-1\\). It is attained by reading \\(a_1\\) with
probability \\(32z=0.8114\\ldots\\)
\\end{proposition}

\\begin{proof}
Let \\(p\\) be the probability of reading \\(a_1\\), and fix \\(0<t<1\\);
for \\(t=0\\) and \\(t=1\\) slots \\(0\\) and \\(2\\) have zero loss. The slot may
depend on the query through the seed, so all slot probabilities below are
conditional on the query.
If \\(a_1<t\\) is read, choose slot \\(2\\) with probability \\(\\alpha\\)
and slot \\(1\\) otherwise. If \\(a_2\\ge t\\) is read, choose slot \\(1\\)
with probability \\(\\beta\\) and slot \\(0\\) otherwise. In the other two
cases a zero-loss slot is known. For \\(\\alpha,\\beta\\) depending only on
\\(t\\), the loss on any list is at most the loss on whichever of
\\((0,0),(0,1),(1,1)\\) has the same entries below \\(t\\). These losses are
\\[
 \\tfrac18p(1-\\alpha)t,\\qquad
 \\tfrac18p\\,\\alpha(1-t)+\\tfrac14(1-p)(1-\\beta)t,\\qquad
 \\tfrac14(1-p)\\beta(1-t).
\\]
On these three lists no other slot does better, so the least possible
maximum \\(z\\) of the three numbers is the value for given \\(p\\) and \\(t\\).
Bounding \\(\\alpha\\) from below by the first number and \\(\\beta\\) from above
by the third, and inserting both in the second, gives \\(z\\ge G_p(t)\\) with
\\[
 G_p(t)=\\frac{t(1-t)}{1-t+t^2}
   \\left(\\frac{p(1-t)}8+\\frac{(1-p)t}4\\right).
\\]
Using only the first two lists, or only the last two, gives
\\(z\\ge pt(1-t)/8\\) and \\(z\\ge(1-p)t(1-t)/4\\). Conversely, let \\(z\\) be the
largest of these three bounds and take the smallest \\(\\alpha\\ge0\\) and
the largest \\(\\beta\\le1\\) that keep the first and third numbers at most
\\(z\\). The second number is then at most \\(z\\): if \\(\\alpha>0\\) and \\(\\beta<1\\)
this is \\(z\\ge G_p(t)\\); if \\(\\alpha>0\\) and \\(\\beta=1\\) it is
\\(z\\ge pt(1-t)/8\\); if \\(\\alpha=0\\) and \\(\\beta<1\\) it is
\\(z\\ge(1-p)t(1-t)/4\\); and if \\(\\alpha=0\\) and \\(\\beta=1\\) the second
number is zero.
Hence
\\[
 A^\\circ(2,1)=\\min_p\\max\\Bigl\\{\\max_tG_p(t),\\ \\frac p{32},\\
 \\frac{1-p}{16}\\Bigr\\}.
\\]
Let \\(M(p)=\\max_{0\\le t\\le1}G_p(t)\\), which is continuous by joint
continuity on the compact square. We have
\\(M(4/5)\\ge G_{4/5}(2/5)=12/475>1/40\\).
For \\(0<t<1\\),
\\[
 G_1(t)\\le\\frac{1-t}{32(1-t+t^2)}<\\frac1{32}.
\\]
The endpoint values are zero, so \\(M(1)<1/32\\). Thus some
\\(p_0\\in(4/5,1)\\) satisfies \\(M(p_0)=p_0/32\\). In particular,
\\((1-p_0)/16<p_0/32\\).

For \\(0\\le t\\le1/3\\), we have \\(G_p(t)\\le G_1(t)\\le G_1(1/3)=1/42\\),
since \\(t(1-t)^2\\) is nondecreasing there and \\(1-t+t^2\\) decreases.
As \\(p_0/32>1/40\\), every maximizer \\(t_0\\) at \\(p_0\\) lies in
\\((1/3,1)\\). At that threshold the coefficient of \\(p\\) in \\(G_p(t_0)\\)
is strictly negative. Decreasing \\(p\\) from \\(p_0\\) therefore raises
\\(G_p(t_0)\\), while increasing \\(p\\) raises \\(p/32\\). This proves
optimality and uniqueness of the query probability.

Set \\(z=p_0/32\\). The polynomial
\\[
 (1-t+t^2)(G_{32z}(t)-z)
 =(12z-1/4)t^3+(1/4-17z)t^2+5zt-z
\\]
is cubic since \\(p_0>4/5\\). It vanishes at the interior maximum
\\(t_0\\) and has a double root there. Its discriminant is
\\(-z(63280z^3-4624z^2+116z-1)/16\\). Since \\(z>0\\), the cubic
in parentheses vanishes. Its discriminant is \\(-10976000\\), so
it has exactly one real root.
\\end{proof}""")
sub('last two queries: deterministic slot',"Adapting only the last two queries already saves a limiting fraction\nof \\(1/4\\)","With a deterministic slot, adapting only the last two queries already\nsaves a limiting fraction of \\(1/4\\)")
if 'noexact' not in sys.argv:
    sub('discussion: two prices',"improvement without determining the optimal distribution of queries.","improvement without determining the optimal distribution of queries.\nProposition~\\ref{prop:two} settles only the case \\(n=2\\), \\(K=1\\).")
    sub('who proved the two-price value',"to simplify the proof for randomized queries.","to simplify the proof for randomized queries. ChatGPT supplied a proof of the two-price value. Claude developed\nthe argument presented in Proposition~\\ref{prop:two}, and Codex\nprovided the exact argument locating the maximizing threshold.")
sub('checks named',"The computational checks cover selected cases.","The computational checks cover selected cases. For \\(2\\le n\\le6\\) and \\(1\\le K<n\\), we solved finite restrictions\nof the game for both slot rules by backward induction from the loss\nfunction, using exact rational arithmetic. The 30 restricted values\nmatched Theorem~\\ref{thm:main}. These restrictions give lower bounds.\nSeparately, using Lemma~\\ref{lem:run}, we evaluated the two-round\nreader on all sorted lists with entries in \\(\\{0,1/4,1/2,3/4,1\\}\\)\nand on the witness inputs. None exceeded the claimed bound.\nThe general upper bound follows from the proof.")
sub('new references',"\\bibitem{GGM}","""\\bibitem{EHL}
T.~Erlebach, M.~Hoffmann and M.~S.~de Lima,
\\emph{Round-competitive algorithms for uncertainty problems with parallel queries},
Algorithmica 85 (2023), 406--443.
\\href{https://doi.org/10.1007/s00453-022-01035-6}{doi:10.1007/s00453-022-01035-6}.

\\bibitem{GGM}""")
sub('new references 2',"\\bibitem{KNU}","""\\bibitem{Kiefer}
J.~Kiefer,
\\emph{Optimum sequential search and approximation methods under minimum regularity assumptions},
J. Soc. Indust. Appl. Math. 5 (1957), 105--136.

\\bibitem{KNU}""")
sub('new references 3',"\\end{thebibliography}","""\\bibitem{KNU2}
D.~Krieg, E.~Novak and M.~Ullrich,
\\emph{On the power of adaption and randomization 2: Non-symmetric convex sets},
\\href{https://arxiv.org/abs/2610.33733}{arXiv:2610.33733} (2026).

\\bibitem{Novak}
E.~Novak,
\\emph{Quadrature formulas for monotone functions},
Proc. Amer. Math. Soc. 115 (1992), 59--68.

\\end{thebibliography}""")
# --- third round: editorial repairs asked for by the referee of 26 December, 20:18 (REFEREE_2.md); they act on the text made above
D=[]
def ed(why,a,b,n=1):
    global s; assert s.count(a)==n,(why,s.count(a)); s=s.replace(a,b); D.append(why)
if 'noreferee' not in sys.argv:
    ed('informed adversary: moved from 1.2 to the end of the proof of Theorem 5.1',""" If the adversary learned the entire deterministic query policy drawn
by the reader before choosing \\((a,t)\\), while the slot draw remained
private, the value would be \\(A^*(n,K)\\). Each disclosed policy faces
the deterministic-query lower bound, and an optimal deterministic
query policy with a randomized slot attains it.""","")
    ed('informed adversary: new place',"""bounds are strictly below \\(D\\), uniformly in \\((a,t)\\).
\\end{proof}""","""bounds are strictly below \\(D\\), uniformly in \\((a,t)\\).
\\end{proof}

The gain in Theorem~\\ref{thm:random} depends on keeping the query policy
secret. Suppose the adversary learned the entire deterministic query policy
drawn by the reader before choosing \\((a,t)\\), while the slot draw remained
private. The value would then be \\(A^*(n,K)\\). Each disclosed policy faces
the lower bound of Theorem~\\ref{thm:main} for deterministic queries, and an
optimal deterministic query policy with a randomized slot attains it.""")
    ed('two rounds: say for what',"""For either slot rule,
exactly two rounds of deterministic queries are necessary and
sufficient when \\(2\\le K<n\\).
Here a round is a batch""","""For either slot rule and
\\(2\\le K<n\\), one round of deterministic queries cannot attain the
minimax regret, and two rounds can. Here a round is a batch""")
    ed('checks: which restrictions, which range',"""we solved finite restrictions
of the game for both slot rules by backward induction from the loss
function, using exact rational arithmetic. The 30 restricted values
matched Theorem~\\ref{thm:main}. These restrictions give lower bounds.
Separately, using Lemma~\\ref{lem:run},""","""we restricted the lists and
thresholds to finite sets that contain the witness inputs from the proof
of Lemma~\\ref{lem:profile}, and solved the restricted games for both slot
rules by backward induction from the loss function, using exact rational
arithmetic. The 30 restricted values matched Theorem~\\ref{thm:main}.
Restricting the adversary can only lower the value, so these runs confirm
lower bounds only. Separately, for the same \\(n\\) and \\(K\\) and
using Lemma~\\ref{lem:run},""")
    ed('linear target: fixed queries too',"""The same gain occurs for a linear target when \\(K=n-1\\).
With deterministic coordinate queries, the minimax absolute error
for estimating \\(\\sum_i\\lambda_i a_i\\) then equals \\(A(n,n-1)\\).""","""When \\(K=n-1\\ge2\\), the same gain occurs for a linear target. With
\\(n-1\\) deterministic coordinate queries, the minimax absolute error
for estimating \\(\\sum_i\\lambda_i a_i\\) equals \\(A(n,n-1)\\) for adaptive
queries and the best fixed-set regret for fixed queries.""")
    ed('roadmap',"""compares full adaptation with adapting
only the last two queries.""","""compares full adaptation with the best
fixed set of queries and with adapting only the last two queries.""")
    if 'noexact' not in sys.argv:
        ed('roadmap: two prices',"""random choice of queries can
improve even on \\(A^*\\).""","""random choice of queries can
improve even on \\(A^*\\), and determines the value for two prices and
one query.""")
        ed('no division by p',"""Bounding \\(\\alpha\\) from below by the first number and \\(\\beta\\) from above
by the third, and inserting both in the second, gives \\(z\\ge G_p(t)\\) with""","""Adding \\((1-t)/t\\) times the first number and \\(t/(1-t)\\) times the third
to the second eliminates \\(\\alpha\\) and \\(\\beta\\), and gives
\\(z\\ge G_p(t)\\) with""")
        i=s.index("On these three lists no other slot does better"); j=s.index("number is zero.\nHence"); part=s[i:j]
        part=part.replace("maximum \\(z\\) of","maximum \\(y\\) of").replace("Conversely, let \\(z\\) be","Conversely, let \\(y_0\\) be").replace("numbers at most\n\\(z\\). The second number is then at most \\(z\\)","numbers at most\n\\(y_0\\). The second number is then at most \\(y_0\\)")
        k=part.index("Conversely"); part=part[:k].replace("\\(z\\ge","\\(y\\ge")+part[k:].replace("\\(z\\ge","\\(y_0\\ge"); assert '(z' not in part
        s=s[:i]+part+s[j:]; D.append('letters: y for the maximum, z only for p_0/32')
        ed('letters: Gamma(p) instead of M(p)',"M(p)","\\Gamma(p)",1); ed('letters: Gamma 2',"M(4/5)","\\Gamma(4/5)"); ed('letters: Gamma 3',"M(1)<","\\Gamma(1)<"); ed('letters: Gamma 4',"M(p_0)","\\Gamma(p_0)")
        ed('letters: zeta in Theorem 5.1',"|a_K-z|\\le\\delta/D,\\qquad z=1-Db_T","|a_K-\\zeta|\\le\\delta/D,\\qquad \\zeta=1-Db_T"); ed('letters: zeta 2',"when \\(z=0\\)","when \\(\\zeta=0\\)"); ed('letters: zeta 3',"treats \\(a_K\\) as \\(z\\)","treats \\(a_K\\) as \\(\\zeta\\)")
        ed('letters: zeta 4',"""\\min\\{a_i,z\\}\\ (i<K),\\qquad a'_K=z,""","""\\min\\{a_i,\\zeta\\}\\ (i<K),\\qquad a'_K=\\zeta,"""); ed('letters: zeta 5',"\\max\\{a_i,z\\}","\\max\\{a_i,\\zeta\\}"); ed('letters: zeta 6',"\\le |a_K-z|","\\le |a_K-\\zeta|")
open('F010_suggested.tex','w').write(s); print(len(C),'changes'); [print('-',c) for c in C]; print(len(D),'editorial repairs after the referee'); [print('-',c) for c in D]
