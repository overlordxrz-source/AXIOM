---
name: prior-art-guard
description: Check whether an idea, fix, experiment or analysis was already done, decided, parked or retracted in this project before starting it. Use before beginning any new unit of work in a repository with history, before proposing a "new" idea or approach, before re-running an expensive computation, and whenever something feels familiar. Searches the working tree, the full git history and sibling notes under every name the idea may have had.
---

# Prior-art guard: do not redo what is already decided

In long projects the dominant waste is not wrong work, it is repeated work. The original is almost always
recognised immediately once someone points at it. So the failure is retrieval, and retrieval is cheap.

## Procedure

1. **Say the idea in your own words, in one sentence.** Then list its aliases: other names for the same object,
   older notation, the number or label it carried in another track, the name a paper uses.
2. **Use the project's own tool if it has one** (look for a prior-art or search script and an aliases file in the
   repo's instructions). Otherwise run the searches below for each alias.
3. **Search three places:**
   - the working tree, including notes, logs of decisions, and write-ups, not only code:

     ```bash
     grep -rIl -i "ALIAS" . --exclude-dir=.git | head -30
     ```
   - the full git history, for content that was added and later removed, and for commit subjects:

     ```bash
     git log --all --oneline -i --grep="ALIAS" | head -20
     ```

     ```bash
     git log --all --oneline -S"ALIAS" | head -20
     ```
   - sibling locations the project names (an exchange folder, a second checkout, a shared notes directory).
4. **Open the top hits and read the status line.** Look for: closed, parked, retracted, duplicate, superseded,
   "equivalent to the original problem", and for a recorded kill criterion that already fired.
5. **Write one line where the new work is registered:** `prior art: none relevant`, or `prior art: differs from
   <file> by <exactly what>`.
6. **If a hit already decided the question, stop** and tell the user what was decided, where, and why. Reopening a
   closed question needs a stated reason that the earlier verdict did not consider.

## When you find a rediscovery after the fact

- Record it: what was repeated, the original, and what search would have found it.
- If it was missed because of a naming difference, add the alias to the project's alias list so the next search
  catches it.

## Literature

Internal search does not cover published work. Before calling a result new, do a literature pass that includes
older sources (classical results get rediscovered most), and read the primary source, not the abstract. Record
"novelty unconfirmed" until that is done.

For an open problem, also check that it is still open: search the last three months before starting, and again each time
the work is resumed after a break. Write `open as of DATE` in the handoff file. If someone announced a solution, tell the
user before doing more work, and say whether it has been checked by others.
