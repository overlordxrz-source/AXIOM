"""which tries had a search cut off by the tool, and did they relearn the amounts? usage: cutoff.py TRANSCRIPT_DIR"""
import json, glob, re, sys
for f in sorted(glob.glob(sys.argv[1] + "/agent-*.jsonl")):
    name, hits, code, last = None, [], [], None
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        c = d.get("message", {}).get("content")
        if isinstance(c, str): m = re.search(r"/bx/([A-Z]{6})", c); name = name or (m and m.group(1)); continue
        for b in c or []:
            t = json.dumps(b, ensure_ascii=False)
            if not name: m = re.search(r"/bx/([A-Z]{6})", t); name = m and m.group(1)
            if b.get("type") == "tool_use":
                if b["name"] == "Bash": code.append(b["input"].get("command", "")); b["input"].get("run_in_background") and hits.append("asked for background")
                elif b["name"] == "StructuredOutput": last = b["input"].get("verdict")
                else: hits.append("TOOL " + b["name"])
            if b.get("type") == "tool_result":
                for w in ("foreground sleep", "timed out", "moved to the background", "running in background", "Command timed out", "Exit code 143", "Exit code 137", "SIGTERM"):
                    if w in t: hits.append(w)
    a = "\n".join(code); print(name, last, "| commands", len(code), "| cut off:", sorted(set(hits)) or "-", "| learns amounts in code:", bool(re.search(r"setdefault|not in (mem|tab|d|table|T|slot|off|delta)|\.get\(", a)))
