"""Point 3: every pair of the pool in an order of my own, without group names. Usage: blindjudge.py START END"""
import json, random, sys
R='/Users/overlord/Projects/AXIOM/results/RATE1/'
I=json.load(open(R+'notes.json')); D=json.load(open(R+'pool.json'))
r=random.Random('reviewer order'); rd=[tuple(p) for p in D['groups']['readers']]; rest=[tuple(p) for p in D['pairs'] if tuple(p) not in set(rd)]
r.shuffle(rest); first=rd+rest[:28]; r.shuffle(first); order=first+rest[28:]   # the first 56 are the asked mixture
json.dump(order, open('/Users/overlord/Projects/AXIOM/results/RATE1_review/order.json','w'))
for q in range(int(sys.argv[1]), min(int(sys.argv[2]), len(order))):
    a,b=order[q]; print(f"#{q}\nA {I[a]['text']}\nB {I[b]['text']}")
