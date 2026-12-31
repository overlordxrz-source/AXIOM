# Rules of the SAMEWAY review, written before any review score was computed (only fresh.log and the code had been read)
Reader everywhere: own logistic reader (Newton), same weights and strength as registered. Score: own count of pairs, same subfield. Mean over cases, range by drawing methods.
**A, far subfields.** Nearness of two subfields = cosine of their rows in the whole library's cross-listing table (all papers, no text, no methods). For each tested subfield (at least 5 papers with the method) the other groups' subfields are ordered by nearness and the nearest dropped until at most half of the training papers are left. Control: random training set with as many papers with and without the method as the far one. Same pairs for full, far, control.
**B, far topics, paper by paper.** 20 topic clusters (k-means on the sentence vectors, seed 1, no methods). A test paper of cluster c is scored by a reader trained on other groups' papers in the farthest clusters only (nearest, own cluster first, dropped until at most half are left). Control as in A. Pairs: same subfield AND same cluster. This also throws away likeness of structure so far as the vectors show it: a lower bound.
At least 10 training papers with the method needed, else the cell is left out of all arms.
**Reading for A and B:** kept = (far - .5)/(control - .5) and against full. Two thirds or more of full: topic doubt mostly answered; one third to two thirds: partly topic; below one third: the result falls.
**C, jargon.** Regex list in c3_jargon.py, written before looking. Papers whose first sentence matches the list of ANY method are dropped, training and test.
**D, clean methods.** Clean, by meaning of the name: dynamic programming, simulated annealing, Monte Carlo chain, variational inference, linear programming, semidefinite programming, Kalman filter, EM, Gaussian process, principal components, genetic algorithm. All others can be the subject itself or have another sense.
**E, cheap signs only.** Reader on length, digits, formulas, year, capitals, number of categories, first words.
Fri Jan  1 00:14:57 FLEST 2027

**Added after the result of A was seen, before B, C, D, E and before any score of F:**
**F, real rivals.** A choice of way is a choice among ways that could do the same job. Families by hand: optimise {dynamic programming, simulated annealing, linear programming, semidefinite programming, genetic algorithm}; infer {Monte Carlo chain, variational inference, EM, Gaussian process, Kalman filter, message passing}; take signals apart {wavelets, Fourier, principal components}. Pairs only between a paper of the method and a paper of a rival of its family, same subfield; reader trained (a) as registered, (b) on the family only. Also (b) without any jargon paper. Below .55: the claim is about kinds of task, not about the choice among ways.
**G, all at once.** Far subfields as in A, and no jargon papers in training or test.
Fri Jan  1 00:20:33 FLEST 2027
