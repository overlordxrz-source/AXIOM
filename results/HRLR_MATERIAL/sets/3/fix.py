p='/Users/overlord/Projects/AXIOM/research/reviews/REVIEW_T1_SETS.md'; s=open(p).read()
R=[("If it keeps 3 points, as an earlier reviewer thought likely,","If it keeps 3 points, the case an earlier reviewer warned of,"),
("(wanted verdict 77 to 81% at their numbers, 3,000 runs, 14 cells)","(wanted verdict 79 to 81% at their numbers, 3,000 runs, 7 cells for each)"),
("- *Lead of 7:* 324 under the old rule; 342 under the new one if the control is worth 0; **624** if it is worth 3.","- *Lead of 7,* same world: 327 under the old rule; 342 under the new one if the control is worth 0; **624** if it is worth 3."),
("With exactly 5 it gives about 640. Under the new rule with a control worth 2 it is 1,152 in that same world.","With exactly 5 it gives about 630. Under the new rule with a control worth 2 it is 1,152."),
("B and C stay above that in every world tried (239 at the least), so \"closed for the part looked at\" does not depend on the correction. It holds for sets with one problem each.","with one problem per kind and four answers B and C stay above that in every world tried (239 at the least), the other cases in all but the kindest. So \"closed for the part looked at\" does not depend on the correction."),
("So sharing takes off about a third of the kinds at 2 per kind and nearly half to two thirds at 4, while","So two problems per kind with shared relatives save 31 to 40% of the kinds and four save 45 to 60%, while"),
("Only the writing falls: with 4 kinds per near text the stop chance goes from 79 to 78% at +10, but from 75 to 67% at +7 and from 80 to 69% at +5.","Only the writing falls: with 4 kinds per near text the stop chance goes from 79 to 78% at +10, but from 75 to 67% at +7 and from 80 to 69% at +5 (agent 1's world; in the older one 77, 63 and 61%)."),
("costs more (75, 57 and 54%)","costs more (76, 57 and 54%)"),
("Assumed, not measured; kindest and harshest worlds: half to one and a half times as many.","Assumed, not measured; kindest and harshest worlds: 240 to 890 and 440 to 1,670."),
("nine cells of the older table's world and of shared use were run again with right/wrong answers (79 to 81%)","of my other new numbers ten were run again with right/wrong answers (79 to 81%; eight in the older table's world, one with shared texts)"),
("- \"Method in one sentence\" is left out;","- T1 runs only after a pilot has shown that the near relative helps. That makes F (near +5) the less likely of the two stop cases. The sheet does not say so.\n- \"Method in one sentence\" is left out;")]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w').write(s); print(len(s.splitlines()),'lines')
