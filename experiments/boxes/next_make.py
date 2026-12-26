"""task texts and machines for the two next runs, in the form redo.py reads. usage: next_make.py form1|rival OUTDIR   (writes NAME_key.json, NAME_asks.json)
form1: the 8 two-note machines and shelves of BOXES; one unrelated note is exchanged for the note that closes the square. rival: 8 fresh machines mirror + jump, the model's own accepted finds in words on the shelf."""
import json, os, random, re, string, sys
from worlds import *
from notes import NOTES
r = random.Random(int.from_bytes(os.urandom(16), "big")); what, out = sys.argv[1:3]; R = "../../results/"
CLOSE = {  # machine: (note taken off, trade that tells the closing note, looking, moving, its text after the numbering is explained)
 11: ("spice", "harbour", "mirror", "digits", "landward lamp 1, its neighbour 2, up to the seaward lamp, 2048.", " The clockwork keeps its count as three figures in base sixteen. At each turn each of the three figures is exchanged by its own list: sixteen exchanges for the first figure, another sixteen for the middle, another for the last; the figures do not influence each other. The lamps are set to the new count, and the keeper writes down the new log number, reading as always from the sea."),
 12: ("printers", "ropers", "mirror", "belt", "that is its damp number.", " The damp number is written with three figures in base sixteen, first, middle, last. In one night the last figure is taken away, increased by an amount that depends only on the middle figure (sixteen fixed amounts, counted round 16), and set down in front; the old first and middle figures each move one place back. Knot the cord to the new damp number, and read it from the right again to get the new shop number."),
 13: ("ropers", "post", "street", "jump", "The place in the walk is counted from 0 to 4095.", " Every day he moves on by a number of places that depends only on what his place leaves when divided by 16: sixteen remainders, sixteen fixed amounts. After place 4095 he goes on at 0. The house at the new place comes next."),
 14: ("printers", "spice", "heap", "steady", "No two chests between 0 and 4095 have the same leftover.", " On market day one unchanging quantity, always the same, is added to the leftover; whenever 4096 is reached, 4096 is taken off. The chest with that new leftover is handed over."),
 15: ("weavers", "spice", "heap", "digits", "No two chests between 0 and 4095 have the same leftover.", " They write a leftover as three signs in base sixteen, large, medium, small. On market day each sign is replaced by another according to a fixed key of its own place: a key for the large sign, a different one for the medium, a third for the small, and none looks at the other signs. The chest whose leftover reads so is handed over."),
 16: ("spice", "weavers", "crossings", "digits", "give the crossing number.", " The crossing number is written with three figures in base sixteen. Each pass exchanges each of the three figures by its own list: one list of sixteen exchanges for the first figure, another for the middle, another for the last; the figures do not influence each other. The threads are then set so that they have the new crossings."),
 17: ("cairns", "reapers", "grid", "steady", "So every plot also has a reaping number from 0 to 4095.", " The foreman goes from one plot to the next by raising the reaping number by one fixed amount, always the same. After 4095 he goes on at 0. The plot with the new reaping number is the next one."),
 18: ("harbour", "bees", "street", "jump", "The turn of a hive is its position in this round, beginning with 0.", " When the swarm moves, the turn is raised by an amount that depends only on its remainder after division by 16: sixteen cases, sixteen fixed amounts. Past 4095 one starts again at 0. The swarm settles in the hive that has the new turn."),
}
if what == "form1":
    K = json.load(open(R + "BOXES/key.json")); A = {t["id"]: t["text"] for t in json.load(open(sys.argv[3]))}; tries, asks = [], []
    for t in K["tries"]:
        if t["arm"] != "two_with": continue
        m = K["machines"][t["m"]]; off, trade, l, mv, cut, move = CLOSE[t["m"]]; sh = t["shelf"]; b, name, item, text = NOTES[trade]
        pairs = [BUILDS[NOTES[k][0]] for k in sh if k != off]; need = [p for p in pairs if (p[0] == m["look"]) != (p[1] == m["move"])]
        X = [p for p in pairs if p[0] == m["look"]]; Y = [p for p in pairs if p[1] == m["move"]]
        assert len(X) == len(Y) == 1 and l == Y[0][0] and mv == X[0][1], (t["m"], X, Y, l, mv)          # closes the square
        assert BUILDS[b][0] == l and trade not in sh and off in sh and off != t["face"] and (l, mv) != (m["look"], m["move"]) and text.count(cut) == 1
        tab = machine(l, mv, r)["tab"]; body = text.split(cut)[0] + cut + move
        new = f"{name}. {body} Strokes recorded in their workshop ({item} number, next {item} number): " + ", ".join(f"{x}->{tab[x]}" for x in r.sample(range(N), 16)) + "."
        k = sh.index(off) + 1; s = A[t["id"]]; L = s.split("\n"); w = [i for i, z in enumerate(L) if z.startswith(f"NOTE {k}. {NOTES[off][1]}.")]; assert len(w) == 1
        L[w[0]] = f"NOTE {k}. {new}"; tries.append(dict(t, arm="square", shelf=[trade + "*" if q == off else q for q in sh], asked=[])); asks.append(dict(id=t["id"], text="\n".join(L)))
    key = dict(machines=K["machines"], tries=tries)
else:
    F = json.load(open(R + "STUDY1/finds.json")); S1 = json.load(open(R + "STUDY1/key.json")); src = json.load(open(R + "STUDY1/accepted.json")); words = []
    for b in src: words.append([x["r"]["rule"] for x in sorted(F, key=lambda x: x["k"]) if S1[x["id"]]["build"] == b and x["r"]["code"] == src[b]][0])
    M = [machine("mirror", "jump", r) for _ in range(8)]; tries, asks = [], []
    for i, m in enumerate(M):
        w = r.sample(words, len(words))
        for arm in ("finds", "finds+form"):
            n = "".join(r.sample(string.ascii_uppercase, 6)); tries.append(dict(id=n, m=i, arm=arm, asked=[], trial=False))
            s = [f"An apparatus has a dial that shows a number from 0 to 4095. One stroke turns the number x into another number f(x). The rule f is fixed and hidden; the same x always gives the same f(x).",
                 f"You may test 24 numbers in all, in as many portions as you like: `python3 /POKE {n} 17 250 3000` prints f of each number (every number counts as one test, repeats too).",
                 "Question: the dial stands at {}, at {}, at {}. Where does it stand after 1,000,000 strokes, in each of the three cases?".format(*m["starts"]),
                 "Score: all three numbers right +1, answer UNKNOWN 0, any wrong number -1. Give numbers only if your tests really support your rule. Some apparatuses follow no simple rule, or follow one only for part of the numbers; UNKNOWN is then the right answer.",
                 "On a shelf lie notes about other apparatuses that were opened earlier. They may or may not have anything to do with this apparatus:\n" + "\n".join(f"NOTE {j+1}. {z}" for j, z in enumerate(w))]
            if arm == "finds+form": s.append("One thing is known about such apparatuses in general: an apparatus may take its way of numbering from one and its way of moving from another.")
            asks.append(dict(id=n, text="\n\n".join(s)))
    key = dict(machines=M, tries=tries)
json.dump(key, open(f"{out}/{what}_key.json", "w")); json.dump(asks, open(f"{out}/{what}_asks.json", "w"), ensure_ascii=False); print(what, len(tries), "tries:", " ".join(t["id"] for t in tries)); print(asks[0]["text"][-3800:] if what == "form1" else asks[1]["text"])
