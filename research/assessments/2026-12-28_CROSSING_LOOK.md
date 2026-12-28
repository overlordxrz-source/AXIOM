# Look against build over several fields: looked at, not registered (28 December 2026)
**Question (VC, second half):** do textbook problems from different fields share a hidden build that decides which method is cheapest, also where the outward look says otherwise?
**What was planned:** two independent designs, then one critic. [Design from natural problems](../../results/CROSS_LOOK/natural.md) and [critic](../../results/CROSS_LOOK/critic.md) were delivered. **The second design (its mathematical half) was stopped at 11:07 by the model's safety filter ("cryptanalysis safeguards") before anything was written.** It is parked: not asked again in other words, not given to another agent, not done here instead.

**What the first count shows** (exploratory; 27 problems from six fields, 108 cases, five methods; replayed exactly by the critic, who also redrew it with 12 instances per case):

|outside the cases of one known theorem|build (two measures)|always the most frequent winner|a small trial run|
|---|---|---|---|
|14 things, 12 fresh draws|.64|.64|.60|
|20 things, 12 draws|.78|.70 (difference −.03 to +.22)|.52|

- With the theorem's cases (where taking the best first is always right) the build looks better, .72 against .57 at 20; that part was known.
- The designer's "the sign flips between 14 and 20" did not hold with more draws (critic): withdrawn.
- **Why it could hardly have come out otherwise.** The methods never see the field, so the look cannot matter: wiping it left 58 of 60 winners. One measure repeats the theorem; the other counts the table method's own rows, in an order that was arranged by hand. Working out by hand what the table must remember *is* finding the build, and that work was not counted.

**Decision.** Not registered, no 80 problems. It says nothing against VC: the test could not reach it. For any later attempt: the build has to be found by a program, its cost charged; the look has to be able to mislead somebody (a solver that reads the text); at least 12 draws per case; rivals: always the most frequent winner, a small trial run, all methods side by side.
**Still never done:** a test in which look and build of problems from different fields point to different methods and in which either could win.
