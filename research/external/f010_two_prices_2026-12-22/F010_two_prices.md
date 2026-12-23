# F010 • Two prices, one read and two ways to time the threshold

**Independent working note for AXIOM · 22 December 2026**

This calculation uses the December 18 model and the reported $1/36$ upper bound. I did not have Claude’s new short proof. This is a separate derivation for review. It makes no claim of novelty. A smaller achievable loss sharpens an upper bound and is consistent with the earlier bound.

## The claim to check first

For $0\le x\le y\le1$, weights $(1/4,1/8)$, one read, and a final randomized insertion, the following are my proposed exact minimax expected losses. The input pair is fixed before the read coin is drawn. The threshold is always **revealed** after the read. The adversary never sees the private randomness of the final insertion in advance.

| What the adversary can do | Probability of reading $x$ | Worst expected loss |
|---|---:|---:|
| Reader has to choose one fixed index | 1 | $1/32=0.03125$ |
| Adversary may pick $t$ after seeing which index was read | 0.81281478665660 | 0.02680310905888 |
| Adversary fixes a common $t$ before seeing the read coin | 0.81142329937236 | 0.02535697810539 |

Both random-read rows improve on $1/36=0.027777\ldots$. The distinction is between $\sup_t\mathbb E_I$ and $\mathbb E_I\sup_t$, where $I$ is the random read. Neither row allows the adversary to pick the input list after learning $I$. If it can do that too, each branch can be attacked separately and the best choice reverts to $1/32$.

### A short rational certificate, valid in both random-read rows

1. Read $x$ with probability $4/5$, otherwise read $y$.
2. If $x$ was read and $x\ge t$, put $t$ before both. If $x<t$, include $x$ on the left of $t$ and also include $y$ with probability $q_x(t)=[1-(52/100)^2(1-x)/(t-x)]_+$.
3. If $y$ was read and $y\le t$, put $t$ after both. If $y>t$, keep $y$ on the right and also leave $x$ on the right with probability $r_y(t)=[1-(73/100)^2 y/(y-t)]_+$.

The branches with denominators zero are never used. Here $[z]_+=\max(0,z)$. Section 1 reduces the check to three lists. Their expected costs, allowing separate thresholds on each branch, are bounded by

$$
\begin{aligned}
(0,0)&:\quad (1/10)(.52)^2=.027040,\\
(1,1)&:\quad (1/20)(.73)^2=.026645,\\
(0,1)&:\quad (1/10)(.48)^2+(1/20)(.27)^2=.026685.
\end{aligned}
$$

Thus even this simple policy gives $169/6250<1/36$. This certificate alone can be checked independently of the optimality argument below.

## 1. Why three lists suffice

The slot places $j$ prices to the left of $t$. A price on the wrong side incurs its weight times the distance to $t$. Known prices can always be classified correctly while weakly reducing every possible loss, by sortedness.

Let $p$ be the probability of reading $x$ and set $a=p/8$ and $b=(1-p)/4$. When $x=0$ is observed, let $q(t)$ be the conditional probability of putting $y$ on the left. When $y=1$ is observed, let $r(t)$ be the probability of putting $x$ on the right. For any strategy, the three lists yield these necessary costs, after removing dominated choices. The factors $a,b$ already include read probabilities.

| List | Contribution from reading $x$ | Contribution from reading $y$ |
|---|---:|---:|
| $(0,0)$ | $a t(1-q(t))$ | $0$ |
| $(1,1)$ | $0$ | $b(1-t)(1-r(t))$ |
| $(0,1)$ | $a(1-t)q(t)$ | $bt r(t)$ |

Here are two sufficient extensions from these endpoint rules. They depend on the timing.

**Common threshold.** Use $q(t)$ whenever $x<t$ is observed, and $r(t)$ whenever $y>t$ is observed. In the other branches the slot is determined without error. For $x<t<y$, each branch is bounded by the matching entry of the last row. For $y\le t$ only the first branch can err and for $x\ge t$ only the second can err. The corresponding bounds are the first and second rows.

**Threshold can depend on the read.** Let $A,B$ be the suprema of the first column on $(0,0),(0,1)$ respectively and $C,D$ the suprema of the second column on $(1,1),(0,1)$ respectively. The three endpoint lists force at least $\max\{A,C,B+D\}$. To extend the strategy to the interior, **rescale the threshold to the remaining interval**. Use $q((t-x)/(1-x))$ when $x<t$ is observed, and $r(t/y)$ when $y>t$ is observed. The other branches are exact.

With $x$ known and $t>x$, the expected cost contribution is convex in the unknown $y$ on $[x,1]$ because it is a nonnegative combination of positive parts of affine functions. Its values at $y=x$ and $y=1$ are at most $(1-x)A$ and $(1-x)B$ by rescaling. Linear interpolation bounds this branch by $(1-y)A+(y-x)B$. Likewise given $y$, the endpoints $x=0,y$ give costs at most $yD,yC$, so the second contribution is at most $(y-x)D+xC$. The two bounds hold for separately chosen thresholds, and their sum is
$$
(1-y)A+(y-x)(B+D)+xC\le\max\{A,B+D,C\}.
$$
The endpoint cases $x=1$ or $y=0$ are exact on the respective known branch. This proves sufficiency.

**Correction during testing.** Extending the same unscaled endpoint rule to both timing models was a mistake in my first draft. For the simple rational policy without rescaling, $(x,y)=(.60,1)$ and thresholds $.61$ after reading $x$ and $0$ after reading $y$ give loss exceeding $.0376$. The interpolation argument and the certificate above use the corrected policy. The checker retains this failure as a negative control.

## 2. A threshold fixed before the read coin

At a fixed $p,t$ with $0<t<1$, suppressing the first two rows below a budget $d$ requires

$$
q\ge [1-d/(at)]_+,\qquad r\ge [1-d/(b(1-t))]_+.
$$

Use the smallest admissible probabilities to minimize the third row. A zero-weight branch is omitted. Expanding the sum of two positive parts as the maximum of four expressions gives the exact pointwise value

$$
d_p(t)=\max\left\{at(1-t),\,bt(1-t),\,
\frac{t(1-t)[a(1-t)+bt]}{1-t+t^2}\right\}.
$$

At $t=0,1$ the value is zero. Since $t$ is revealed before choosing the slot, the strategy can realize these probabilities for every $t$ with the same $p$.

Define

$$
g(t)=\frac{(1-t+t^2)/(4t(1-t))-(1-t)}{t}.
$$

The third term is at most $a/4$ at every threshold exactly when $b/a\le\inf g$. The derivative is
$$
g'(t)=\frac{5t^3-10t^2+8t-2}{4t^3(1-t)^2}.
$$
The numerator is strictly increasing, since its derivative has negative discriminant and positive leading coefficient. It changes sign between $1/3$ and $1/2$. Let $h$ be its unique zero there. Then $g(h)$ is the minimum and $0<g(h)\le g(1/2)=1/2$. Positivity follows also from $1-t+t^2-4t(1-t)^2=(1-2t)^2(1-t)+t^2$.

Set $p_*=2/(2+g(h))$. Then $b/a=g(h)<1$, so $a/4=p_*/32$ is attained and is an upper bound everywhere. For $p>p_*$ the first term at $t=1/2$ is strictly larger. For $p<p_*$ the third term at $t=h$ is strictly larger because its slope in $p$ has the sign of $1-3h<0$. These two tests prove optimality.

$$
\boxed{V_{\rm fixed}=p_*/32=0.0253569781053862\ldots}
$$

As a cross-check, $p=2/3$ gives $a=b=1/12$. The third term peaks at $t=1/2$ and yields exactly $1/36$.

## 3. A threshold chosen after seeing the read index

For a target $d>0$, the same lower limits on $q,r$ apply pointwise to the first two rows. With their smallest admissible values, the largest first-column cost on $(0,1)$ is
$$
\sup_{0<t<1}a(1-t)[1-d/(at)]_+=(\sqrt a-\sqrt d)_+^2.
$$
For $0<d<a$ maximize at $t=\sqrt{d/a}$, and for $d\ge a$ the expression vanishes. The other column gives $(\sqrt b-\sqrt d)_+^2$. The thresholds may differ. Section 1 now gives the necessary and sufficient condition
$$
(\sqrt a-\sqrt d)_+^2+(\sqrt b-\sqrt d)_+^2\le d.
$$

Put $X=\sqrt{a/d}$ and $Y=\sqrt{b/d}$. Since $8a+4b=1$, minimizing $d$ amounts to maximizing $8X^2+4Y^2$ subject to $(X-1)_+^2+(Y-1)_+^2\le1$, $X,Y\ge0$. At a maximum both coordinates are at least 1 and the constraint is tight. Write $X=1+u$, $Y=1+v$, $u^2+v^2=1$ in the first quadrant. Divide the objective by four to obtain $4+u^2+4u+2\sqrt{1-u^2}$. Its derivative has the sign of $(u+2)\sqrt{1-u^2}-u$ on $(0,1)$. There is one maximum because $\sqrt{1-u^2}$ decreases from 1 to 0 while $u/(u+2)$ increases.

With $u$ the unique root in $(0,1)$ of $u^2+(u/(u+2))^2=1$ and $v=u/(u+2)$,

$$
\boxed{V_{\rm seen}=\frac{1}{8(1+u)^2+4(1+v)^2}=0.0268031090588834\ldots}
$$
and $p=8(1+u)^2 V_{\rm seen}$. The decoder uses the lower limits of Section 2 with this $d=V_{\rm seen}$ on the endpoints and the rescaling of Section 1 on interior lists.

## 4. Independent cross-check for deterministic reads at other sizes

For the December 18 weights $w_i=2^{-i-1}$, the following is a separate reconstruction of the values. A maximal unread block bounded by known values $l,h$ has worst loss $(h-l)c$ where $c$ is its unit-width cost. For an interior threshold only one block can matter. No loss is needed outside that block. Write $s$ for the sum of its weights and $w$ for its first weight.

* **Fixed slot.** At normalized threshold $t$, each slot has worst loss equal to the larger of its prefix weight times $1-t$ and its suffix weight times $t$. Sortedness forbids errors of both signs. The two constant completions attain those bounds. A budget works throughout $[0,1]$ exactly when the acceptable threshold intervals of consecutive slots overlap at every boundary. At index $i$ this requires at least $P_i S_i/(P_i+S_i)$, with prefix and suffix both including $i$. The largest is $c=ws/(w+s)$ since all later suffixes are at most $w$ and all prefixes at most $s$.
* **Random slot.** Put the entire block to the left with probability $t$, otherwise to the right. Each price has expected cost at most its weight times $t(1-t)$. At $t=1/2$ the two constant completions averaged equally force $s/4$ for every slot. Hence $c=s/4$.

Compress $[K+1,n]$ to a terminal node $T=K+1$. Put $b_T=1/c_{\rm tail}$, and $b_i=2/w_i$ for a fixed slot or $4/w_i$ for a mixed slot at $i\le K$. Then

$$
W=b_T+b_{K-1}+b_{K-3}+\cdots,\qquad V=1/W,
$$

where the sum uses only positive indices. The $b_i$ are strictly increasing, including the terminal step. To see the upper bound, query $K,K-2,\ldots$ down to the positive indices. For the other nodes (including $T$), the now-known widths sum to 1. One has width at most $b_i/W$. Skip that node and read the others, using one query at $K+1$ when reading $T$. The residual tail after that query has coefficient at most $c_{\rm tail}/2$ by geometric decay. Also $\sum_{i=K-1,K-3,\ldots}b_i\le 2/(3w_T)$ or $4/(3w_T)$ respectively. Since $c_{\rm tail}\le 2w_T/3$ or $w_T/2$ respectively, the residual cost is below $1/W$.

For the lower bound let $D_{-1}=D_0=0$ and $D_j=b_j+D_{j-2}$. These sums increase since the $b_j$ increase. In particular $D_T=W$. Use the sorted profile $a_i=D_{i-1}/W$ through $i=K$ and $a_i=1$ thereafter, with $a_0=0$. If any $i\le K$ goes unread, even revealing all other values leaves width at least $b_i/W$ for it. At $i=K$ this uses $W\ge D_K$. If all first $K$ entries are read, the tail has width $b_T/W$. In either case indistinguishable completions force $1/W$. This argument uses deterministic reads so a fixed transcript can be followed by both completions. It cannot simply be averaged over random reads whose hard completions may differ.

## Reproduction and limits

Run `python3 f010_random_check.py`. The script uses rational bisection and an exact rational check of the short certificate. It also checks the explicit decision rules on interior prices, including the failed unscaled version as a negative control. Its optional SciPy linear program keeps all three slots and all sorted pairs on a five-price grid. Uniform thresholds are checked first and then supplemented with the predicted active thresholds. The program uses a common threshold or separate branch maxima according to the timing model. A finite LP is a numerical cross-check, and its optimizing read probability need not be unique.

For $2\le n\le6$ and all $1\le K<n$, an exact finite adversary recursively tests every adaptive query choice on a support grid derived from the witness, without a prescribed best query order. Each leaf tests actual endpoint lists with one challenging threshold per gap. In the mixed-slot case it uses a fair mixture of those lists as a lower bound. These checks cover 15 budget pairs in each of two deterministic-read models. They test the lower bound on selected inputs. The continuum guarantees rely on the arguments above.

The general case of randomized reads for all $n,K$ remains open in this note. A comparison with the actual short proof and an independent review of these derivations are still needed.

