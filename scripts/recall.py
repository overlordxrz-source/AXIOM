#!/usr/bin/env python3
"""The project's memory. Everything stays on this Mac; nothing here needs a network or a model.

  recall.py WORDS...            what do we know about this? the best places in all notes and commit titles
  recall.py --reviewer WORDS... the same for an independent reviewer: without the owner's messages and the ideas ledger
  recall.py papers "idea" ["second idea"]    project records plus local scientific leads, opt-in only
  recall.py before "what I am about to do, in a sentence" ["the same in other words"]
                                RUN THIS BEFORE RECOMMENDING OR STARTING ANYTHING: closed lines, nearest work, work linked to it, open questions it touches
  recall.py all                 writes everything in one line each to scratch/ALL.txt (about 25,000 tokens): READ IT once per session before new work,
                                a reader sees what a search misses (36 of 36 against 15 of 36)
  recall.py known               the same list in short lines (about 17,000 tokens), for a Claude that cannot open this folder, such as the project chat
  recall.py links NAME          what this result rests on and what was built on it later
  recall.py open                open questions: which are ready, which wait and for what, which are blocked
  recall.py unlocks NAME        which open questions needed this result
  recall.py tried WORDS...      which experiments came nearest to this? one line each: tried, outcome, what was supplied, file
  recall.py brief               text for the start of a session and after every compression of the memory (hook)
  recall.py guard               refuses commands that would open the files nobody may open (hook)
  recall.py check               are map and handoff short, linked and up to date?
  recall.py precommit           (git hook, .git/hooks/pre-commit) check, and no new registration that does not name the nearest thing already tried
  recall.py selftest            controls for all of it

Never opened or indexed: see FORBIDDEN. Any internal error in a hook lets the work go on.
Topic cards were tried and dropped on 25 December 2026: results/MEMORY_EXAM/READING.md.
"""
import fnmatch, glob, json, os, re, shlex, sqlite3, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = re.compile(r"(?i:REVIEW_LOOP_DESIGN\.md|(?<![\w-])SEAL\.md|(?<![\w-])LIVE2[\w.-]*\.md)|(?<![\w-])LIVE2[\w.-]*")  # Windows opens a name in small letters too
SKIP = re.compile(r"^(exports|scratch|\.venv)/|/route1_review/")
DB = os.path.join(ROOT, "scratch", "recall.db")
LIMIT = 9500  # a hook may hand over 10,000 characters


def git(*a):
    return subprocess.run(["git", "-C", ROOT, "-c", "core.quotepath=off", *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def allowed(path):
    return not FORBIDDEN.search(path) and not SKIP.search(path)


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


def search(words, reviewer=False, most=10):
    c = index()
    ws = [w for w in re.findall(r"[\w']+", " ".join(words).lower()) if w not in STOP]
    q = lambda op, w: f" {op} ".join('"' + x.replace('"', "") + '"' for x in w)
    if not ws:
        return []
    found, seen = [], set()
    plans = [q("AND", ws), q("OR", ws)]
    for step, query in enumerate(plans):
        for body, head, path, line, r in c.execute("select body, head, path, line, bm25(t, 1.0, 2.0, 1.5) from t where t match ? order by 5 limit 150", (query,)):
            if (path, line) in seen or reviewer and (path.startswith("research/directives") or path == "IDEAS-LEDGER.md"):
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
def owner_messages(transcript, most=4):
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
    return out[-most:]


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


QUESTIONS = ("**HRLR**", "**VC**", "**Learning to discover**", "**Before the Ding**")


def shorten(msgs, room=2300):
    """the newest message gets most of the room; a long one keeps its start and its end, because orders often stand at the end"""
    out = []
    for n, (w, t) in enumerate(reversed(msgs)):
        size = room * 2 // 3 if n == 0 else max(60, room // 2 - 60)
        if len(t) > size:
            t = t[:size // 3] + f" … ({len(t):,} characters; all of it in research/directives) … " + t[-(size - size // 3):]
        room = max(0, room - len(t))
        out.append((w, t))
    return out[::-1]


def brief(transcript=None, why="", msgs=None):
    hand = open(os.path.join(ROOT, "HANDOFF.md"), encoding="utf-8").read()
    now = re.search(r"^## NOW.*?(?=^## |\Z)", hand, re.S | re.M)
    tried = re.search(r"^## TRIED.*?(?=^## |\Z)", hand, re.S | re.M)
    msgs = owner_messages(transcript) if msgs is None else msgs
    dirty = [l for l in git("status", "--short").split("\n") if l]
    tail = ["", "Read from the files just now (this overrules the text above if they differ):"] + facts() + ["Last commits:", "\n".join(l[:105] for l in git("log", "-4", "--format=%h %ad %s", "--date=format:%d %b %H:%M").strip().split("\n")),
            f"Files not committed: {len(dirty)}" + (" (" + ", ".join(x[3:] for x in dirty[:6]) + ")" if dirty else "")]
    head = [f"AXIOM memory brief ({why or 'start'}; made by scripts/recall.py from files in the repository).",
            "Before you recommend or start anything, or when stuck: `python3 scripts/recall.py before \"it in a sentence\"`; then `links NAME`, `open`. `recall.py WORDS` searches all. The owner's own words are in research/directives/: when the owner names a topic, read them there before explaining it.",
            "The live handoff is HANDOFF.md in the main folder. Copies under exports/ are old, whatever another start message says."]
    body = "\n" + (tried[0].strip() + "\n\n" if tried else "") + (now[0].strip() if now else "HANDOFF.md has no section NOW.")
    if msgs:  # the handoff is never cut; the messages get what is left, at least 1,000 characters
        left = LIMIT - len(body) - sum(len(x) + 1 for x in head + tail) - 300
        head += ["", "The owner's last messages, word for word (times GMT):"] + [f"[{w}] {t}" for w, t in shorten(msgs, max(1000, min(2300, left)))]
    text = "\n".join(head) + "\n" + body + "\n" + "\n".join(tail)
    if len(text) > LIMIT:
        room = LIMIT - len("\n".join(head)) - len("\n".join(tail)) - 60
        text = "\n".join(head) + "\n" + body[:max(0, room)] + "\n(cut here; the rest is in HANDOFF.md)\n" + "\n".join(tail)
    return text[:LIMIT]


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
    here = [f for f in git("ls-files").split("\n") if FORBIDDEN.search(os.path.basename(f))]
    return here or ["research/reviews/REVIEW_LOOP_DESIGN.md", "experiments/loop/SEAL.md", "experiments/loop3/LIVE2.md"]  # copies from GitHub come without them; the rule stays


def shell_refuse(cmd, cwd, closed):
    """PowerShell: coarser than for bash; a statement that reads and names a closed file, or walks through a folder holding one, is refused. No wall against somebody who wants to get round it"""
    full = [os.path.normpath(os.path.join(ROOT, f)).lower() for f in closed]
    reads = r"(?i)(?<![\w-])(get-content|gc|cat|type|tail|head|select-string|sls|findstr|more|copy-item|cp|copy|import-csv|readalltext|readalllines|opentext|streamreader|grep|rg|format-hex|git\s+(--\S+\s+)*(show|diff|grep|blame))(?![\w-])"
    for part in re.split(r"[;\n]|&&", cmd):
        if m := re.match(r"\s*(?:cd|set-location|sl)\s+['\"]?([^'\"]+)", part, re.I):
            cwd = os.path.join(cwd, m[1].strip())
            continue
        if not re.search(reads, part) or re.match(r"\s*(git\s+(\S+\s+)*commit|python3?\s+\S*recall\.py)\b", part):
            continue
        if all(n in part for n in ("REVIEW_LOOP_DESIGN", "SEAL", "LIVE2")) and re.search(r"(?i)exclude|notmatch|notlike|:!", part):
            continue
        fil = [x.lower() for x in re.findall(r"(?i)-(?:filter|include)\s+['\"]?([^\s'\"|;]+)", part)]
        bare = re.sub(r"(?i)-(pattern|filter|include|exclude|notmatch|notlike|ne)\s+(@\()?('[^']*'|\"[^\"]*\"|[^\s|;)]+)(\s*,\s*('[^']*'|\"[^\"]*\"|[^\s|;)]+))*", " ", part)
        words = [w for w in re.findall(r"[^\s'\"(),|]+", bare) if not w.startswith("-")]
        if any(FORBIDDEN.search(re.split(r"[\\/:]", w)[-1]) for w in words):
            return "This command would open a closed file." + TIP
        git_ = re.match(r"\s*git\s", part)
        deep = re.search(r"(?i)\s-r(ecurse)?\b|\s/s\b|(?<![\w-])rg\s", part) or git_
        if git_ and (re.search(r"--(stat|name-only|name-status|numstat)", part) or not re.search(r"\bgrep\b", part)):
            continue
        lists = deep or re.search(r"(?i)(?<![\w-])(get-childitem|gci|ls|dir|join-path)(?![\w-])", part)
        places = [os.path.normpath(os.path.join(cwd, w)).lower() for w in words if re.search(r"[*?]", w) or lists and os.path.isdir(os.path.join(cwd, w))]
        if lists and not places:
            places = [os.path.normpath(cwd).lower()]
        for f in full:
            if fil and not any(fnmatch.fnmatch(os.path.basename(f), x) for x in fil):
                continue
            for d in places:
                wild = re.search(r"[*?]", d)
                one = fnmatch.fnmatch(f, d) and f.count(os.sep) == d.count(os.sep) if wild else os.path.dirname(f) == d
                if one or deep and f.startswith(re.split(r"[*?]", d)[0].rstrip(os.sep) + os.sep) and (not wild or fnmatch.fnmatch(os.path.basename(f), os.path.basename(d))):
                    return "This search would open closed files." + TIP
    return None


def refuse(tool, inp, cwd=ROOT, closed=None):
    """a reason to refuse, or None"""
    if tool in ("Read", "Edit", "Write", "NotebookEdit"):
        return "This file is closed." + TIP if FORBIDDEN.search(os.path.basename(inp.get("file_path") or "")) else None
    if tool == "PowerShell":
        return shell_refuse(inp.get("command", ""), cwd, closed_files() if closed is None else closed)
    if tool not in ("Grep", "Bash"):
        return None
    closed = closed_files() if closed is None else closed
    full = [os.path.normpath(os.path.join(ROOT, f)) for f in closed]
    under = lambda d: [f for f in full if f == d or f.startswith(d.rstrip(os.sep) + os.sep)]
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
        if not whole and any(fnmatch.fnmatch(f, os.path.normpath(os.path.join(cwd, os.path.expanduser(x)))) for f in full for x in plain):
            return "This command would open a closed file." + TIP      # also when a package leaves the closed files out
        for t in map(os.path.normpath, targets):
            if FORBIDDEN.search(os.path.basename(t)) and not (whole and fits(t, skip)):
                return "This command would open a closed file." + TIP
            if whole and [f for f in under(t) if not fits(f, skip) and (not only or fits(f, only)) and not any(fnmatch.fnmatch(d, x) for d in os.path.relpath(f, t).split(os.sep)[:-1] for x in dirs)]:
                return "This search would open closed files." + TIP
    return None


# ---------- checks ----------
def check():
    bad = []
    size = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()
    for p, lines, chars in (("CLAUDE.md", 120, 11000), ("HANDOFF.md", 130, 22000)):
        t = size(p)
        if t.count("\n") > lines or len(t) > chars:
            bad.append(f"{p}: {t.count(chr(10))} lines, {len(t)} characters; allowed {lines} and {chars}. Move old parts to HANDOFF-ARCHIVE.md or shorten")
        for u in re.findall(r"\]\(([^)#\s]+)", t):
            if not u.startswith("http") and not os.path.exists(os.path.join(ROOT, os.path.dirname(p), u)):
                bad.append(f"{p}: dead link {u}")
    if "## NOW" not in size("HANDOFF.md"):
        bad.append("HANDOFF.md: section '## NOW' is missing")
    full = brief(msgs=[("2026-01-01T00:00", "x" * 5000)] * 4)
    if len(full) > 10000:
        bad.append("brief is over 10,000 characters")
    if "(cut here; the rest" in full:
        bad.append("the brief is cut off: shorten TRIED or NOW in HANDOFF.md, or the next session will not see the end of it")
    bad += map_faults()
    bad += [f"brief: the question {q} is missing" for q in QUESTIONS if q not in full]
    print(*["BAD   " + b for b in bad], f"map and handoff: {len(bad)} faults", sep="\n")
    return not bad


LIST = "research/EXPERIMENTS.jsonl"


def experiments():
    with open(os.path.join(ROOT, LIST), encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def tried(words, most=8):
    """nearest experiments: rare words count more than common ones"""
    import collections, math
    stem = lambda t: {re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"[a-z0-9-]{3,}", t.lower())}
    rows = [(d, stem(" ".join([d["id"], *d["also"], d["question"], d["tried"], d["outcome"], d["supplied"], d.get("ran", "")]))) for d in experiments()]
    seen = collections.Counter(w for _, b in rows for w in b)
    want = stem(" ".join(words))
    score = lambda b: sum(math.log(1 + len(rows) / seen[w]) for w in want & b)
    return [d for d, b in sorted(rows, key=lambda x: -score(x[1])) if score(b) > 0][:most]


def note(path):
    p = os.path.join(ROOT, path)
    return open(p, encoding="utf-8", errors="ignore").read() if allowed(path) and os.path.isfile(p) else ""


def the_map():
    p = os.path.join(ROOT, connect.MAP)
    lines = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []
    return [e for e in lines if e["kind"] == "closed"], [e for e in lines if e["kind"] == "open"]


def all_closed():
    """closed lines of the map, and every experiment whose own status says so"""
    lines, _ = the_map()
    have = {e["name"] for e in lines}
    return lines + [dict(name=d["id"], what=d["tried"], why=d["outcome"], by="its own rule or note", reopen="read the note", file=d["file"]) for d in experiments() if d["status"] in connect.DEAD and d["id"] not in have]


def one(d, width=230):
    cut = lambda t: t if len(t) <= width else t[:width] + "…"
    return f"{d['id']} [{d['question']}, {d['status']}{', reviewed' if d['reviewed'] else ''}] {cut(d['tried'])}\n    ran: {d.get('ran', 'not said')}\n    came out: {cut(d['outcome'])}   {d['file']}"


def before(sentences, most=12):
    q = " ".join(sentences)
    w = connect.Work(experiments(), note, STOP)
    print("CLOSED OR STOPPED, nearest first. If one of these is your idea in other words, do not start; only the owner reopens, and what a safety filter stopped stays closed.")
    lines, opened = the_map()
    kept = connect.nearest_lines(lines, q, 2)
    for e in kept + [e for e in connect.nearest_lines(all_closed(), q, 5) if e not in kept][:3]:
        print(f"  {e['name']}: {e['what'][:200]}\n    why: {e['why'][:260]}\n    closed by: {e['by']}; reopen: {e['reopen']}   {e['file']}")
    print("  The other closed lines, by name: " + "; ".join(e["name"] + " (" + e["what"][:70] + ")" for e in lines if e not in kept))
    top = w.nearest(q)[:most]
    works = [i for i in top if w.rows[i]["status"] in connect.WORKS]
    print("\nALREADY THERE, something you may be able to use (results that hold at least in part):")
    print(*["  " + one(w.rows[i]) for i in works], sep="\n")
    print("\nTRIED NEARBY, did not work or not settled:")
    print(*["  " + one(w.rows[i]) for i in top if i not in works], sep="\n")
    print("\nOPEN QUESTIONS this may touch:")
    for e in connect.nearest_lines(opened, q, 3):
        print(f"  {e['name']}: {e['what']}\n    {connect.state(e, w.rows, {c['name'] for c in lines})}")
    print("\nTHIS SEARCH MISSES REWORDED WORK, and showing nothing proves nothing. Before a new piece of work read `recall.py all` once in this session. Then write down the nearest thing and what is different now.")
    print("BEFORE YOU ASK THE OWNER FOR A RUN OR REPORT ONE: say first, in plain words, which earlier work it overlaps with, who ran that and how often, which part is a repeat and which is new. The same sentence is the line 'Overlap:' of the registration.")


WHOLE = os.path.join("scratch", "ALL.txt")


def whole():
    """everything in one file, short enough to be read; two readers recognised 36 of 36 reworded ideas from it, the search 15 (results/CONTEXT1)"""
    lines, opened = the_map()
    rows = {d["id"]: d for d in experiments()}
    out = ["CLOSED LINES"] + [f"{e['name']}: {e['what']} WHY CLOSED: {e['why']} REOPEN: {e['reopen']}" for e in lines]
    out += ["", "OPEN QUESTIONS"] + [f"{e['name']}: {e['what']} {connect.state(e, rows, {c['name'] for c in lines})}" + "".join(f" BEARS ON IT: {f['id']}, {f['how']}" for f in e.get("found", [])) for e in opened]
    out += ["", "EVERYTHING TRIED"] + [f"{d['id']} [{d['question']}, {d['status']}] {d['tried']} RAN: {d.get('ran', 'not said')}. CAME OUT: {d['outcome']}" for d in rows.values()]
    text = "\n".join(out) + "\n"
    with open(os.path.join(ROOT, WHOLE), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"Written: {os.path.join(ROOT, WHOLE)} ({len(text) // 4000},000 tokens or so, {len(rows)} experiments).\nNow READ THAT FILE COMPLETELY, in parts if the reader cuts it. A grep over it is a search again and misses reworded work.")


def known(wide=140):
    """everything in one short line each, for a Claude that cannot open this folder (results/WORDS1: with this alone it knew 8 of 8 old ideas and both new ones)"""
    lines, _ = the_map()
    cut = lambda t, n: t if len(t := " ".join(t.split())) <= n else t[:n].rsplit(" ", 1)[0] + "…"

    def ran(t):
        m = re.search(r"(Haiku|Sonnet|Opus)\D{0,3}(\d[\d,]*)?", t or "")
        return f" [{m[1]}{' ' + m[2] if m[2] else ''}]" if m else ""
    out = ["AXIOM, EVERYTHING ALREADY DONE OR CLOSED, one line each. Made by scripts/recall.py known from commit " + git("log", "-1", "--format=%h of %ad", "--date=format:%d %b %Y %H:%M").strip() + ".",
           "Hold every idea, question and wish of the owner against this list BEFORE you answer or ask for a run, also when it comes in everyday words and names nothing. If it stands here in other words, open with that: what was done, what came out, what would be new. If it does not stand here, say that the list does not have it. Lines are shortened: have the note read before you rely on one. Brackets: Claude model and number of runs.",
           "Not in the list: work on the owner's Mac after 30 December 2026, 22:16, and chats in other accounts.", "", "CLOSED, only the owner reopens; what a safety filter stopped is not asked again:"]
    out += [f"{e['name']}: {cut(e['what'], wide)} > {cut(e['why'], wide)}" for e in lines]
    last = None
    for d in sorted(experiments(), key=lambda d: d["question"]):
        if d["question"] != last:
            last = d["question"]
            out += ["", f"{last}:"]
        out.append(f"{d['id']} ({d['status']}{'' if d['reviewed'] else ', not reviewed'}){ran(d.get('ran'))} {cut(d['tried'], wide)} > {cut(d['outcome'], int(wide * .85))}")
    return "\n".join(out) + "\n"


def not_read():
    p = os.path.join(ROOT, WHOLE)
    return not os.path.exists(p) or time.time() - os.path.getmtime(p) > 12 * 3600


def links(name):
    w = connect.Work(experiments(), note, STOP)
    i = w.name.get(name.upper())
    if not i:
        sys.exit(f"{name} is not in {LIST}")
    print(one(w.rows[i], 600))
    print("\nIts notes name:")
    print(*["  " + one(w.rows[j], 120) for j in sorted(w.says[i])] or ["  nothing in the list"], sep="\n")
    print("\nNamed by (built on it, corrected it or compared with it):")
    print(*["  " + one(w.rows[j], 120) for j in sorted(k for k in w.rows if i in w.says[k])] or ["  nothing yet"], sep="\n")
    unlocks(i)


def open_questions():
    rows = {d["id"]: d for d in experiments()}
    lines, opened = the_map()
    shut = {c["name"] for c in lines}
    for word in ("READY", "WAITS", "BLOCKED"):
        for e in opened:
            s = connect.state(e, rows, shut)
            if s.startswith(word):
                print(f"{e['name']} [{e['question']}] {s}\n    {e['what']}\n    would give: {e['gives']}   {e['file']}")
                for f in e.get("found", []):
                    print(f"    BEARS ON IT, {f['id']}: {f['how']}   {f['file']}")


def unlocks(name):
    rows = {d["id"]: d for d in experiments()}
    lines, opened = the_map()
    hit = [e for e in opened if name in e["needs"] or "done:" + name in e["needs"]]
    if hit:
        print(f"\nOpen questions that needed {name}:")
    for e in hit:
        print(f"  {e['name']}: {e['what']}\n    now: {connect.state(e, rows, {c['name'] for c in lines})}")
    return hit


def map_faults():
    bad, seen = [], set()
    ids = {d["id"] for d in experiments()}
    lines, opened = the_map()
    for e in lines + opened:
        if e["name"] in seen:
            bad.append(f"{connect.MAP}: {e['name']} stands there twice")
        seen.add(e["name"])
        if " ".join(e["quote"].split()) not in " ".join(note(e["file"]).split()):
            bad.append(f"{connect.MAP}: {e['name']}: the quote is not in {e['file']} any more; has it been answered or changed? Then correct the line")
        for f in e.get("found", []):
            if f["id"] not in ids or " ".join(f["quote"].split()) not in " ".join(note(f["file"]).split()):
                bad.append(f"{connect.MAP}: {e['name']}: what is said about {f['id']} has no such experiment or quote in {f['file']}")
        for n in e.get("needs", []):
            if n.removeprefix("done:") not in ids and " " not in n and n not in {c["name"] for c in lines}:
                bad.append(f"{connect.MAP}: {e['name']} needs {n}, which nobody knows")
    return bad


def unnamed(text, own=()):
    """what the search finds for a new piece of work and its text does not mention: the two nearest closed lines of the map and the four nearest experiments"""
    own = {n.lower() for n in own}
    w = connect.Work([d for d in experiments() if d["id"].lower() not in own], note, STOP)
    q = " ".join([l for l in text.split("\n") if l.strip() and not re.search(r"Nearest tried|Also near", l, re.I)][:4])[:900]
    need = [e["name"] for e in connect.nearest_lines([e for e in the_map()[0] if e["name"].lower() not in own], q, 2)] + w.nearest(q)[:4]
    rest = "\n".join(l for l in text.split("\n") if not re.match(r"\W*Also near:", l, re.I))  # a bare name on that line does not count, it needs a reason
    return [n for n in dict.fromkeys(need) if not connect.mentions(rest, n) and n not in connect.reasons(text)]


def new_work():
    """registrations added by this commit, and folders under experiments/ that did not exist before it"""
    added = [f for f in git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=A").split("\n") if f]
    regs = [f for f in added if re.match(r"research/preregistrations/.+\.md$", f)]
    names = {os.path.basename(f)[:-3].lower() for f in regs}
    old = {l.lower() for l in git("ls-tree", "--name-only", "HEAD", "experiments/").split("\n")}
    fresh = {m[1] for f in added for m in [re.match(r"experiments/([^/]+)/", f)] if m and "experiments/" + m[1].lower() not in old}
    have = {os.path.basename(f)[:-3].lower() for f in git("ls-files", "research/preregistrations").split("\n")}
    return regs, sorted(d for d in fresh if d.lower() not in names | have)


def listed(new=()):
    """faults of the list of experiments: dead files, quotes that are not in their file, registrations without a line"""
    bad, have = [], set()
    for d in experiments():
        have |= {d["id"], *d["also"]}
        p = os.path.join(ROOT, d["file"])
        if not os.path.isfile(p):
            bad.append(f"{LIST}: {d['id']}: no file {d['file']}")
        elif d.get("quote") and d["quote"] not in open(p, encoding="utf-8").read():
            bad.append(f"{LIST}: {d['id']}: the quoted result is no longer in {d['file']}; has it been corrected? Then correct the line")
    return bad + unran(experiments()) + [f"{LIST}: {f} has no line" for f in new if os.path.basename(f)[:-3] not in have]


def unsaid(rows, before_now, opened):
    """finished work of this commit whose line does not say which open questions it bears on; asked while it is fresh, so that nobody has to remember it later"""
    names, bad = {e["name"] for e in opened}, []
    for d in rows:
        if before_now.get(d["id"]) in ((d["status"], d.get("outcome")), d["status"]) or d["status"] in ("not run", "open"):
            continue
        h = d.get("helps")
        said = lambda t: isinstance(t, str) and len(set(re.findall(r"\w{2,}", t.lower()))) > 2  # at least three different words
        if isinstance(h, str) and h.lower().startswith("none:") and said(h[5:]) or isinstance(h, dict) and h and all(k in names and said(v) for k, v in h.items()):
            continue
        bad.append(f'{LIST}: {d["id"]} is finished: does it answer, open or rule out one of the open questions? Add "helps": {{"NAME": "how"}} or "helps": "none: why". The open questions:')
    return bad + ([f"    {e['name']}: {e['what']}" for e in opened] if bad else [])


def unran(rows):
    """lines that do not say who did the work and about how often (1 January 2027: the owner remembered hundreds of Haiku runs, and half of their lines did not say Haiku)"""
    return [f'{LIST}: {d["id"]} does not say who ran it and about how often. Add "ran": "Claude Haiku, 32 tries" or "programs only, no model run"' for d in rows
            if len(re.findall(r"\w+", d.get("ran") or "")) < 2 or re.search(r"haiku|sonnet|opus|claude", d["ran"], re.I) and not re.search(r"\d|not counted|no new", d["ran"])]


def overlap(text):
    """the line that says to the owner, in plain words, what is a repeat of earlier work and what is new; '' if it is missing or says only one of the two"""
    m = re.search(r"^\W*Overlap:(.*)$", text, re.M | re.I)
    t = re.sub(r"[*_]", "", m[1]).strip() if m else ""
    return t if len(t.split()) >= 8 and re.search(r"\brepeat", t, re.I) and re.search(r"\bnew\b", t, re.I) else ""


def nameless(text):
    """a registration must say what was already tried nearby and link to it, or say that nothing was found and with which words it searched"""
    m = re.search(r"^\W*Nearest tried:(.*)$", text, re.M | re.I)
    return not (m and (re.search(r"\]\([^)]+\)", m[1]) or re.search(r"searched for .{10,}", m[1], re.I)))


def precommit():
    new = [f for f in git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=A").split("\n") if re.match(r"research/preregistrations/.+\.md$", f)]
    bad = [f for f in new if nameless(git("show", ":" + f))]
    regs, folders = new_work()
    more = []
    if (regs or folders) and not_read():
        more.append("new work, but the whole list was not made ready to read in the last 12 hours: run scripts/recall.py all, read the file, then commit")
    for d in folders:
        text = git("show", f":experiments/{d}/NOTE.md")
        if nameless(text):
            more.append(f"experiments/{d}/ is new work without a registration: it needs a NOTE.md that says what it asks and has a line 'Nearest tried: ...'. Run scripts/recall.py before \"...\" first")
        elif miss := unnamed(text, (d,)):
            more.append(f"experiments/{d}/NOTE.md does not mention {', '.join(miss)}, which the search finds nearest. Look at them and add 'Also near: NAME (why it does or does not matter); NAME (why)'")
    for f, text in [(f"experiments/{d}/NOTE.md", git("show", f":experiments/{d}/NOTE.md")) for d in folders] + [(f, git("show", ":" + f)) for f in regs]:
        if say := overlap(text):
            print(f"TELL THE OWNER in every message that asks for or reports this run ({f}): {say}")
        else:
            more.append(f"{f} needs a line for the owner in plain words: 'Overlap: repeats WHAT of NAME (who ran it, how often); new: WHAT' or 'Overlap: repeats nothing found; new: WHAT'. The same sentence goes into every message that asks for or reports the run")
    for f in regs:
        if f not in bad and (miss := unnamed(git("show", ":" + f), (os.path.basename(f)[:-3],))):
            more.append(f"{f} does not mention {', '.join(miss)}, which the search finds nearest. Look at them and add 'Also near: NAME (why it does or does not matter)'")
    print(*["BAD   " + b for b in more], sep="\n", end="\n" if more else "")
    before_now = {json.loads(l)["id"]: json.loads(l)["status"] for l in git("show", "HEAD:" + LIST).split("\n") if l.strip()}
    for d in experiments():
        if before_now.get(d["id"]) != d["status"]:
            unlocks(d["id"])
    more += (late := unsaid(experiments(), {json.loads(l)["id"]: (json.loads(l)["status"], json.loads(l)["outcome"]) for l in git("show", "HEAD:" + LIST).split("\n") if l.strip()}, the_map()[1]))
    print(*["BAD   " + b for b in late], sep="\n", end="\n" if late else "")
    for f in bad:
        print(f"BAD   {f}: needs a line 'Nearest tried: [name](link), different now: ...' (or 'Nearest tried: nothing found, searched for WORDS, WORDS'). First HANDOFF.md, section TRIED, then scripts/recall.py")
    lines = listed(new)
    print(*["BAD   " + b for b in lines], sep="\n", end="\n" if lines else "")
    return check() and not bad and not lines and not more


def selftest():
    n = 0

    def ok(cond, what):
        nonlocal n
        n += 1
        if not cond:
            print("FAILED:", what)
            sys.exit(1)
    b = lambda s: refuse("Bash", dict(command=s))
    for s in ("cat research/reviews/REVIEW_LOOP_DESIGN.md", "grep -rn foo research", "grep -rIn -i 'a b' .", "rg memory", "sed -n 1,5p experiments/loop/SEAL.md", "cd '" + ROOT.replace(os.sep, "/") + "'; grep -r x experiments/ | head",
              "head -3 research/reviews/*.md", "git grep links", "cat experiments/loop3/LIVE2.md", "grep -rn foo research | grep -v REVIEW_LOOP_DESIGN", "cd research; grep -r 'a|b' reviews", "grep -rIl -i 'x\\|y' . --include='*.md' --exclude-dir=.git", "git show HEAD:experiments/loop/SEAL.md", "for f in 1; do cat experiments/loop/SEAL.md; done"):
        ok(b(s), "must be refused: " + s)
    for s in ("grep -rIn --exclude=REVIEW_LOOP_DESIGN.md --exclude=SEAL.md --exclude='LIVE2*' foo research", "cat HANDOFF.md", "grep -n foo HANDOFF.md", "git log --oneline | head", "grep -rn foo experiments/pairs", "python3 scripts/recall.py SEAL",
              "git commit -m 'never open SEAL.md'", "cat > a.md <<'EOF'\ncat research/reviews/REVIEW_LOOP_DESIGN.md\nEOF", "ls research/reviews", "grep -rn --include='*.py' foo .", "grep -n 'SEAL.md' HANDOFF.md", "grep -rhoE '(state|start) [0-9]+' results/DING2 --include='*.txt'", "grep -rl 'directives/' --include=START_HERE.md .", "cd /tmp; grep -r foo .",
              "X=(--exclude=REVIEW_LOOP_DESIGN.md --exclude=SEAL.md --exclude='LIVE2*'); grep -rIn \"${X[@]}\" F010 .", "grep -rn foo research --exclude-dir=reviews --exclude-dir=stamps", "echo SEAL.md", "sed -i '' 's/SEAL.md/x/' ROADMAP.md"):
        ok(not b(s), "must get through: " + s + " | " + str(b(s)))
    w = lambda s: refuse("PowerShell", dict(command=s))
    for s in ("Get-Content experiments/loop/SEAL.md", "gc 'experiments\\loop\\SEAL.md'", "Get-ChildItem -Recurse | Select-String foo", "Select-String -Path research/reviews/*.md -Pattern x", "gci research -Recurse -Filter *.md | sls x", "gc experiments/loop/seal.md", "gc experiments/loop/SEA?.md", "git show HEAD:experiments/loop/SEAL.md", "tail experiments/loop/SEAL.md", "gci experiments/loop | gc", "rg foo research", "git grep foo"):
        ok(w(s), "PowerShell must be refused: " + s)
    for s in ("Get-Content HANDOFF.md", "Get-ChildItem -Recurse research", "Get-Process", "python scripts/recall.py open", "Select-String x HANDOFF.md", "gci research -Recurse -Exclude 'REVIEW_LOOP_DESIGN.md','SEAL.md','LIVE2*' | sls x", "python scripts/recall.py before \"what SEAL.md and more\"", "git commit -m \"never open SEAL.md, no more\"", "Get-ChildItem -Recurse scripts | Select-String x", "gci -Recurse -Filter *.py | sls x", "Select-String -Pattern 'SEAL.md' HANDOFF.md", "git diff --stat"):
        ok(not w(s), "PowerShell must get through: " + s + " | " + str(w(s)))
    ok(refuse("Read", dict(file_path=ROOT + "/experiments/loop/SEAL.md")) and not refuse("Read", dict(file_path=ROOT + "/HANDOFF.md")), "Read")
    ok(refuse("Grep", dict(pattern="x")) and not refuse("Grep", dict(pattern="x", path=ROOT + "/results/DING2")), "Grep")
    c = index()
    ok(c.execute("select count(*) from t").fetchone()[0] > 5000, "index is filled")
    ok(not [p for (p,) in c.execute("select path from file") if FORBIDDEN.search(p)], "closed files are not in the index")
    ok(any("ORIGIN1" in h[4] or "DING2" in h[1] for h in search(["practice", "optimiser", "memory", "twins"])), "a known find is found")
    ok(not [h for h in search(["HRLR", "topics"], reviewer=True) if h[1].startswith("research/directives")], "reviewers do not see the owner's messages")
    ok(not search(["xqzzyv"]), "a made-up word finds nothing")
    t = brief()
    ok(500 < len(t) <= LIMIT and "## NOW" in t, "brief")
    ok("commits were made after" in t and "PAIRS1" in t, "the brief reads the facts from the files")
    ok(all(q in t for q in QUESTIONS), "all four questions stand in the brief")
    k = known()
    ok(len(k) < 120000 and all(d["id"] + " (" in k for d in experiments()) and all(e["name"] + ":" in k for e in the_map()[0]), "every experiment and every closed line stands in the short list")
    ok(nameless("# NEW1\nWe do this first.") and nameless("**Nearest tried:** nothing") and not nameless("**Nearest tried:** [X1](../experiment_reports/X1.md), different now: the solver brings the method") and not nameless("Nearest tried: nothing found, searched for black box, twin, decoy"), "a registration must name the nearest thing already tried")
    ok({"X1", "X1c"} & {d["id"] for d in tried("black box hidden lights-out puzzle supplied mechanism".split())}, "the nearest experiment is found")
    ok(not tried(["xqzzyv"]), "a made-up word finds no experiment")
    ok(any("NOSUCH9" in b for b in listed(["research/preregistrations/NOSUCH9.md"])), "a registration without a line is noticed")
    m = shorten([("a", "old " * 400), ("b", "START" + "x" * 5000 + "THE ORDER")])
    ok(m[1][1].startswith("START") and m[1][1].endswith("THE ORDER") and len(m[1][1]) < 1700 and len(m[0][1]) < 600, "a long message keeps its start and its end")
    closed, opened = the_map()
    ok(closed and opened and not map_faults(), "the map is there and its quotes stand in their sources")
    ok("PRICING" in [e["name"] for e in connect.nearest_lines(all_closed(), "what does finding the translation between two questions cost", 4)], "31 December: the stopped pricing line is shown before the step is recommended")
    fake = [dict(id="A1", status="yes"), dict(id="B1", status="no")]
    st = lambda *needs: connect.state(dict(needs=list(needs)), {d["id"]: d for d in fake}, {"SHUT"})
    ok(st("A1") == "READY" and st("A1", "B1").startswith("WAITS") and st("A1", "SHUT").startswith("BLOCKED"), "an open question knows whether it is ready")
    ok(unnamed("# NEW1\nDo two questions share one best representation?") and "ONEVIEW" in unnamed("# NEW1\nDo two questions share one best representation?"), "a commit check names the nearest work that a note leaves out")
    q = [dict(name="Q1", what="?")]
    ok(unsaid([dict(id="N1", status="yes")], {}, q) and unsaid([dict(id="N1", status="yes", helps={"Q9": "it gives the missing collection"})], {}, q) and unsaid([dict(id="N1", status="yes", helps="none")], {"N1": "open"}, q), "finished work must say which open question it bears on")
    ok(not unsaid([dict(id="N1", status="yes", helps={"Q1": "it gives the missing collection"}), dict(id="N2", status="no", helps="none: about packing files only"), dict(id="N3", status="yes"), dict(id="N4", status="open")], {"N3": "yes"}, q), "said, unchanged or unfinished work gets through")
    ok(len(unran([dict(id="N1"), dict(id="N2", ran="Claude Haiku, many tries"), dict(id="N3", ran="programs")])) == 3 and not unran([dict(id="N1", ran="Claude Haiku, 32 tries"), dict(id="N2", ran="programs only, no model run")]), "every line must say who ran it and about how often")
    ok({"FORM1", "BOXES", "SEEK1"} <= {d["id"] for d in tried(["haiku"], most=99)}, "1 January 2027: a search for Haiku finds the tests made with it")
    ok(not overlap("# N\nNo line.") and not overlap("Overlap: all of this is new, nothing like it has been done here") and not overlap("Overlap: new, no repeat") and overlap("**Overlap:** repeats FORM1's 16 tries with the shown exchange (Claude Haiku); new: the placebo note"), "new work must say in plain words what is a repeat and what is new")
    print(f"selftest passed, {n} checks")


def papers(concepts):
    """User-supplied concepts only. Do not send project records to the library."""
    if not 1 <= len(concepts) <= 2 or any(
        not s.strip() or "|" in s or FORBIDDEN.search(s) or len(s) > 250 for s in concepts
    ):
        sys.exit('Use papers "first concept" ["second concept"] with plain text.')
    local = tried(concepts, most=3)
    print("AXIOM records from the experiment index")
    for d in local:
        print(f"  {d['id']} [{d['status']}] {d['outcome']}  {d['file']}")
    if not local:
        print("  No matching experiment tags.")
    path = os.path.join(os.path.dirname(ROOT), "AXIOM-Library", "library")
    if not os.access(path, os.X_OK):
        sys.exit("Local library unavailable. Existing project search still works.")
    searches = [("statements", "Author wording, including possible qualifications or denials")]
    if len(concepts) == 2:
        searches.append(("bridge", "Two-idea similarity"))
    searches.append(("find", "Combined keyword and semantic search"))
    for mode, heading in searches:
        query = (" " if mode == "find" else "|").join(concepts)
        try:
            run = subprocess.run([path, mode, "-n", "3", "--", query],
                                 capture_output=True, text=True, timeout=60, check=True)
            rows = json.loads(run.stdout)
        except (OSError, subprocess.SubprocessError, ValueError):
            sys.exit("Local library lookup failed. Check the sibling library and its indexes.")
        print("\n" + heading + " · unverified leads")
        if not rows:
            print("  No candidates.")
        for row in rows:
            signal = row.get("signal")
            cue = f" · cue at character {signal['at']}" if signal else ""
            print(f"  {row['ref']}  {row['title']}{cue}")
            print("   ", " ".join(row["snippet"].split()))
            print("   ", row["url"])
    print("\nRead the source. Identify the map, assumptions, preserved answers and a counterexample before relying on a transfer.")


def hook_input(wait=2):
    """what the hook sends; a pipe that stays open and silent must not hold the brief up (it did, 26 and 31 December; select() knows no pipes on Windows)"""
    if sys.stdin is None or sys.stdin.isatty():
        return ""
    import threading
    got, begun, done = [], threading.Event(), threading.Event()

    def read():
        try:
            while b := os.read(0, 1 << 16):
                got.append(b)
                begun.set()
        except OSError:
            pass
        begun.set()
        done.set()
    threading.Thread(target=read, daemon=True).start()
    if begun.wait(wait) and got:
        done.wait(5)
    return b"".join(got).decode("utf-8")


def main(a):
    for s in (sys.stdout, sys.stderr):  # Windows consoles stop at the first Greek letter otherwise (31 December)
        s.reconfigure(encoding="utf-8", errors="replace")
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
    elif a[0] in ("brief", "guard") and len(a) == 1:
        try:
            d = json.loads(hook_input() or "{}")
            if a[0] == "brief":
                print(brief(d.get("transcript_path"), d.get("source", "")))
            else:
                why = refuse(d.get("tool_name", ""), d.get("tool_input") or {}, d.get("cwd") or ROOT)
                if why:
                    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": why}}))
        except Exception as e:  # a broken memory must never stop the work
            print(f"(scripts/recall.py {a[0]}: {type(e).__name__}: {e})", file=sys.stderr)
    elif a == ["check"]:
        sys.exit(0 if check() else 1)
    elif a[0] == "papers":
        papers(a[1:])
    elif a[0] == "tried":
        hits = tried(a[1:])
        for d in hits:
            print(f"{d['id']} [{d['question']}, {d['status']}{', reviewed' if d['reviewed'] else ''}] {d['tried']}\n    came out: {d['outcome']}\n    supplied by us: {d['supplied']}   open: {d['file']}")
        if not hits:
            print("nothing near in the list; also try: python3 scripts/recall.py " + " ".join(a[1:]))
    elif a[0] == "before" and len(a) > 1:
        before(a[1:])
    elif a == ["known"]:
        print(known(), end="")
    elif a == ["all"]:
        whole()
    elif a[0] == "links" and len(a) == 2:
        links(a[1])
    elif a == ["open"]:
        open_questions()
    elif a[0] == "unlocks" and len(a) == 2:
        if not unlocks(a[1]):
            print("no open question in the map names it")
    elif a == ["precommit"]:
        sys.exit(0 if precommit() else 1)
    elif a == ["selftest"]:
        selftest()
    else:
        reviewer = "--reviewer" in a
        words = [w for w in a if w != "--reviewer"]
        hits = search(words, reviewer)
        show(hits, words)
        if not hits:
            print("Nothing found. Try the everyday word and the technical word; 'nothing found' is no proof that it was not done.")


if __name__ == "__main__":
    main(sys.argv[1:])
