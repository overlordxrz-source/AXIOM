"""Point 4: 60 blind notes drawn with a fixed seed; prints only number, writer/arm hidden, and text."""
import json, random
I = json.load(open('/Users/overlord/Projects/AXIOM/results/RATE1/notes.json'))
b = [i for i, x in enumerate(I) if x['sort'] == 'blind']
s = sorted(random.Random(20261227).sample(b, 60))
json.dump(s, open('/Users/overlord/Projects/AXIOM/results/RATE1_review/draw60.json', 'w'))
print(len(b))
for i in s: print(f"[{i}] {I[i]['text']}")
