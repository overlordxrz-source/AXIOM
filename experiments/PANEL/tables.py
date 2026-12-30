"""Read only the four bundled CSVs. Use exact scaled integers throughout."""
from fractions import Fraction as F
import csv, hashlib, math
from collections import defaultdict
from pathlib import Path
import statsmodels.datasets as datasets

def panels():
    for name in ['elnino','co2','fertility','grunfeld']:
        path=Path(getattr(datasets,name).__file__).parent/(name+'.csv')
        with path.open() as f:
            rows=list(csv.DictReader(f))
        if name=='elnino':
            data=[[F(v) for k,v in row.items() if k!='YEAR'] for row in rows]
            gap=F(1)
        if name=='co2':
            months=defaultdict(list)
            for row in rows:
                if row['co2']:
                    months[row['date'][:6]].append(F(row['co2']))
            data=[]
            for year in sorted({k[:4] for k in months}):
                block=[months[year+f'{m:02}'] for m in range(1,13)]
                if all(block):
                    data.append([sum(x)/len(x) for x in block])
            gap=F(2)
        if name=='fertility':
            years=[str(y) for y in range(1960,2011,5)]
            data=[[F(row[y]) for y in years] for row in rows if all(row[y] for y in years)]
            gap=F(1,2)
        if name=='grunfeld':
            years=sorted({r['year'] for r in rows})
            firms=sorted({r['firm'] for r in rows})
            series={(r['firm'],r['year']):F(r['invest']) for r in rows}
            data=[[series[i,j] for j in years] for i in firms]
            assert min(map(min,data))>0
            gap=None
        assert min(len(data),len(data[0]))>=8 and len(set(map(len,data)))==1
        den=math.lcm(4,*(x.denominator for row in data for x in row))
        matrix=[[int(x*den) for x in row] for row in data]
        yield name,matrix,int(gap*den) if gap else None,hashlib.sha256(path.read_bytes()).hexdigest()

def threshold(gap,scale):
    if gap is not None:
        return lambda a,b: (b-a)*2>gap*scale
    if scale==1:
        return lambda a,b: b*b>2*a*a
    return lambda a,b: b>scale*a
