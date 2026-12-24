import collections
c=collections.Counter()
for p in open('samples.lst').read().split('\n'):
    try: b=open(p,'rb').read(12)
    except OSError: continue
    for n,t in (('RIFF',b[:4]==b'RIFF'),('RIFF-WAVE',b[:4]==b'RIFF' and b[8:12]==b'WAVE'),('RIFF-WEBP',b[8:12]==b'WEBP'),('RIFF-AVI',b[8:12]==b'AVI '),('FORM aiff',b[:4]==b'FORM'),('Ogg',b[:4]==b'OggS'),('fat',b[:4]==b'\xca\xfe\xba\xbe'),('ID3',b[:3]==b'ID3'),('gzip',b[:2]==b'\x1f\x8b'),('CFB',b[:4]==b'\xd0\xcf\x11\xe0'),('asf',b[:4]==b'0&\xb2u'),('PDB palm',False)): c[n]+=t
print(c)
