"""LAYER1, controls: made-up states through the whole of layer2.test. One line per world on the screen, the full text in OUT.full.txt.   worlds.py OUT LOTS WORLD:SEED:STRENGTH ...
WORLD-in = the same world, but close relatives of the tested laws stay in the learning (what the repair is for)"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import layer2 as M
out=sys.argv[1]; n=int(sys.argv[2]); G=M.prepare(M.frame()); full=open(out+'.full.txt','w')
for name,seed,a in [j.split(':') for j in sys.argv[3:]]:
    L=[]; H=dict(G); H['S']=M.world(name.split('-')[0],seed,a,G)
    if name.endswith('-in'): H['out']=[set()]*10
    v,l=M.test(H,n,workers=5,say=lambda *x:L.append(' '.join(map(str,x)))); full.write(f'##### {name} seed {seed} strength {a}\n'+'\n'.join(L)+'\n\n'); full.flush(); g=lambda s:[x for x in L if s in x][0].strip()
    f=lambda k:g('  '+k+' ').replace(k,'').strip(); y=g('V1 against'); z=g('sign tests by'); num=lambda t,k:t.split(k)[1].split()[0].strip(',;')
    print(f'{name:10s} seed {seed:>2s} strength {a:>3s}: V1 {"YES" if v else "no ":3s} LAW {"YES" if l else "no ":3s} trained {f("trained")} untrained {f("untrained")} | gain {y.split("untrained ")[1].split(", laws")[0]} | any part out {g("gain when any one part").split("at least ")[1].split()[0]} | p: lot {num(y,"lot p ")} untrained {num(y.split("untrained")[1]," p ")} divided {num(y.split("only divided")[1]," p ")} | other unit: untrained {num(z,"untrained p ")} divided {num(z,"only divided p ")} | relatives {g("against close relatives").split("laws): ")[1]}',flush=True)
