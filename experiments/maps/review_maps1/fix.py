p='/Users/overlord/Projects/AXIOM/research/reviews/REVIEW_MAPS1.md'; t=open(p).read()
def r(a,b):
    global t; assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("Scripts named in brackets are in the session scratch folder `review_maps1/`, not in the repository.","Scripts named in brackets are not in the repository but in `/private/tmp/claude-501/s/578582102183/scratchpad/review_maps1/` (temporary).")
r("it beats *parts* in all five main cells.","it beats *parts* in all five main cells: clearly in three (8 to 12%), by only 4% in \"full, words\" and \"wide, words\". The five cells share seeds and orders.")
r("- B: four of the five distinct cells (four of six) are not below 1, by interval and by point estimate; \"no\" needs three.","- B: by point estimate four of the five distinct cells (four of six) are not below 1; by my interval all five, \"=\" only just (on my fresh lives \"=\" is below 1: .97 [.95, .99]). \"No\" needs three.")
r("The better reading is *the wrong kind of practice*, not *too few kinds*.","So *the wrong kind of practice* is the likelier reading; that is my inference, last night's runs (another builder, 4,000 draws of practice) were not repeated.")
i=t.index("- Replaying old rules first"); j=t.index("- A fresh floor"); 
t=t[:i]+"""- Replaying old rules first (draws charged) [sim2.py, readsim2.py]: useless in "="; in full and wide *parts* gets 3 to 5% cheaper, the coarse *edit* 1 to 2%. It does not rescue the coarse *edit* (parts / replay + edit .84 to .90; with replay on both sides .81 to .86). With replay on both sides, *parts* against the word-level editor loses in "=" (1.12) and "full, pair" (1.06 [1.03, 1.10]) and is level in the other three (.99 to 1.02). *My first version learned a replayed rule twice, which spoiled the choice of strength; those figures are discarded.*
"""+t[j:]
r("Mine [control.py] hides only part of the words (every arm still gains there), so it does not fill the gap.","Mine [control.py] hides only part of the words, so it does not fill the gap: against fresh, *whole* 1.06 to 1.26, *parts* .86 to 1.06, *everything* .70, coarse edit .73 to .77, word-level edit .59 to .64.")
r("by 30 to 33% in the best form","by 29 to 33% in the best form")
r("*stored rules plus word-by-word editing (capability 1 with editing) explain the gain at least as well.*","*in random order, stored rules plus word-by-word editing (capability 1 with editing) save at least as much*, so the gain is no evidence for more than that.")
open(p,'w').write(t)
