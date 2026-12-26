"""five open machines for STUDY1: each folder holds only the task and the 4,096 strokes. The key (which build) is written apart. usage: study_make.py DIR KEYFILE"""
import json, os, random, string, sys
from worlds import *
r = random.Random(int.from_bytes(os.urandom(16), "big")); key = {}
for b in r.sample(list(BUILDS), 5):
    i = "".join(r.sample(string.ascii_uppercase, 5)); m = machine(*BUILDS[b], r); d = os.path.join(sys.argv[1], i); os.makedirs(d)
    json.dump(m["tab"], open(os.path.join(d, "strokes.json"), "w")); key[i] = {"build": b, "look": m["look"], "move": m["move"], "tab": m["tab"]}
json.dump(key, open(sys.argv[2], "w")); print(json.dumps(list(key)))
