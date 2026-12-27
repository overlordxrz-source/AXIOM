"""reads the pilot.   python3 blind1_pilot_read.py WORKFLOW_OUTPUT"""
import sys, os, json, re; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; import blind1 as b
t = open(sys.argv[1]).read(); d = json.JSONDecoder(); x = None
for i in (m.start() for m in re.finditer(r"\{", t)):
    try: x, _ = d.raw_decode(t[i:])
    except ValueError: continue
    if "judged" in x: break
    if "result" in x and isinstance(x["result"], dict) and "judged" in x["result"]: x = x["result"]; break
R = os.path.join(H, "..", "..", "results", "BLIND1", ""); json.dump(x, open(R + "pilot.json", "w"), ensure_ascii=False, indent=0); L = b.rules()[1]; C = json.load(open(R + "pilot_controls.json")); D = {int(m[1]): (int(m[2]), m[3], m[4].strip()) for m in re.finditer(r"^\W*(\d+)\W*\|\s*(\d+)\s*\|\s*(WHOLE|PART|NONE)\b[^|\n]*\|?(.*)$", x["judged"], re.M)}
print("items", len(x["items"]), "judged", len(D)); ok = 0
for i, q in enumerate(x["items"]):
    r, w, why = D.get(i, (0, "missing", ""))
    if q["sort"] == "control": g = tuple(L[r-1]) == tuple(C[q["n"]]) and w == "WHOLE"; ok += g; print("" if g else f"  control missed: {C[q['n']]} -> {L[r-1] if r else None} {w} {why}", end="" if g else "\n")
    elif w != "NONE": print("  blind", w, L[r-1] if r else None, "|", why, "|", q["text"][:160])
print("controls right", ok, "of", len(C)); print("blind notes:", {w: sum(D.get(i, (0, "missing"))[1] == w for i, q in enumerate(x["items"]) if q["sort"] == "blind") for w in ("WHOLE", "PART", "NONE", "missing")})
