s=open('write_final.py').read()
i=s.index('solution="""Turn one spin over');j=s.index('""",answer="-97")')
s=s[:i]+'''solution="""Flip one spin and change the signs of all its couplings: every energy term stays the same. The product of signs round a closed chain stays too, since a flipped spin on it alters two of its links. If all links of a chain are content, flipping its down spins makes all signs positive. So a chain with an odd number of negative couplings has at least one violated link.
Negative couplings in the four squares, left to right: 3, 4, 3, 1.
First square: weakest link 3. Third and fourth share a4-b4, strength 12; without it they need two separate links, at least 10 + 10. The first shares no link with them, so at least 3 + 12 = 15 is violated.
Reached with a1, a2, a4, b3 up, the rest down. Strengths add to 127; a violated link costs double: -127 + 2 x 15 = -97.'''+s[j:]
open('write_final.py','w').write(s)
