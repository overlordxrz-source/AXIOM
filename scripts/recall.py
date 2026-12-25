#!/usr/bin/env python3
"""The project's memory. Everything stays on this Mac; nothing here needs a network or a model.

  recall.py WORDS...            what do we know about this? cards first, then the best places in all notes and commit titles
  recall.py --reviewer WORDS... the same for an independent reviewer: no cards, no owner's messages
  recall.py brief               text for the start of a session and after every compression of the memory (hook)
  recall.py message             reads the owner's new message from the hook and brings the cards it names (hook)
  recall.py guard               refuses commands that would open the files nobody may open (hook)
  recall.py check               are map, cards and handoff short, linked, quoted word for word and up to date?
  recall.py selftest            controls for all of it

Never opened or indexed: see FORBIDDEN. Any internal error in a hook lets the work go on.
"""
import fnmatch, glob, json, os, re, shlex, sqlite3, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = re.compile(r"REVIEW_LOOP_DESIGN\.md|(?<![\w-])SEAL\.md|(?<![\w-])LIVE2[\w.-]*")
SKIP = re.compile(r"^(exports|scratch|\.venv)/|/route1_review/")
DB = os.path.join(ROOT, "scratch", "recall.db")
CARDS = os.path.join(ROOT, "research", "CARDS.md")
LIMIT = 9500  # a hook may hand over 10,000 characters
LABEL = re.compile(r"\b(F\d{3}[a-k]?|X\d{1,2}[a-c]?|AX\d{1,2}|E\d{3}b?|D\d{3}|H[23]E\d\w*|C\d{3}|[A-Z]{4,9}\d)\b")


def git(*a):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True).stdout


def allowed(path):
    return not FORBIDDEN.search(path) and not SKIP.search(path)


# ---------- cards ----------
def cards(path=CARDS):
    out = []
    for part in re.split(r"^## ", open(path, encoding="utf-8").read(), flags=re.M)[1:]:
        name, _, body = part.partition("\n")
        f = {k: v.strip() for k, v in re.findall(r"^\*\*(\w+):\*\* (.*(?:\n(?!\*\*\w+:\*\*|\n).*)*)", body, re.M)}
        out.append(dict(name=name.strip(), body=body.strip(), names=[name.strip()] + [x.strip() for x in f.get("also", "").split(";") if x.strip()], **{"f": f}))
    return out


def named(text, cs):
    """cards whose name or other name stands in the text, in order of appearance"""
    hits = []
    for c in cs:
        at = [m.start() for n in c["names"] for m in [re.search(r"(?<![\w-])" + re.escape(n).replace(r"\ ", r"[\s-]+") + r"(?:s|es)?(?![\w-])", text, re.I)] if m]
        if at:
            hits.append((min(at), c))
    return [c for _, c in sorted(hits, key=lambda h: h[0])]


def label_lines(text, cs, most=6):
    """experiment numbers in the text that no card names: where their files are"""
    known = {n.lower() for c in cs for n in c["names"]}
    files = [f for f in git("ls-files", "research", "results", "experiments").split("\n") if f.endswith(".md") and allowed(f)]
    out = []
    for lab in dict.fromkeys(LABEL.findall(text)):
        if lab.lower() in known:
            continue
        own = [f for f in files if re.search(r"(?<![A-Za-z0-9])" + lab + r"(?![A-Za-z0-9])", f)]
        own.sort(key=lambda f: ("READING" not in f, "experiment_reports" not in f, "reviews" not in f, len(f)))
        if own:
            out.append(f"{lab}: " + ", ".join(own[:3]))
    return out[:most]


# ---------- full text ----------
def chunks(text):
    head, buf, start, out = "", [], 1, []
    for n, line in enumerate(text.split("\n") + [""], 1):
        single = line.startswith(("|", "- ", "* ", "#")) or re.match(r"\d+\. ", line)
        if buf and (not line.strip() or single):
            out.append((start, head, "\n".join(buf)))
            buf = []
        if line.startswith("#"):
            head = line.lstrip("# ").strip()[:120]
        if line.strip() and not re.fullmatch(r"[|\-: ]+", line):
            if not buf:
                start = n
            buf.append(line[:4000])
    return out


def index(quiet=True):
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    c = sqlite3.connect(DB, timeout=20)
    c.execute("create table if not exists file(path text primary key, stamp text)")
    c.execute("create virtual table if not exists t using fts5(body, head, path, line unindexed, tokenize='porter unicode61')")
    have = dict(c.execute("select path, stamp from file"))
    want = {}
    for f in set(git("ls-files", "*.md", "*.txt").split("\n")) | set(git("ls-files", "-o", "--exclude-standard", "*.md").split("\n")):
        if f and allowed(f) and (f.endswith(".md") or f.startswith("research/directives/")) and os.path.isfile(os.path.join(ROOT, f)):
            s = os.stat(os.path.join(ROOT, f))
            want[f] = f"{s.st_mtime_ns}-{s.st_size}"
    want["(commits)"] = git("rev-parse", "HEAD").strip()
    for f in set(have) - set(want) | {f for f in want if have.get(f) != want[f]}:
        c.execute("delete from t where path=?", (f,))
        c.execute("delete from file where path=?", (f,))
        if f not in want:
            continue
        if f == "(commits)":
            rows = [(s, d, f, h) for h, d, s in (l.split("\t", 2) for l in git("log", "--format=%h%x09%as%x09%s").split("\n") if l.count("\t") >= 2)]
        else:
            rows = [(b, h, f, n) for n, h, b in chunks(open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read())]
        c.executemany("insert into t values(?,?,?,?)", rows)
        c.execute("insert into file values(?,?)", (f, want[f]))
    c.commit()
    return c


STOP = set("a an the of to in on for and or is are was were be been do does did we i it that this with from by at as what which who how why when can could would has have had not no any there their its if than then into about ever our you us one ones out up so".split())


def search(words, reviewer=False, most=10, cs=()):
    c = index()
    ws = [w for w in re.findall(r"[\w']+", " ".join(words).lower()) if w not in STOP]
    q = lambda op, w: f" {op} ".join('"' + x.replace('"', "") + '"' for x in w)
    if not ws:
        return []
    more = [n for k in named(" ".join(words), cs) for n in k["names"]]
    found, seen = [], set()
    plans = [q("AND", ws)] + ([" OR ".join('"' + n.replace('"', "") + '"' for n in more)] if more else []) + [q("OR", ws)]
    for step, query in enumerate(plans):
        for body, head, path, line, r in c.execute("select body, head, path, line, bm25(t, 1.0, 2.0, 1.5) from t where t match ? order by 5 limit 150", (query,)):
            if (path, line) in seen or path == "research/CARDS.md" or reviewer and (path.startswith("research/directives") or path == "IDEAS-LEDGER.md"):
                continue
            seen.add((path, line))
            covered = len({w for w in ws if w[:5] in (body + head).lower()}) / len(ws)
            good = 1.3 if re.search(r"directives|READING|reviews/REVIEW|assessments|IDEAS-LEDGER", path) else .7 if re.search(r"HANDOFF-ARCHIVE|raw_|external|PROMPT|PACKET|DRAFT", path) else 1
            found.append((-r * good * (.3 + covered) * (1.5 if step == 0 else 1), path, line, head, body))
    found.sort(key=lambda x: -x[0])
    out, per = [], {}
    for h in found:
        if per.get(h[1], 0) < (3 if h[1] == "(commits)" else 2):
            per[h[1]] = per.get(h[1], 0) + 1
            out.append(h)
        if len(out) == most:
            break
    return out


def show(hits, words, width=420):
    ws = [w[:5].lower() for w in re.findall(r"\w+", " ".join(words)) if w.lower() not in STOP]
    for _, path, line, head, body in hits:
        text = re.sub(r"\]\([^)]*\)", "]", body).replace("\n", " ")
        at = min([i for w in ws for i in [text.lower().find(w)] if i >= 0] or [0])
        cut = max(0, at - width // 3)
        mark = "  [holds WITHDRAWN or replaced text: read the place]" if "~~" in body or re.search(r"withdrawn|superseded|void", body + head, re.I) else ""
        print(f"{'commit ' + str(line) if path == '(commits)' else f'{path}:{line}'}  ({head}){mark}\n    {'…' if cut else ''}{text[cut:cut + width]}{'…' if len(text) > cut + width else ''}")


# ---------- hooks ----------
def owner_messages(transcript, most=4, size=700):
    """the owner's last messages, word for word, from the session's own record on this Mac"""
    try:
        with open(transcript, "rb") as f:
            f.seek(max(0, os.path.getsize(transcript) - 40_000_000))
            lines = f.read().decode("utf-8", "ignore").split("\n")
    except (OSError, TypeError):
        return []
    out = []
    for l in lines:
        if '"human"' not in l and '"queued_command"' not in l:
            continue
        try:
            d = json.loads(l)
        except ValueError:
            continue
        a = d.get("attachment") or {}
        if d.get("isSidechain"):
            continue
        if d.get("type") == "user" and (d.get("origin") or {}).get("kind") == "human":
            c = d["message"]["content"]
            t = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
        elif a.get("type") == "queued_command" and isinstance(a.get("prompt"), str) and (a.get("origin") or {"kind": "human"}).get("kind") == "human":
            t = a["prompt"]
        else:
            continue
        t = re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S).strip()
        if t and not t.startswith(("<task-notification", "<agent-message", "[SYSTEM", "<command", "<local-command")) and t not in [x[1] for x in out]:
            out.append((d.get("timestamp", "")[:16], t))
    return [(w, t if len(t) <= size else t[:size] + f" … ({len(t):,} characters; look in research/directives)") for w, t in out[-most:]]


def stale(cs, log=None):
    """cards with a source that was committed to later than the card's own last change (same commit is fine)"""
    log = log if log is not None else git("log", "--since=2026-12-20", "--format=%x00%H", "--name-only")
    order = {}  # path -> position of its newest commit, 0 = newest
    blocks = log.split("\0")[1:]
    for k, block in enumerate(blocks):
        for n in block.split("\n")[1:]:
            order.setdefault(n, k)
    out = []
    for c in cs:
        new = [p for p in sources(c) if order.get(p, 10 ** 9) < changed(c, len(blocks), order)]
        if new:
            out.append((c["name"], new))
    return out


def changed(c, last, order):
    """position of the newest commit in which this card's own text changed"""
    k = order.get("research/CARDS.md", -1)
    if k < 0 or "blame" in c:
        return c.get("blame", k)
    text = git("log", "--format=%x00%H", "-L", f"/^## {re.escape(c['name'])}$/,/^\\*\\*checked/:research/CARDS.md", "-s", "-1")
    h = text.strip("\0\n ")[:40]
    count = git("rev-list", "--count", f"{h}..HEAD").strip() if h else ""
    return int(count) if count.isdigit() else -1


def sources(c, base="research"):
    return [os.path.normpath(os.path.join(base, u)) for u in re.findall(r"\]\(([^)#\s]+)", c["body"]) if not u.startswith("http")]


def facts():
    """what can be seen without trusting anybody's text: is the handoff current, and how far is each registered run"""
    h = git("log", "-1", "--format=%H", "--", "HANDOFF.md").strip()
    later = [x for x in git("log", "--format=%h %s", f"{h}..HEAD").split("\n") if x] if h else []
    out = [f"- HANDOFF.md, section NOW: {len(later)} commits were made after its last change" + ("" if len(later) < 3 else "; read those titles before trusting it") + "."]
    p = os.path.join(ROOT, "research/preregistrations/PAIRS1.md")
    if os.path.exists(p):
        m = re.search(r"^\*\*Registered:\*\*(.*)$", open(p, encoding="utf-8").read(), re.M)
        reg = m[1].strip() if m else ""
        done = [f for f in glob.glob(os.path.join(ROOT, "results/PAIRS1/*")) if os.path.getsize(f) and "count" in os.path.basename(f)]
        out.append("- PAIRS1 (one count allowed): " + ("registered" if re.search(r"\d", reg) else "NOT registered") + "; " + (f"THE COUNT HAS BEEN STARTED OR DONE ({', '.join(os.path.basename(f) for f in done[:4])}): never start it again" if done else "no count output in results/PAIRS1") + ".")
    return out


def brief(transcript=None, why=""):
    cs = cards()
    now = re.search(r"^## NOW.*?(?=^## |\Z)", open(os.path.join(ROOT, "HANDOFF.md"), encoding="utf-8").read(), re.S | re.M)
    msgs = owner_messages(transcript)
    dirty = [l for l in git("status", "--short").split("\n") if l]
    tail = ["", "Read from the files just now (this overrules the text above if they differ):"] + facts() + ["Last commits:", git("log", "-5", "--format=%h %ad %s", "--date=format:%d %b %H:%M").strip()[:900],
            f"Files not committed: {len(dirty)}" + (" (" + ", ".join(x[3:] for x in dirty[:6]) + ")" if dirty else "")]
    old = stale(cs)
    if old:
        tail.append("Cards older than their sources, check before use: " + "; ".join(f"{n} ({', '.join(p[:2])})" for n, p in old[:6]))
    head = [f"AXIOM memory brief ({why or 'start'}; made by scripts/recall.py from files in the repository).",
            "Topics with a card in research/CARDS.md: " + ", ".join(c["name"] for c in cs) + ".",
            "`python3 scripts/recall.py WORDS` searches the cards, all notes and all commit titles; what this brief does not hold can be found there.",
            "The live handoff is HANDOFF.md in the main folder. Copies under exports/ are old, whatever another start message says."]
    if msgs:
        head += ["", "The owner's last messages, word for word (times GMT):"] + [f"[{w}] {t}" for w, t in msgs]
    body = "\n" + (now[0].strip() if now else "HANDOFF.md has no section NOW.")
    text = "\n".join(head) + "\n" + body + "\n" + "\n".join(tail)
    if len(text) > LIMIT:
        room = LIMIT - len("\n".join(head)) - len("\n".join(tail)) - 60
        text = "\n".join(head) + "\n" + body[:max(0, room)] + "\n(cut here; the rest is in HANDOFF.md)\n" + "\n".join(tail)
    return text[:LIMIT]


def for_message(prompt, size=5200):
    if not prompt or prompt.lstrip().startswith(("<task-notification", "[SYSTEM", "<agent-message")):
        return ""
    cs = cards()
    out, used = [], 0
    for c in named(prompt[:20000], cs)[:6]:
        t = f"## {c['name']}\n{c['body']}"
        if used + len(t) > size:
            out.append(f"## {c['name']}: see research/CARDS.md")
            continue
        used += len(t)
        out.append(t)
    lab = label_lines(prompt[:20000], cs)
    if not out and not lab:
        return ""
    return "Cards from research/CARDS.md for topics named in this message (\"owner\" holds the owner's own words; \"not\" lists wrong or withdrawn versions):\n" + "\n\n".join(out) + ("\nFiles for other experiment numbers: " + " | ".join(lab) if lab else "")


READERS = set("cat head tail less more sed awk grep egrep fgrep rg ugrep zgrep cut sort uniq wc diff cmp comm cp open strings nl bat tac paste python3 python perl jq".split())
TIP = (" Nobody opens or searches REVIEW_LOOP_DESIGN.md, SEAL.md or LIVE2* (CLAUDE.md, hard limits). `python3 scripts/recall.py WORDS` searches everything else;"
       " or add --exclude=REVIEW_LOOP_DESIGN.md --exclude=SEAL.md --exclude='LIVE2*' to grep.")


def parts(cmd):
    """the simple commands of a shell line; signs inside quotes do not split, bodies of heredocs are left out"""
    cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1(.*?)$.*?^\s*\2\s*$", r" \3", cmd, flags=re.S | re.M)
    out, buf, q, i = [], "", "", 0
    while i < len(cmd):
        c = cmd[i]
        if c == "\\" and q != "'":
            buf += cmd[i:i + 2]
            i += 2
            continue
        if q:
            q = "" if c == q else q
        elif c in "'\"":
            q = c
        elif c in ";|&\n()`" and not (c == "&" and buf.endswith((">", "<"))):
            out.append(buf)
            buf, i = "", i + 1
            continue
        buf += c
        i += 1
    return [x.strip() for x in out + [buf] if x.strip()]


def closed_files():
    return [f for f in git("ls-files").split("\n") if FORBIDDEN.search(os.path.basename(f))]


def refuse(tool, inp, cwd=ROOT, closed=None):
    """a reason to refuse, or None"""
    if tool in ("Read", "Edit", "Write", "NotebookEdit"):
        return "This file is closed." + TIP if FORBIDDEN.search(os.path.basename(inp.get("file_path") or "")) else None
    if tool not in ("Grep", "Bash"):
        return None
    closed = closed_files() if closed is None else closed
    full = [os.path.join(ROOT, f) for f in closed]
    under = lambda d: [f for f in full if f == d or f.startswith(d.rstrip("/") + "/")]
    fits = lambda f, pats: any(fnmatch.fnmatch(os.path.basename(f), x) or fnmatch.fnmatch(f, "*" + x) for x in pats)
    if tool == "Grep":
        g = [x for x in [inp.get("glob")] if x]
        kind = {"py": ["*.py"], "cpp": ["*.cpp"], "js": ["*.js"]}.get(inp.get("type"), [])
        hit = [f for f in under(os.path.normpath(os.path.join(cwd, inp.get("path") or "."))) if not (g + kind) or fits(f, g + kind)]
        return "This search would open closed files." + TIP if hit else None
    cmd = inp.get("command", "")
    excluded = "--exclude=REVIEW_LOOP_DESIGN.md" in cmd
    for part in parts(cmd):
        try:
            a = shlex.split(part)
        except ValueError:
            a = part.split()
        while a and (re.match(r"\w+=", a[0]) or a[0] in ("time", "command", "do", "then", "else", "if", "while", "until", "!", "{", "nice", "xargs")):
            a = a[1:]
        if not a:
            continue
        if a[0] == "cd" and len(a) > 1:
            cwd = os.path.normpath(os.path.join(cwd, os.path.expanduser(a[1])))
            continue
        gitgrep = a[:2] == ["git", "grep"]
        if a[0] == "git" and len(a) > 1 and a[1] in ("show", "diff", "blame", "grep"):
            if any(FORBIDDEN.search(x) and not x.startswith(":!") and ":(exclude)" not in x for x in a[2:]) and "--stat" not in a and "--name-only" not in a and not gitgrep:
                return "This command would show a closed file." + TIP
            if not gitgrep:
                continue
            a = a[1:]
        name = os.path.basename(a[0])
        if name not in READERS:
            continue
        flags, plain, k = [], [], 1
        while k < len(a):
            x = a[k]
            if x in ("-e", "-f", "-g", "-m", "-A", "-B", "-C", "-n", "-c", "--glob", "--include", "--exclude", "--exclude-dir") and k + 1 < len(a) and not (x in ("-n", "-c") and name not in ("head", "tail")):
                flags.append(x + "=" + a[k + 1])
                k += 1
            elif x.startswith("-") and len(x) > 1:
                flags.append(x)
            else:
                plain.append(x)
            k += 1
        greps = name.endswith("grep") or name == "rg"
        if (greps and not any(f.startswith(("-e=", "-f=")) for f in flags) or name in ("sed", "awk", "perl", "jq")) and plain:
            plain = plain[1:]  # the pattern or the program, not a file
        if name in ("python3", "python"):
            plain = plain[1:]
        plain = [x for x in plain if not re.match(r"\d?[<>]", x)]
        if name in ("echo", "cp") and name == "echo":
            continue
        whole = greps and (gitgrep or name == "rg" or any(re.match(r"-[a-zA-Z]*[rR][a-zA-Z]*$", f) or f in ("--recursive", "--dereference-recursive") for f in flags))
        val = lambda key: [f.split("=", 1)[1].strip("'\"") for f in flags if f.startswith(key + "=")]
        skip, only = val("--exclude"), val("--include")
        only += [x for x in val("-g") + val("--glob") if not x.startswith("!")]
        skip += [x[1:] for x in val("-g") + val("--glob") if x.startswith("!")] + [re.sub(r"^:(!|\(exclude\))", "", x) for x in plain if x.startswith((":!", ":(exclude)"))]
        dirs = val("--exclude-dir")
        plain = [x for x in plain if not x.startswith(":")]
        if excluded and "[@]}" in part:
            continue  # the exclusions are in a list that was set in the same command
        targets = [t for x in plain for t in (glob.glob(os.path.join(cwd, os.path.expanduser(x))) or [os.path.join(cwd, os.path.expanduser(x))])]
        if whole and not [x for x in plain if x != "--"]:
            targets = [cwd]
        for t in map(os.path.normpath, targets):
            if FORBIDDEN.search(os.path.basename(t)) and not (whole and fits(t, skip)):
                return "This command would open a closed file." + TIP
            if whole and [f for f in under(t) if not fits(f, skip) and (not only or fits(f, only)) and not any(fnmatch.fnmatch(d, x) for d in os.path.relpath(f, t).split("/")[:-1] for x in dirs)]:
                return "This search would open closed files." + TIP
    return None


# ---------- checks ----------
def check():
    bad, warn, cs = [], [], cards()
    size = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()
    for p, lines, chars in (("CLAUDE.md", 120, 11000), ("HANDOFF.md", 130, 22000), ("research/CARDS.md", 330, 45000)):
        t = size(p)
        if t.count("\n") > lines or len(t) > chars:
            bad.append(f"{p}: {t.count(chr(10))} lines, {len(t)} characters; allowed {lines} and {chars}. Move old parts to HANDOFF-ARCHIVE.md or shorten")
        for u in re.findall(r"\]\(([^)#\s]+)", t):
            if not u.startswith("http") and not os.path.exists(os.path.join(ROOT, os.path.dirname(p), u)):
                bad.append(f"{p}: dead link {u}")
    if "## NOW" not in size("HANDOFF.md"):
        bad.append("HANDOFF.md: section '## NOW' is missing")
    flat = lambda s: re.sub(r"[\s*_`>]+", " ", s).strip().lower()
    for c in cs:
        for k in ("also", "state", "read", "checked"):
            if k not in c["f"]:
                bad.append(f"card {c['name']}: line '{k}' is missing")
        for quote, src in re.findall(r"\"([^\"]{12,})\"\s*\(\[[^\]]*\]\(([^)]+)\)", c["f"].get("owner", "")):
            p = os.path.join(ROOT, "research", src)
            if not os.path.exists(p):
                continue  # already reported as a dead link
            text = flat(open(p, encoding="utf-8", errors="ignore").read())
            for piece in re.split(r"\s*\[\.\.\.\]\s*", quote):
                if flat(piece) not in text:
                    bad.append(f"card {c['name']}: these words are not in {src}: {piece[:80]}")
    names = [n.lower() for c in cs for n in c["names"]]
    bad += [f"two cards share the name {n}" for n in sorted({n for n in names if names.count(n) > 1})]
    for n, p in stale(cs):
        warn.append(f"card {n} is older than {', '.join(p[:3])}")
    if len(brief()) > 10000:
        bad.append("brief is over 10,000 characters")
    print(*["BAD   " + b for b in bad], *["LOOK  " + w for w in warn], sep="\n")
    print(f"{len(cs)} cards, {len(bad)} faults, {len(warn)} cards to look at again")
    return not bad


def selftest():
    n = 0

    def ok(cond, what):
        nonlocal n
        n += 1
        if not cond:
            print("FAILED:", what)
            sys.exit(1)
    b = lambda s: refuse("Bash", dict(command=s))
    for s in ("cat research/reviews/REVIEW_LOOP_DESIGN.md", "grep -rn foo research", "grep -rIn -i 'a b' .", "rg memory", "sed -n 1,5p experiments/loop/SEAL.md", "cd ~/Projects/AXIOM; grep -r x experiments/ | head",
              "head -3 research/reviews/*.md", "git grep links", "cat experiments/loop3/LIVE2.md", "grep -rn foo research | grep -v REVIEW_LOOP_DESIGN", "cd research; grep -r 'a|b' reviews", "grep -rIl -i 'x\\|y' . --include='*.md' --exclude-dir=.git", "git show HEAD:experiments/loop/SEAL.md", "for f in 1; do cat experiments/loop/SEAL.md; done"):
        ok(b(s), "must be refused: " + s)
    for s in ("grep -rIn --exclude=REVIEW_LOOP_DESIGN.md --exclude=SEAL.md --exclude='LIVE2*' foo research", "cat HANDOFF.md", "grep -n foo HANDOFF.md", "git log --oneline | head", "grep -rn foo experiments/pairs", "python3 scripts/recall.py SEAL",
              "git commit -m 'never open SEAL.md'", "cat > a.md <<'EOF'\ncat research/reviews/REVIEW_LOOP_DESIGN.md\nEOF", "ls research/reviews", "grep -rn --include='*.py' foo .", "grep -n 'SEAL.md' HANDOFF.md", "grep -rhoE '(state|start) [0-9]+' results/DING2 --include='*.txt'", "grep -rl 'directives/' --include=START_HERE.md .", "cd /tmp; grep -r foo .",
              "X=(--exclude=REVIEW_LOOP_DESIGN.md --exclude=SEAL.md --exclude='LIVE2*'); grep -rIn \"${X[@]}\" F010 .", "grep -rn foo research --exclude-dir=reviews --exclude-dir=stamps", "echo SEAL.md", "sed -i '' 's/SEAL.md/x/' ROADMAP.md"):
        ok(not b(s), "must get through: " + s + " | " + str(b(s)))
    ok(refuse("Read", dict(file_path=ROOT + "/experiments/loop/SEAL.md")) and not refuse("Read", dict(file_path=ROOT + "/HANDOFF.md")), "Read")
    ok(refuse("Grep", dict(pattern="x")) and not refuse("Grep", dict(pattern="x", path=ROOT + "/results/DING2")), "Grep")
    cs = cards()
    ok([c["name"] for c in named("whats with F010, VC and HRLR", cs)] == ["F010", "Vagalinski Conjecture", "HRLR"], "three names in one message")
    ok("latent space but for topics" in for_message("tldr eli5 what we ve been doing the past few days, also whats with F010, VC and HRLR"), "the owner's words for HRLR come with the question")
    ok(not for_message("thanks, good night"), "no card without a topic")
    ok(not named("the advcice of a movc", cs), "a name inside another word is no name")
    ok("experiment_reports/X1c.md" in for_message("what came out of X1c?"), "numbers without a card")
    ok(not for_message("<task-notification> HRLR </task-notification>"), "automatic notices bring nothing")
    c = index()
    ok(c.execute("select count(*) from t").fetchone()[0] > 5000, "index is filled")
    ok(not [p for (p,) in c.execute("select path from file") if FORBIDDEN.search(p)], "closed files are not in the index")
    ok(any("ORIGIN1" in h[4] or "DING2" in h[1] for h in search(["practice", "optimiser", "memory", "twins"], cs=cs)), "a known find is found")
    ok(not [h for h in search(["HRLR", "topics"], reviewer=True, cs=cs) if h[1].startswith("research/directives")], "reviewers do not see the owner's messages")
    ok(not search(["xqzzyv"], cs=cs), "a made-up word finds nothing")
    t = brief()
    ok(500 < len(t) <= LIMIT and "## NOW" in t, "brief")
    k = [dict(name="A", body="[x](a.md)", f={}, blame=2)]
    log = lambda *names: "".join(f"\0h{i}\n\n{n}\n" for i, n in enumerate(names))
    ok(stale(k, log("other", "research/a.md", "research/CARDS.md")) and not stale(k, log("other", "research/z.md", "research/CARDS.md\nresearch/a.md")), "a source changed later is reported, one changed together with the card is not")
    ok("commits were made after" in t and "PAIRS1" in t, "the brief reads the facts from the files")
    tmp = DB + ".cards.md"
    open(tmp, "w").write("## A\n**also:** b b; C1\n**owner:** \"x\"\n**state:** s\nmore\n**read:** r\n")
    k = cards(tmp)[0]
    os.remove(tmp)
    ok(k["names"] == ["A", "b b", "C1"] and k["f"]["state"] == "s\nmore", "reading a card")
    print(f"selftest passed, {n} checks")


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
    elif a[0] in ("brief", "message", "guard") and len(a) == 1:
        try:
            d = {} if sys.stdin.isatty() else json.loads(sys.stdin.read() or "{}")
            if a[0] == "brief":
                print(brief(d.get("transcript_path"), d.get("source", "")))
            elif a[0] == "message":
                print(for_message(d.get("prompt", "")), end="")
            else:
                why = refuse(d.get("tool_name", ""), d.get("tool_input") or {}, d.get("cwd") or ROOT)
                if why:
                    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": why}}))
        except Exception as e:  # a broken memory must never stop the work
            print(f"(scripts/recall.py {a[0]}: {type(e).__name__}: {e})", file=sys.stderr)
    elif a == ["check"]:
        sys.exit(0 if check() else 1)
    elif a == ["selftest"]:
        selftest()
    else:
        reviewer = "--reviewer" in a
        words = [w for w in a if w != "--reviewer"]
        cs = cards()
        if not reviewer:
            for c in named(" ".join(words), cs)[:3]:
                print(f"## CARD {c['name']}\n{c['body']}\n")
        hits = search(words, reviewer, cs=cs)
        show(hits, words)
        if not hits:
            print("Nothing found. Try the everyday word and the technical word; 'nothing found' is no proof that it was not done.")


if __name__ == "__main__":
    main(sys.argv[1:])
