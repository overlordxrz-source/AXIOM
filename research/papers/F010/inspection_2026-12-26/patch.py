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
pair \\((a,t)\\) is fixed independently of the random choices. This order
of moves matters once the queries are random. An adversary who could
choose \\((a,t)\\) after seeing which query strategy was drawn, but not the
slot, would always face a reader of the kind counted in \\(A^*(n,K)\\), so
the value would again be \\(A^*(n,K)\\).""")
sub('related work',"""Here the
input set is convex, but the decision is a discrete slot for a
threshold revealed after the measurements.""","""For convex sets that
need not be symmetric, their second paper~\\cite{KNU2} compares \\(n\\) adaptive or
randomized measurements with nonadaptive affine methods of rank at most
\\(2n-1\\) and limits the gain by a factor of order \\(n\\).
The sorted lists considered here form such a set, but the decision is a
discrete slot for a threshold revealed after the measurements, so the
target is not linear. Adaptation does not help in every problem on
monotone inputs. For the integral of a monotone function,
Kiefer~\\cite{Kiefer} showed that no deterministic adaptive method
improves on the worst-case error of the trapezoidal rule with the same
number of evaluations, and Novak~\\cite{Novak} found that adaptation helps
when it is combined with randomization (see the discussion
in~\\cite{GGM}). In the present problem deterministic adaptation already
helps when \\(2\\le K<n\\), and random queries help further. This is not
due to the discrete decision alone. When a single price stays unread,
estimating the linear quantity \\(\\sum_i\\lambda_i a_i\\) has the same
minimax error as inserting a threshold with a deterministic slot.""")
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
fixed sets uses only that \\(V\\) is increasing and \\(V(m)<2V(1)\\). With a randomized slot the best
fixed set therefore has regret \\(2^{-K}U^*(m)\\), and the saving from
adaptation has supremum \\(2/5\\). For either slot rule a single round is
strictly worse than two when \\(2\\le K<n\\), because \\(s_K>0\\).""")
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
For fixed \\(t>1/3\\), \\(G_p(t)\\) decreases in \\(p\\). At
\\(p_0=0.8114\\ldots\\) we have \\(\\max_tG_{p_0}(t)=p_0/32\\), with the maximum
at \\(t=0.43\\ldots>1/3\\), and \\((1-p_0)/16\\) is smaller. A smaller \\(p\\)
raises the first term at that \\(t\\), and a larger one raises the second.
So \\(p_0\\) is optimal. Such a \\(p_0\\) exists by continuity, since
\\(\\max_tG_p(t)-p/32\\) is positive at \\(p=0\\) and negative at \\(p=1\\).
Setting \\(p=32z\\) turns \\(G_p(t)=z\\) into a cubic equation in \\(t\\) with
discriminant \\(-z(63280z^3-4624z^2+116z-1)/16\\). At \\(p_0\\) the maximum is
a double root, so this discriminant vanishes. The cubic in \\(z\\) has
negative discriminant and hence only one real root, which is \\(p_0/32\\).
\\end{proof}""")
sub('last two queries: deterministic slot',"Adapting only the last two queries already saves a limiting fraction\nof \\(1/4\\)","With a deterministic slot, adapting only the last two queries already\nsaves a limiting fraction of \\(1/4\\)")
if 'noexact' not in sys.argv:
    sub('discussion: two prices',"improvement without determining the optimal distribution of queries.","improvement without determining the optimal distribution of queries.\nProposition~\\ref{prop:two} settles only the case \\(n=2\\), \\(K=1\\).")
    sub('who proved the two-price value',"to simplify the proof for randomized queries.","to simplify the proof for randomized queries. ChatGPT first proved the\ntwo-price value in Proposition~\\ref{prop:two}; the proof given here is\nClaude's.")
sub('checks named',"The computational checks cover selected cases.","The computational checks cover selected cases: grid versions of the\ngame solved from its definition for \\((n,K)\\) up to \\((5,4)\\), and the\ntwo-round reader evaluated exactly for \\(n\\le6\\).")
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
open('F010_suggested.tex','w').write(s); print(len(C),'changes'); [print('-',c) for c in C]
