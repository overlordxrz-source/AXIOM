# F023 amendment 2 (2026-12-18): does coupling the weights create an adaptive gain? Written before running.

**Observation (amendment 1, before this file):** with independent edge weights (box uncertainty) and worst-case
regret, adaptive probing never beats fixed probing. A = N on three graphs, K = 2 and 3, every g.

**Hypothesis ("stalling response").** With independent coordinates the adversary can answer any probe with a value
that leaves the rest of the problem as hard as a fixed reader faces it. A worst-case adaptive gain needs
observations to constrain each other (F010's order) or a target where every answer settles something (the
multiplexer's selector). Possible prior art, from memory and unchecked: static robust solutions are optimal for
adjustable robust linear programs under constraint-wise (rectangular) uncertainty (Ben-Tal, Goryashko, Guslitzer,
Nemirovski 2004), and adaptivity-gap bounds in two-stage robust optimisation (Bertsimas and Goyal).

**Test.** Graphs G1 and G2, K = 2, g = 2, 4, 8, by brute-force enumeration of consistent weight vectors (no closed
form), with two couplings:
- **ORD:** weights nondecreasing along each route (a1 ≤ a2, b1 ≤ b2; for G2 also a1 ≤ c ≤ b2 is NOT imposed, only
  the route orders);
- **SUM:** total weight fixed at Σw = g·(number of edges)/2 (a conservation law, not an order).
Control: the box model through the same brute-force code must reproduce A = N.

|#|statement|p|
|---|---|---|
|U1|box control: A = N in all cells|.97|
|U2|ORD: A < N in at least one graph at every g ≥ 4|.70|
|U3|SUM: A < N in at least one graph at every g ≥ 4|.55|
|U4|if a gap appears, its optimal policy has a single cutoff in the first probe's value|.40|
