# Fixed before any of these numbers were seen (only the published run.log had been read)
- **Main numbers:** (a) adopt.py run unchanged; (b) own counts and own reader (r3), five other random draws of papers. Agrees if within .01 of .528.
- **Ceiling (perfect forecaster):** later counts split in two random halves; half 1 orders the pairs, half 2 judges (lower bound). Then true rates estimated by shrinking (gamma, per method and group), later counts redrawn from them (Poisson), pairs judged with the true rates: this is the ceiling. Below .65 = yardstick too noisy; above .80 = not too noisy.
- **Attainable:** 2016-2020 use orders pairs, 2021-2026 judges.
- **Planted signal:** a made-up word per method, put into 30% of texts naming the method and into 5% to 30% of a subfield's texts, rising with the rank of its later use (method, group). The same program must give above .60 with a range above .5; else the test cannot find a signal.
- **Interval:** product weights against (i) subfields drawn within each group, (ii) delete-one-subfield jackknife, (iii) subfields and methods both drawn, (iv) methods only.
- **Fairer measure (exploratory), main one:** only pairs whose later rates differ clearly: |log rate difference| >= 2 * sqrt(1/(kx+.5)+1/(ky+.5)). Same scores, same drawing. A signal is "seen" if the words' range is above .5; "beyond habit" if habit+words minus habit has a range above 0.
- **Second:** order by growth, log later rate minus log early rate, on all pairs.
- **Adding to habit, fairer:** logistic fit on pair differences of z(own), z(neighbours), z(words), weights fitted on all but one fifth of the subfields, judged on pairs inside the held-out fifth (50 random splits); with and without words.

# Added AFTER r3 was seen (the median cell has one later paper)
- The program judges by (k+.5)/(N+1). Where both subfields have no later paper with the method, the "right order" is then only which subfield is smaller. r4 counts such pairs and repeats the main table with (i) those pairs left out, (ii) plain rates k/N, equal ones left out; the ceiling is redone with plain rates.
- After r4 and r5: size alone also orders plain rates (.394 for "fewer early papers", so .606 for "more"). r7 asks whether clear pairs are free of size, and repeats plain rates among subfields whose paper counts, early and later, differ by less than a factor 1.5.
