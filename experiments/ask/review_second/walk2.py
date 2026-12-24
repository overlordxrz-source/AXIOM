# all files of rarer containers, by content; system and program folders only
import os,collections
G=collections.defaultdict(list); n=0
for top in ('/usr','/System/Library','/Library','/opt/homebrew','/Applications'):
    for r,d,fs in os.walk(top):
        for x in fs:
            p=os.path.join(r,x)
            if '\n' in p or '\\' in p: continue
            try:
                if os.path.islink(p) or not os.path.isfile(p): continue
                with open(p,'rb') as h: b=h.read(1100)
            except OSError: continue
            n+=1; s=b[:4]
            k=('riff' if s in(b'RIFF',b'RIFX') else 'iff' if s==b'FORM' else 'ogg' if s==b'OggS' else 'id3' if s[:3]==b'ID3' or s==b'fLaC' else 'gpt' if b[512:520]==b'EFI PART' else 'boot' if b[510:512]==b'\x55\xaa' else 'cfb' if s==b'\xd0\xcf\x11\xe0' else 'pgp' if s[:1] in(b'\x99',b'\x98',b'\xc6',b'\x85') and x.lower().endswith(('.gpg','.pgp','.kbx','.sig','.key')) else 'gz' if s[:2]==b'\x1f\x8b' else 'elf' if s==b'\x7fELF' else 'bin' if not s.isascii() or b'\0' in s else None)
            if k and (k not in('gz','elf','bin') or len(G[k])<{'gz':300,'elf':300,'bin':20000}[k]): G[k].append(p)
print(n,{k:len(v) for k,v in G.items()})
open('targeted.lst','w').write('\n'.join(p for v in G.values() for p in v))
