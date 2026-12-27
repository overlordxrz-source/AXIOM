"""What the pilot allows: 0 of 40 blind notes tell any of the 38 rules.  How large must a shelf be, and how sharp a finder, for one fitting note to be cheaper than the rivals?   python3 blind1_need.py"""
import math
up = 1 - .05**(1/40); r = up/38; m = math.log(.5)/math.log(1 - r); print(f"share of notes that tell one of the 38 rules: at most {up:.3f} (95%); for one given rule on average at most {r:.5f}; shelf that holds it with chance one half: at least {m:.0f} notes")
print("the manuals (SHELF3): 1 of 256 searched passages")
for w, b in (("asking again", 11249), ("six notes by lot", 8709), ("six notes by shared words", 7942)):
    print(f"to beat {w} ({b} tokens a solved question), even if the note is surely there:", "; ".join(f"carrying over {c} tokens: at most {b/(282 + c):.0f} notes tried, finder at least {1 - (b/(282 + c) - 1)/(m - 1):.3f}" for c in (0, 300, 600)))
