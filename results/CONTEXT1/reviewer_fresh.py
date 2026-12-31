import subprocess,sys,json,re
P=[("LINKBILL","Work out the smallest total fee for confirming every claimed connection across disciplines, when a checker can only say whether two items obey one principle or not"),
("LINKFORM","Without assuming how the output bends as the input grows, only that it never goes down, estimate it from old published data and say no when knowledge from one place does not fit another"),
("AX12_h2","Go through every small situation and see whether throwing away one input variable sometimes improves and sometimes worsens the decision when observations are unreliable"),
("X16_RESCUE","Take the already taught model and keep teaching it on the shifted kind of puzzles, to see how much of the drop it wins back"),
("LEANVIEWS","Machine-checked argument that, if you may relabel all situations freely, the cheapest way to answer a two-valued question is fixed by how many situations say true"),
("BRIDGE29_LEARN","Teach a scorer which laws go together while leaving out one entire category at a time, and compare against a hand-made scorer and one that looks at shared vocabulary"),
("NAT1","Remove the key principle from a text and look whether an analogous text from elsewhere, not made for this purpose, lets a weak language model say what is absent"),
("FILEWAYS","Two methods to shrink documents on a disk: can we predict from other document types which method gives the smaller result when they are almost equal?"),
("F007","If a choice task also offers a couple of additional checks beside its own ones, how much information has to be remembered to decide the opening move?"),
("SMALL_MACHINES","Would having solved earlier cases make a system better at showing that tiny programs run forever?"),
("PRICING","How much effort should one spend to obtain the dictionary that turns one task into another one?"),
("PROPERTY_IN_MADE_WORLDS","In an artificial environment, let the program discover on its own which feature tells it what past cases are useful now")]
tot=0
for t,q in P:
    o=subprocess.run([sys.executable,"scripts/recall.py","before",q],capture_output=True,text=True,encoding="utf-8").stdout
    main=re.sub(r"  The other closed lines, by name:.*","",o)
    hit=bool(re.search(rf"^  {re.escape(t)}[ :]",main,re.M)); tot+=hit
    old=[l.split()[0] for l in subprocess.run([sys.executable,"scripts/recall.py","tried",q],capture_output=True,text=True,encoding="utf-8").stdout.split("\n") if l and not l.startswith(" ")]
    print(t,"SHOWN" if hit else "MISS","| name list only:",t+" (" in o,"| old tried:",t in old,"|",re.findall(r"^  ([A-Za-z0-9_]+)[ :]",main,re.M))
print(tot,"of",len(P))
