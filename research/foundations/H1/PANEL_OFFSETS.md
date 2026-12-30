# Does an exact number beat a comparison here?

Post-registration deduction following [PANEL_TURN](PANEL_TURN.md). No additional empirical test. The scope of the registered comparison proof remains unchanged.

**Claim.** With arbitrary real entries and exact numeric feedback, the six-read adaptive value on 3 by 3 is also 1/6. Value means the supremum of strategies' infima over fixed incompatible tables. This does not claim the infimum is attained against each strategy. In particular raw readings may help on a given distribution or bounded range.

The comparison policy already gives the lower bound. For the upper bound, use the same uniform hidden directed triangle as in PANEL_TURN. Work in units of 2r. Each row has a 0 at the tail, a 2 at the head and a 1 elsewhere. Independently add a uniform integer from 0 through M−1 to **each row**, for M ≥ 3. This is a fixed finite input distribution before play. The forced relations and the necessity of all six endpoints are unchanged by row translations.

Fix the solver's coins. Consider the first visit to a row, even when its timing and column depend on previous observations. Conditional on the entire hidden triangle and that past, the row offset is still fresh. If the chosen base value is v, the first answer is uniform over v through v+M−1. For v in {0,1,2} all these intervals contain 2 through M−1, each shared answer having probability 1/M. Generate this answer by a fresh coin of success probability (M−2)/M. On success draw uniformly from the shared interval, otherwise uniformly from the two remaining answers. Set that row's offset to answer minus v and retain it. This produces the exact joint law of online readings by deferred sampling. Prepare independent coins for all three rows, including unvisited ones.

Condition on all three coins succeeding. Singletons now give independent random numbers with no information on the hidden triangle, even for interleaved visits. Success still requires the first completed row pair to match its assigned edge, probability at most 1/3. On a match the second number equals the first plus or minus 2, determined entirely by the pair's direction. It says nothing about which of the other two rows has which remaining pair. So the next completed pair can match with conditional probability at most 1/2. A wrong pair spends an indispensable read. This repeats the upper bound on the event of three successes.

Removing the conditioning, the mean detection probability is at most

    1/6 + (5/6) [1 − ((M−2)/M)³].

This holds after averaging over solver coins. For every M some fixed input is at least this hard. Let M increase to obtain the bound on the infimum. There is no uniform distribution on the whole line in this argument. It uses arbitrarily large allowable row offsets. It does not show that comparisons preserve all information in general.
