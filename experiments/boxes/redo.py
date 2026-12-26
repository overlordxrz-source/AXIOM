"""second server for tries that must be repeated: same machines and task texts, new names, fresh 24 tests. usage: redo.py PORT KEY.json ASKS.json OUTDIR ID..."""
import json, os, random, socketserver, string, sys, threading
port, key, asks, out, ids = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
K = json.load(open(key)); A = {t["id"]: t["text"] for t in json.load(open(asks))}; T = {t["id"]: t for t in K["tries"]}; new = {}
r = random.SystemRandom()
for i in ids:
    n = "".join(r.sample(string.ascii_uppercase, 6)); d = os.path.join(out, n); os.makedirs(d); new[n] = dict(T[i], id=n, asked=[], repeats=i)
    p = os.path.join(d, "poke.py"); s = A[i]; old = s.split("`python3 ")[1].split(" ")[0]
    if os.environ.get("NOSHELF"): assert "\n\nOn a shelf lie" in s; s = s.split("\n\nOn a shelf lie")[0]
    open(os.path.join(d, "task.txt"), "w").write(s.replace(old, p).replace(i, n) + (("\n\n" + os.environ["HINT"]) if os.environ.get("HINT") else ""))
    open(p, "w").write(f'import json,socket,sys\ns=socket.create_connection(("127.0.0.1",{port}))\ns.sendall((json.dumps({{"cmd":"poke","id":sys.argv[1],"x":sys.argv[2:]}})+"\\n").encode())\nprint(s.makefile().read())\n')
lock = threading.Lock()
class H(socketserver.StreamRequestHandler):
    def handle(self):
        try:
            q = json.loads(self.rfile.readline())
            with lock:
                if q["cmd"] == "poke":
                    t = new[q["id"]]; o = []
                    for x in map(int, q["x"]):
                        if not 0 <= x < 4096: o.append(f"{x}: not on the dial")
                        elif len(t["asked"]) >= 24: o.append(f"{x}: no tests left")
                        else: y = K["machines"][t["m"]]["tab"][x]; t["asked"].append((x, y)); o.append(f"{x} -> {y}")
                    a = "\n".join(o + [f"tests used: {len(t['asked'])} of 24"])
                elif q["cmd"] == "dump": json.dump(list(new.values()), open(os.path.join(out, "..", "boxkeep", os.environ.get("NAME", "redo_tries.json")), "w")); a = "written"
        except Exception: a = "not understood"
        self.wfile.write(a.encode())
class Sv(socketserver.ThreadingTCPServer): allow_reuse_address = True; daemon_threads = True
print(json.dumps(list(new)), flush=True); Sv(("127.0.0.1", port), H).serve_forever()
