#!/usr/bin/env python3
"""Send new commits to the public repository, always through the same filter.

  python scripts/publish.py            look only: which commits would go up, and what the checks say
  python scripts/publish.py --push     the same, then upload (public: nobody can take it back)

The working folder keeps its own history; GitHub gets a filtered copy of it (kept in .git/publish). What never goes up
stands in scripts/publish_leave_out.txt. The owner chose a public repository on 1 January 2027 (16:57 GMT).
Only this PC publishes. Work done elsewhere goes to GitHub on a branch of its own and is brought in here by patch."""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, ".git", "publish")
BRANCH = "pc2/start"
MAIL = b"275970482+overlordxrz-source@users.noreply.github.com"
BAD = {"private key": rb"-----BEGIN [A-Z ]*PRIVATE KEY", "GitHub token": rb"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{20,}", "API key": rb"\bsk-[A-Za-z0-9_-]{24,}|AKIA[0-9A-Z]{16}|\bhf_[A-Za-z]{30,}|AIza[\w-]{33,}",
       "password": rb"(?i)(password|passwd|api[_-]?key|secret[_-]?key)[\"' ]{0,2}[:=]\s*[\"']?[^\s\"',;)\[(]{8,}", "mail header": rb"(?im)^(Message-ID|Delivered-To|Received): ?\S",
       "mail address": rb"(?i)\b[a-z0-9][a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|org|net|edu|bg|io|de|uk|me|eu)\b"}
FINE = re.compile(rb"(?i)noreply|@example\.")
env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GCM_INTERACTIVE="never", GIT_TERMINAL_PROMPT="0")


def git(*a, where=ROOT, **k):
    r = subprocess.run(["git", "-C", where, *a], capture_output=True, env=env, **k)
    if r.returncode:
        sys.exit(f"git {a[0]} failed: {r.stderr.decode(errors='replace')[:600]}")
    return r.stdout


def main(push):
    left_out = [l for l in open(os.path.join(ROOT, "scripts", "publish_leave_out.txt"), encoding="utf-8").read().split("\n") if l.startswith(":(")]
    if len(left_out) < 10:
        sys.exit("the list of what stays here is missing or too short; nothing done")
    old, new = os.path.join(PUB, "old.marks"), os.path.join(PUB, "new.marks")
    top = git("rev-parse", BRANCH, where=PUB).decode().strip()
    git("fetch", "-q", "github", "main", where=PUB)
    up = git("rev-parse", "github/main", where=PUB).decode().strip()
    if subprocess.run(["git", "-C", PUB, "merge-base", "--is-ancestor", up, top]).returncode:
        sys.exit("GitHub's main holds commits that this PC does not have. Bring them in first; nothing is overwritten.")
    stream = git("fast-export", "--signed-tags=strip", f"--import-marks={old}", f"--export-marks={old}.next", BRANCH, "--", ".", *left_out)
    stream = re.sub(rb"(?m)^(author|committer) (.*) <[^>\n]*@(?!anthropic\.com|users\.noreply)[^>\n]*>", lambda m: m[1] + b" " + m[2] + b" <" + MAIL + b">", stream)
    if b"\ncommit " in b"\n" + stream:
        git("fast-import", "--quiet", "--force", f"--import-marks={new}", f"--export-marks={new}.next", where=PUB, input=stream)
        os.replace(old + ".next", old)
        os.replace(new + ".next", new)
    span = f"{up}..{BRANCH}"
    print(git("log", "--format=%h %s", span, where=PUB).decode("utf-8", "replace") or "nothing new to send")
    names = git("log", "--format=", "--name-only", "--no-renames", span, where=PUB).decode("utf-8", "replace").split("\n")
    faults = [f"closed or left-out file: {f}" for f in set(names) if re.search(r"(?i)review_loop_design|(^|/)seal\.md|live2|\.eml$|\.pem$|(^|/)\.env|\.pt$", f)]
    for line in git("rev-list", "--objects", span, where=PUB).decode("utf-8", "replace").split("\n"):
        h, _, f = line.partition(" ")
        if f and git("cat-file", "-t", h, where=PUB).strip() == b"blob" and not f.endswith("scripts/publish.py"):
            text = git("cat-file", "blob", h, where=PUB)
            faults += [f"{what} in {f}" for what, r in BAD.items() if any(not FINE.search(m[0]) for m in re.finditer(r, text))]
    talk = git("log", "--format=%B%n%ae%n%ce", span, where=PUB)
    faults += [f"{what} in a commit message or author" for what, r in BAD.items() if any(not FINE.search(m[0]) for m in re.finditer(r, talk))]
    if faults:
        sys.exit("NOT SENT. Look at these first:\n  " + "\n  ".join(sorted(set(faults))))
    print("checks: nothing closed, no keys, no mail addresses")
    if push:
        git("push", "github", f"{BRANCH}:main", where=PUB)
        print("sent:", git("ls-remote", "github", "main", where=PUB).decode()[:8])


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1:] == ["--push"])
