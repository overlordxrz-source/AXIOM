---
name: handoff
description: Write or update the single live handoff file that lets the next session, or a different model, continue a project with no loss. Use at the end of a long session, before a context reset or model switch, when the user asks for a handoff, status file or work order, or whenever the state of a project has materially changed. Also use at the START of a session to find and follow the existing handoff.
---

# Handoff: carry the state across sessions

Nothing carries between sessions except files. The next reader may be a different model with none of this
session's context. Write for that reader.

## At the start of a session

1. Read the project's instruction files, then its index, then the newest handoff.
2. Trust the handoff's work order over any older prompt. Verify that files, scripts and commits it names still exist
   before acting on them.
3. Check for jobs still running and for uncommitted changes left behind.

## The handoff file

One live file per project, dated in its name (`HANDOFF-YYYY-MM-DD.md`). A new one supersedes the old; keep the old
for history and say which one is live in the project index.

Sections, in this order:

1. **Read first.** Three or four files, in order, and why.
2. **Status in ten lines.** What is established, what is open, and the honest odds of the main goal.
3. **What is established.** Each item with its evidence tag (proved / exact computation / mod p / numeric /
   reviewed by whom) and the file that holds it. Never list something as established that is not.
4. **Key facts worth not rediscovering.** Formulas, structural observations, normalisations, with a pointer each.
5. **Toolbox.** Each reusable script: one line on what it does and one usage line.
6. **Work order.** Ranked. Each item has: why it matters, the first concrete step, a gate before any heavy compute,
   and a kill criterion. Say what is parked and what would reopen it.
7. **Traps.** Things that have already gone wrong here and how to avoid them.
8. **Standing rules** that are easy to forget (disclosure, review-before-propagation, resource limits).

## Rules

- **Plain language.** Define every label on first use; the reader did not coin them.
- **Pointers, not copies.** Name the file and the commit; do not paste the content.
- **State what was NOT done** and what was interrupted, including jobs that never ran.
- **Record retractions.** If something in an older handoff turned out wrong, say so here.
- **Update the index and memory in the same commit**, so the pointer to the live handoff is never stale.
- Keep it under about 200 lines. If it grows past that, the project needs an index file, not a longer handoff.

## Before ending the session

- Everything worth keeping is committed, with messages that state what is established and its status.
- No background job is left running without a note saying what it is, where its output goes and when to stop it.
- The last message to the user says what is done, what is left, and what is needed from them.
