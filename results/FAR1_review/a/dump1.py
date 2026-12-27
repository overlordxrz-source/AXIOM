import sys,json
for n,l in enumerate(open(sys.argv[1])):
    d=json.loads(l); m=d.get('message') or {}; c=m.get('content')
    print(n,d.get('type'),d.get('subtype'),d.get('timestamp'),m.get('model'),str(m.get('usage'))[:260])
    if d.get('attachment'): print('   ATT',str(d['attachment'])[:500])
    if isinstance(c,str): print('   STR',len(c))
    else:
        for b in c or []: print('   B',b.get('type'),str({k:v for k,v in b.items() if k not in('type','signature')})[:350])
