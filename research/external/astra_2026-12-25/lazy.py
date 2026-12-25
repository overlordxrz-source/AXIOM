"""Exploratory replay only. Requires trusted interim source, g++ and C++17.
Writes to a new temporary directory only. Run with path to the interim build.
"""
import sys, tempfile, subprocess, re
from pathlib import Path
src=Path(sys.argv[1]).resolve()
base=src/'experiments/lift'
original=(base/'arrange.cpp').read_text()
key='if(arm!=1)list(-1);const int c0=co.size();'
pos='bool none=conf(base,base,0)==0;'
assert original.count(key)==original.count(pos)==1
lazy=original.replace(key,'').replace(pos,pos+key.replace('arm!=1','arm!=1&&!none'))
def total(rows): return round(sum(float(re.search(r'bill ([\d.]+)M',r)[1]) for r in rows),1)
def strip(r):return re.sub(r'companions listed .*? \| enough sets (.*?) \| bill .*? \| ',r'\1 | ',r)
with tempfile.TemporaryDirectory() as d:
    p=Path(d)
    (p/'lift.h').write_bytes((base/'lift.h').read_bytes())
    (p/'input.txt').write_bytes((base/'loops22.txt').read_bytes()+(base/'controls.txt').read_bytes())
    baseline=(src/'results/ARRANGE/arm0.txt').read_text().splitlines()
    for name,code in [('replay',original),('deferred',lazy)]:
        (p/'trial.cpp').write_text(code)
        subprocess.run(['g++','-O3','-std=c++17','trial.cpp','-o','trial'],cwd=d,check=True)
        for seed in [1]:
            ans=subprocess.run(['./trial','input.txt','-',str(seed),'0'],cwd=d,check=True,capture_output=True,text=True).stdout.splitlines()
            assert len(ans)==26
            print(name,seed,'matching full lines',sum(x==y for x,y in zip(ans,baseline)),'matching after dropping companion count and cost',sum(strip(x)==strip(y) for x,y in zip(ans,baseline)),flush=True)
            print('Different rows after dropping those fields:',[x.split('|')[0].strip() for x,y in zip(ans,baseline) if strip(x)!=strip(y)])
            for n in (22,26):
                b=total(baseline[:n]); t=total(ans[:n])
                print('n',n,'successes',sum(' | FOUND | ' in x for x in ans[:n]),'old/new (million)',b,t,'saving %',round(100*(1-t/b),3),flush=True)

            if name=='replay':
                first=ans
                print('Original local max-block-1:',ans[21],flush=True)
            else:
                assert list(map(strip,first))==list(map(strip,ans))
                print('All decisions, rules, tried counts, schedules and reported checks match locally.')
                for n in (22,26):
                    b=total(first[:n]); t=total(ans[:n])
                    print('LOCAL PAIRED n',n,'old/new (million)',b,t,'saving %',round(100*(1-t/b),3),flush=True)
