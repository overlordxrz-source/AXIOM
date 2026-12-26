"""python3 mix.py FOLDER : collected.json + plant.json -> mixed.txt, mix_key.json (order by lot), as for INNER3"""
import json,random,sys; F=sys.argv[1]; C=json.load(open(F+'/collected.json')); E=[]
for i,c in enumerate(C,1):
    for j,r in enumerate(c['rules'],1): E.append(dict(src=f'{i}.{j}',rule=r['rule'],formula=r['formula'],stated=r['widely_stated'],situations=r['situations']))
E+=json.load(open(F+'/plant.json')); random.Random(4).shuffle(E); json.dump({f'R{k}':e for k,e in enumerate(E,1)},open(F+'/mix_key.json','w'),ensure_ascii=False,indent=1)
with open(F+'/mixed.txt','w') as f:
    for k,e in enumerate(E,1):
        f.write(f"R{k}  {e['rule']}\n   formula: {e['formula']}\n"+''.join(f"   {m} [{s['field']}] {s['name']} -- {s['this_is_that']}\n" for m,s in enumerate(e['situations'],1)))
print(len(E),'entries;',[len(c['rules']) for c in C],'collected; not widely stated:',[sum(not r['widely_stated'] for r in c['rules']) for c in C],'; situations',[sum(len(r['situations']) for r in c['rules']) for c in C])
