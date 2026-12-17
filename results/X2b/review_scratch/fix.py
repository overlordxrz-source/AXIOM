p='/private/tmp/claude-501/s/757690537273/scratchpad/x2brev.us4r/REVIEW_X2b.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r("Neither change is reliable: weight decay 3 failed on three other cells.","This is not a reliable recipe: weight decay 3 failed on three other cells, and the longer run was tried on one cell only.")
r("I found no *reliable* scratch recipe at 40%. At a comparable or larger step budget, restarts help ALIGN far more than they helped SCRATCH, so a transfer advantage in reliability and steps is still well supported.","I found no *reliable* scratch recipe at 40%: 2 successes in 10 runs, against 9 of 9 for restarted ALIGN at fewer target steps (4,750 on average against 10,000 or more). A transfer advantage in reliability and target steps is therefore still supported, but SCRATCH did not get nine attempts per cell.")
r("I used my own loop|","Own training and selection loop; model and table code from the repo|")
open(p,'w').write(s)
