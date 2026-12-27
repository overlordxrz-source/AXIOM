"""the author's program, unchanged, with other seeds (random.Random(k) -> random.Random(k + shift)); prints only"""
import sys, random
R = random.Random; shift = int(sys.argv[2])
class Q(R):
    def __init__(s, x=None): super().__init__(x + shift if isinstance(x, int) else x)
random.Random = Q; sys.argv = ["pieces.py", sys.argv[1]]
exec(compile(open("/Users/overlord/Projects/AXIOM/experiments/pieces/pieces.py").read(), "pieces.py", "exec"))
