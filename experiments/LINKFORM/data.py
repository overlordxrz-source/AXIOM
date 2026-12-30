"""Re-read immutable local library entries, never the active research notes."""
from pathlib import Path
import re, sqlite3, zlib, hashlib

DB=Path(__file__).resolve().parents[3]/'AXIOM-Library/data/pass.db'

def extract():
    db=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
    def span(i,origin):
        blob,ref=db.execute('select s.text,d.origin from spans s join docs d on s.doc=d.id where s.id=?',(i,)).fetchone()
        assert ref==origin or (origin=='math' and ref.startswith('libre.gz:'))
        return zlib.decompress(blob).decode()
    text=span(693323,'papers18.gz:5173')
    assert text.startswith('Table 26:') and 'Player 1 is the row agent' in text
    table=text.split('Table 27:')[0].splitlines()
    labels=[s.strip() for s in table[0].split('|')[1:-1]]
    assert len(set(labels))==len(labels)==17
    games={}
    for i,line in enumerate(table[2:19]):
        name,*values,overall=[s.strip() for s in line.split('|')]
        assert name==labels[i] and len(values)==17 and values[i]=='-'
        games.update({(i,j):int(v) for j,v in enumerate(values) if i!=j})
    assert len(games)==272 and 0<=min(games.values())<=max(games.values())<=100
    yield 'competition',labels,games
    for sid,tag,m in [(95716,'scholarship',4),(95714,'vacation',3)]:
        raw=span(sid,'math')
        part=raw.split(r'\begin{array}',1)[1].split(r'\end{array}',1)[0]
        rows=[s for s in part.splitlines() if '&' in s]
        weights=[int(x) for x in re.findall(r'&\s*(\d+)',rows[0])]
        ranks=[re.findall(r'&\s*\\(?:text|mathrm)\s*\{\s*([A-Z])\s*\}',r) for r in rows[1:]]
        assert len(weights)==4 and len(ranks)==m and all(len(r)==4 for r in ranks)
        ballots=list(zip(*ranks))
        labels=sorted(set(ballots[0]))
        assert len(labels)==m and all(sorted(b)==labels for b in ballots)
        assert 100%sum(weights)==0
        data={(i,j):sum(w for b,w in zip(ballots,weights) if b.index(a)<b.index(z))*100//sum(weights)
              for i,a in enumerate(labels) for j,z in enumerate(labels) if i!=j}
        yield tag,labels,data
