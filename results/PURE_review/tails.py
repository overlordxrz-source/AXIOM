import json
R='/Users/overlord/Projects/AXIOM/results/'
for d in ('PURE1','PURE2'):
    for x in json.load(open(R+d+'/key.json')):
        if x['world']==0:
            t=open(R+d+'/texts/'+x['id']+'.txt').read().split('Such a sequence exists.')[1].strip(); print('##',x['arm'],len(t.split()),'words:',t)
