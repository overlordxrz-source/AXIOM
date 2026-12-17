p='/private/tmp/claude-501/s/757690537273/scratchpad/x2brev.us4r/REVIEW_X2b.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r("Every recorded number, all nine forecast results and the exact-solver claim replay. Two","The frozen score, the recount and all nine forecast results reproduce from the raw files, the exact-solver claim holds in an independent implementation, and every fit I replayed matched (one ALIGN fit in full; the first 500 steps of eleven more; one SCRATCH fit in full). The other fits and all body training were not replayed. Two")
r("against 3 of 9 recorded.\n","against 3 of 9 recorded. This reliability costs steps: 4,750 per target against 1,666, or 2.92M example-steps, about the same as SCRATCH at 70% (2.90M). So it changes \"not reliable\", and it strengthens \"no total saving shown\".\n")
r("about 31 minutes of training CPU (slightly over the 30 asked)","about 31 minutes of training CPU, slightly over the 30 asked (1,232 s + 622 s + one run cut off, estimated under a minute)")
r("|.251, .586 (still rising), .268|.60 for two of three, miss|","|.251, .586, .268 overall, but only **.021, .435, .010** on held entries whose mirror was not fitted. The second was still rising|.60 for two of three, miss|")
r("What this implies:\n","In the commutative test the added mirrors are themselves held or validation entries, so checkpoint choice there used inflated validation scores. The bold figures are the fair ones.\n\nWhat this implies:\n")
r("validation .290 (D24), .371 (commutative isotope), .808 (near48). Other bodies: NOT RUN.","validation .290 (D24), .371 (commutative isotope), .808 (near48). Forecast .9 that all three are rejected, hit. The near48 margin is thin. Other bodies: NOT RUN.")
r("I ran the same solver on","In an exploratory test I ran my solver on")
r("the uncorrupted table would score about 91.7%.","the uncorrupted table would score about 91.7%. I chose the sub-sample sizes (120 and 56) knowing how many entries were altered, and near48 at 921 is not an X2b solver cell. So this shows a repair exists, not that it works untuned.")
r("## Required before propagation","""## Planned reviewer runs not carried out

Written down with forecasts, then not run: SCRATCH 3202/Z2×Z24 at 55% to 20,000 steps (.65; stopped part-way, no result seen); body 3203 trained 2,000 steps longer (.55; CPU limit); SCRATCH 3202/Z48 and 3203/Z4×Z12 at 40% to 30,000 steps at weight decay 1 (.40, .25; replaced by the weight decay 3 runs after that setting succeeded once); SCRATCH 3201/Z48 at 30% with weight decay 3 (.25; CPU limit). The out-of-class restarts and the three 15,000-step runs were added after earlier results were known.

## Required before propagation""")
r("|\"The exact solver is brittle\"|\"Used once on all entries, the exact solver is brittle. A simple sub-sampling wrapper recovers 99.8% on near1\"|","|\"The exact solver is brittle\"|\"Used once on all entries, the exact solver is brittle. In a post hoc review test a sub-sampling wrapper recovered 99.8% on near1\"|")
open(p,'w').write(s)
