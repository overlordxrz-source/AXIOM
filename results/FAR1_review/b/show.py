import json,sys
K={x['id']:x for x in json.load(open('results/FAR1/key.json'))}
R=json.load(open('results/FAR1/tries.json'))
for a in sys.argv[1:]:
  print('=====',a)
  for x in sorted((x for x in R if x['arm']==a),key=lambda x:x['world']):
    k=K[x['id']]
    print(x['id'],'w',x['world'],'wr',x['writer'],'R' if x['right'] else '-','given',x['given'],'tok',x['tokens'],'k,m',k['k'],k['m'],''.join(b+k['part'][b]+' ' for b in 'ABCD')); print('   ',x['text'])
