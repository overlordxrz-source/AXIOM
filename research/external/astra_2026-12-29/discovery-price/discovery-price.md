# When is it worth looking for a connection?

Private follow-up for Dimitar Vagalinski · 28 December 2026

[DETOUR §32(b′)](/Users/overlord/Projects/AXIOM/research/foundations/H1/DETOUR.md#L29) at commit 0cd6e2d3 gives a case where **using** a shortcut requires evidence that a rule applies. A single positive flag is enough. Finding one can require every check in the worst case. How much should a solver spend if the rule might be absent?

**A small example.** Three possible clues, three jobs, all checks equally costly. The safe method costs nine checks. If a valid clue exists, a known rule cuts the work to six plus the search. A fixed order may find the only clue last, bringing the bill back to nine. Check in a uniformly shuffled order instead. For any fixed location of the only clue the average search takes two checks. Multiple clues can only help.

| Strategy | If the rule applies, worst expected cost | If it does not, worst expected cost |
|---|---:|---:|
| Skip the search | 9 | 9 |
| Always search in one fixed order | 9 | 12 |
| Always search in shuffled order | 8 | 12 |
| Inspect just one uniformly chosen flag | 9 | 10 |
| With probability 1/3 run the shuffled search, otherwise skip it | 8⅔ | 10 |

The last two strategies have the same maximum expected cost when there is no clue. The last one saves more when there is a clue. None of these strategies ever guesses an answer. Randomization affects time only. The table concerns worst inputs chosen before the random draws. A single run may cost more than an expectation.

## Model

There are N ≥ 1 unknown binary flags and T ≥ 1 jobs. Job i has three data bits bᵢ,cᵢ,dᵢ. Return dᵢ and the truth of bᵢ OR cᵢ for every job. The same flags cover every job. If any flag is on, dᵢ equals bᵢ AND cᵢ for every job. If all flags are off the triples are completely unrestricted. In particular unrestricted data can coincidentally obey the rule. All legal inputs are allowed and fixed before any internal randomness. Both classes must be answered correctly. The solver knows the model and T. It can freely interleave flag and data checks, remember everything and adapt. A flag costs λ > 0, a data bit costs 1. Computation and random draws are free. We allow arbitrary mixing probabilities. Only strategies that terminate and are always correct are considered.

The baseline reads all data for cost 3T. A budget L ≥ 0 permits worst expected cost at most 3T + L on inputs with no flag on. The goal is to **maximize the guaranteed expected saving** on inputs with at least one flag on. This is 3T minus the maximum expected cost over that second class. No probability of the rule being true is assumed.

## Exact answer

Write H = Nλ and M = (N+1)λ/2.

- For deterministic strategies, if L < H the best guaranteed saving is zero. Otherwise it is max(0, T−H).
- With randomization and no errors, the best guaranteed expected saving is

      min(1, L/H) × max(0, T−M).

- If only the worst cost over both classes matters, its optimum is 3T with or without randomization. Searching cannot improve that guarantee.

The first line sharpens the budget interpretation of the threshold in [DETOUR §32(c)](/Users/overlord/Projects/AXIOM/research/foundations/H1/DETOUR.md#L30). The second changes the cost criterion to worst-input **expected** cost. It does not lower a deterministic worst-case bound. No claim is made about priority or the frequency of such cases.

## Proof

**Costs that cannot be avoided.** Take every triple equal to 000. With no flags on, every data bit must be read. Changing any one of them changes a required answer and remains legal. With a flag on, at least the 2T bits bᵢ,cᵢ must still be read. Flipping one of those alone is legal on this input and changes the OR. These arguments hold along each run. They prove the third line by comparison to reading all data.

**Deterministic.** Ignore repeated queries by remembering results. Follow the run with all flags off and all data zero. If any flag is left unread, turn just that flag on. Every observation stays the same and all 3T data checks were made. There is no positive guaranteed saving. If every flag was read, the no-flag budget must allow H. Turn on just the last flag in that order. The solver still pays H to reach it, and at least 2T for data overall. This proves the upper bound. Skipping search or searching to the first positive flag and reusing the rule attains it.

**Randomized upper bound on the saving.** Fix the solver's random choices. On the same all-off, all-zero run let K be the number of distinct flags read and record their order. The budget implies λ times the expectation of K is at most L. Consider the N fixed inputs with a single flag on and all data zero. Average uniformly over these N locations for a lower bound on worst expected cost. This average is a proof device, not a prior the solver needs to know.

For a fixed choice of random draws, K of those locations are found, with first hit positions 1 through K. Each of the N−K missed locations gives exactly the all-off transcript. The average flag count is therefore at least

    [1 + … + K + (N−K)K] / N = K(2N−K+1)/(2N)
                             ≥ (K/N) × (N+1)/2.

Only a hit can avoid any data checks on these inputs. At most T are saved on a hit. Thus average net saving, after paying for flags, is at most (K/N)(T−M). Average over the solver's random choices. The guaranteed expected saving cannot exceed that average. If T ≤ M it cannot be positive. If T > M, use E[K]/N ≤ min(1,L/H). The argument allows data-dependent choices, early answers and interleaving. The finite family of inputs lets us fix the random draws simultaneously on every input where correctness is required.

**Attainment.** If T ≤ M, skip search. Otherwise, with probability min(1,L/H), shuffle all flags uniformly and check them up to the first positive one or exhaustion. In the other runs skip search. A hit allows reading just b and c in each job, recovering d exactly. Otherwise read all three. On all-off inputs the expected extra cost is at most L. With a flag on, the expected position of any one particular positive flag is (N+1)/2. The first hit comes no later, with equality in expectation when that is the only one. This gives the claimed formula.

**What the proof buys.** One can attain the optimum by randomizing between a thorough search and no search. It is not necessary to compute an optimal decision tree for the jobs. The number of flags, the shared rule, the cost ratio and the number of reuses are supplied as part of this model. It leaves discovering the form of a previously unknown rule open.

## Checks

[check.py](check.py) lists the legal inputs, explores exact deterministic cost pairs for 18 small parameter choices and checks four weighted objectives on each of 27 choices with N,T from 1 to 3 and λ in {1/2,1,2}. Even zero-weight inputs constrain whether a strategy may stop. The weights on all-zero data are used to test lower bounds. The code also enumerates shuffled orders with each possible cutoff. [Small log](small.log) · [Full log](check.log). These calculations check the proof on finite cases. The interval of arbitrary L and arbitrary sizes follows by the argument above.
