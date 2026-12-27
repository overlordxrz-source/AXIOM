"""SHELF1: the full loop in a made-up world.  Rules: research/preregistrations/SHELF1.md.  Processes: world.py
python3 shelf1.py assign | sheets DIR | take DIR | readers DIR | kept DIR"""
import json, os, random, re, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import world as W; R = os.path.join(H, "..", "..", "results", "SHELF1") + "/"
FIELDS = ["a harbour", "a hospital", "beekeeping", "a theatre", "a mine", "a bakery", "an observatory", "forestry", "the post", "a football club", "a museum", "a chemical works", "a bank", "a school", "a railway", "sea fishing", "a weaving mill", "a radio station", "a vineyard", "a dairy", "a restaurant kitchen", "a swimming pool", "a colony of sea birds", "a computer centre"]
PLAIN = {"time": [6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 21, 22, 24, 26, 27, 28, 32, 35, 36, 38, 42, 45, 48], "count": [840, 960, 1080, 1320, 1560, 1680, 1920, 2040, 2280, 2640, 2760, 3120, 3360, 3480, 3720, 4080, 4440, 4680, 5160, 5880, 6360, 7080]}
for k in ("length", "money", "amount"): PLAIN[k] = [12, 14, 16, 18, 22, 24, 26, 28, 32, 34, 36, 38, 42, 44, 46, 48, 52, 54, 56, 58, 62, 64, 66, 68, 72, 74, 76, 78, 84, 86, 88, 92, 94, 96]
def assign():
    """192 tellings: every build four times, in four fields, with four scales; telling t of all builds goes to writer t"""
    r = random.Random(20261227); o = []
    for k in W.W:
        F = r.sample(range(24), 16)          # inside one kind no field comes twice: a neighbour in the same field is always of another kind
        for v in range(4):
            Z = r.sample(PLAIN[W.W[k][0]], 4)
            for t in range(4): o.append(dict(kind=k, build=v, telling=t, field=FIELDS[F[4*v + t]], S=Z[t], unit=W.W[k][0]))
    r.shuffle(o)
    for i, x in enumerate(o): x["id"] = i
    json.dump(o, open(R + "assigned.json", "w"), indent=0); print(len(o), "tellings; stories per field", sorted(sum(x["field"] == f for x in o) for f in FIELDS))
WRITE = """Read the file SHEET. It holds 48 short programs, each with a number and a field of life. Tell every one of them as a situation in its field: somebody from that field describes how something goes there. The story must behave EXACTLY like the program: a careful reader who has only your story must be able to write a program that gives the same result.
Rules for each story:
- 60 to 130 words, plain sentences, in the ordinary words of that field. S and every other number of the program appear with their values, S with a fitting unit (the sheet says what kind of quantity it is). Choose things that fit that field and those sizes; the situation may be a little odd, but it must be clear.
- Say every rule that matters: what is random and how (each equally likely, anywhere in between, one of four cases ...), in what order things happen, what happens at the same moment, when it ends, what is lost. Leave out what is only bookkeeping of the program (such as over how many days it averages; say "on average over a very long time").
- No word of programming or mathematics such as variable, list, index, simulation, algorithm, uniform distribution, expected value. No hint what the result might be. Do not mention that there is a program, or that other stories exist.
- Two stories of similar programs must each be told from the start, in words of their own; never refer to another story.
- End with one question that asks for exactly the number the program returns, and name its unit.
Do not run any program and do not work out any result. Write the file OUT: a JSON list of 48 objects {"id": number, "story": text without the question, "question": the question, "unit": unit of the answer}. Write it in four parts of 12 as you go (save after each part). Your last message: only the number of stories written."""
def sheets(d):
    A = json.load(open(R + "assigned.json")); os.makedirs(d, exist_ok=True)
    for t in range(4):
        with open(f"{d}/writer{t}.txt", "w") as f:
            for x in sorted((x for x in A if x["telling"] == t), key=lambda x: x["id"]): f.write(f"### id {x['id']}\nfield: {x['field']}\nS = {x['S']} ({x['unit']})\n{W.text(x['kind'], x['build'])}\n\n")
    print("four sheets", [os.path.getsize(f"{d}/writer{t}.txt") for t in range(4)])
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "assign": assign()
    elif c == "sheets": sheets(sys.argv[2])
