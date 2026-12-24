# synthetic control for riff: does ANY wav layout make its computed places matter? made here, no real file
import struct,sys,runpy
sys.argv=['b2.py','small.lst','0','999','soft']; g=runpy.run_path('b2.py'); strip,ask=g['strip'],g['ask']
import os; D=os.getcwd()+'/'
def ch(i,d): return i+struct.pack('<I',len(d))+d+(b'\0' if len(d)%2 else b'')
fmt=ch(b'fmt ',struct.pack('<HHIIHH',1,2,44100,176400,4,16)); data=ch(b'data',b'\0'*400); L={'fmt first':fmt+data,'junk first':ch(b'JUNK',b'\0'*28)+fmt+data,'bext first':ch(b'bext',b'\0'*602)+fmt+data,'LIST first':ch(b'LIST',b'INFO'+ch(b'ISFT',b'abcd'))+fmt+data}
P=[]
for k,v in L.items(): p=D+'syn_'+k.replace(' ','_')+'.wav'; open(p,'wb').write(b'RIFF'+struct.pack('<I',len(v)+4)+b'WAVE'+v); P.append(p)
n,a,b=strip('riff'); x,y=ask(a,'syn.a',P)[0],ask(b,'syn.b',P)[0]
for p in P: print(p.split('/')[-1],'hit' if x[p.encode()]!=y[p.encode()] else 'no hit','recognised' if x[p.encode()].strip()!=b'data' else 'plain data')
