# Prompt given to the independent reviewer of the I-2/I-3 assessment (2026-12-20 ~21:05 GMT)

The first reviewer (started earlier the same day) died with the session and left no file. This prompt launched the second. If `REVIEW_I2_I3.md` is missing, launch a fresh agent with the text below, unchanged.

---

You are an independent reviewer with no shared context. Your job is to attack a research assessment and one exploratory computation, find what is wrong or overclaimed, and write exactly one review file. Be concrete: every finding needs a file, a number, and where possible a check you ran yourself.

Repository: /Users/overlord/Projects/AXIOM (git, branch axiom/ax22-ax23-f010, no remote).

HARD CONSTRAINTS
- Do not modify, move or delete any existing file. Do not run git commands that change anything (no add, commit, checkout, reset, stash). Read-only git (log, show, diff) is fine.
- Write exactly one new file: research/reviews/REVIEW_I2_I3.md. Write all scratch files to a directory you create with `mktemp -d` under /private/tmp/claude-501/ (not in the repo).
- No network access of any kind (no pip install, no web).
- CPU only. Run Python as: cd /Users/overlord/Projects/AXIOM && OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore SCRIPT. At most ONE Python process at a time (two long training jobs are already running on this machine and must not be disturbed). Keep any single computation under ~20 minutes; if a check would take longer, reduce seeds/pairs and say so.
- Do not stop or touch any running process.

WHAT TO REVIEW
1. research/ideas/I2_I3_ASSESSMENT.md — an assessment of two hypotheses, recorded verbatim in IDEAS-LEDGER.md as I-2 (complementarity of imperfect reasoning pathways) and I-3 (several weighted interpretations; acquire information only where interpretations disagree about the optimal action).
2. research/ideas/I3_CHECK.md (forecasts written before code), experiments/ideas/i3_check.py, experiments/ideas/score_i3.py, raw results/IDEAS/i3_{0..5}.json, scores results/IDEAS/score_i3.txt.
Context you may read: research/reviews/REVIEW_X16_G0.md (an earlier independent review of the X16 gate 0 experiment), results/X16/READING_G0.md (its corrected reading), experiments/x16/g0.py and experiments/x16/both2.py (code the I-3 check reuses), research/foundations/X16_POPULATIONS.md, research/foundations/H3/COST_OF_EXPERIENCE.md, results/X8, results/X9*, ROADMAP.md, HYPOTHESES.md.

THE MOST IMPORTANT QUESTION (test it, do not just argue it)
The earlier gate 0 review found that a label-guided choice among the 48 "turns" (arm `label32` in both2.py) never chose "no turn" (0 of 792), preferred kernel-ridge-fitted turned descriptions that are shrunk (variance .46 to .61 of raw), and with a known turn imposed on a practised pair found it only 13% of the time while scoring above the right turn itself. i3_check.py also uses kernel-ridge-fitted turned descriptions (function `turns`, `krr`) and, after labels, commits to the heaviest turn. The assessment reads its results as: "4 labels give 70% of what 32 give; one pair carries several of the 5.6 bits that name one of 48 turns"; "weighing without labels gains almost nothing ... the information is missing, not the way of using it"; "asking where interpretations disagree is not better than random because the two heaviest interpretations choose different partners for two thirds of items".
Test whether these readings survive:
 (a) Positive control: on the practised population (or with a known turn imposed in a way that unlabelled pools cannot detect but labels can), does the 4/8/16/32-label procedure in i3_check.py recover the true turn, and how often? If it does not, the "bits that name the turn" reading is unsupported.
 (b) Is the label gain explained by preferring shrunk fitted maps (an estimator artefact) rather than by identifying a turn? E.g., compare against choosing among shrunk versions of the identity map, or against random rotations fitted the same way.
 (c) Is "the information is missing" distinguishable, with this evidence, from an estimator or architecture limitation (the weights' likelihood, the scale normalisation, the fitted maps)? The owner explicitly wants that discrimination.
 (d) Does "selective = random" follow, or could the disagreement measure itself be miscomputed or uninformative (e.g., because pred uses Lh from fitted maps)?
Report numbers with seeds/pairs used and the exact script (put scripts in your scratch dir and quote them briefly in the review).

ALSO CHECK
- I-2 section: the exact form (marginal value = P(p solves and all of S fail)), the cited AXIOM numbers (X9-R2c +0.02 vs +4.88; X8 recount; X16 selector +0.0 and GW+net −9.5; X5, X6, E002) against the files they cite. Flag any number you cannot find or that differs.
- Literature claims (Fréchette/Kotthoff Shapley value for algorithm portfolios, Krogh–Vedelsby ambiguity decomposition, Wood et al. 2023 unified diversity theory, Schapire 1990 boosting's weak-learning condition read as a complementarity condition, query by committee, value of information) — from your own knowledge only: are they described correctly? Is anything presented as new that is known?
- The I-3 "Proposition (sketch)" (a set-valued description of |Hol| namings suffices, log2|Hol| bits, one labelled pair settles it): is it correct, trivial, or wrong? Under what conditions does "one labelled pair settles it" fail?
- Tautologies and hidden costs: does any claim hold by construction?
- Forecast scoring in score_i3.py: is each forecast scored as written in I3_CHECK.md?
- Are the recommendations (I-3 → candidate X16 gate 3 on rule transfer or an F010-type decision problem; I-2 → arm of X17; recursion deferred) justified by the evidence, and is anything overclaimed?

OUTPUT
research/reviews/REVIEW_I2_I3.md with: a verdict line (one of: STANDS / STANDS WITH CORRECTIONS / DOES NOT STAND, for each of I-2 section, I-3 section, the exploratory check), numbered findings each with severity (major/minor), evidence, and the exact replacement wording you would accept; a list of what you could not check; and the scripts you ran. Plain English, short sentences. Then reply with a 10-line summary of the findings.

---

Note for the record: the reviewer's Python checks make a third single-threaded nice-19 process beside the two gate 2 trainings (the owner's rule is at most two heavy jobs; memory was 46% free; recorded as a minor exception).
