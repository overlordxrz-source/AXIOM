---
name: long-jobs
description: Launch, watch and stop long-running or memory-heavy jobs safely on this machine (16 GB Mac, zsh). Use before starting any command expected to run more than a few minutes, any heavy solver, build, training run or batch, any time several jobs might run at once, and when a background job appears hung, has died silently, or needs waiting on.
---

# Long and heavy jobs

Three ways these have failed here: jobs died with the agent session, output was invisible because it was piped,
and too many heavy jobs at once exhausted memory and crashed the session.

## Rules

1. **At most 2 heavy jobs at once.** Check what is already running before launching:

   ```bash
   ps aux | sort -nrk 4 | head -8
   ```
2. **Detach the job into its own session**, so it survives the end of the agent's turn. `nohup` alone is not
   enough. If the project has a detach script, use it. Otherwise:

   ```bash
   python3 -c 'import os,sys; out=sys.argv[1]; cmd=sys.argv[2:]; pid=os.fork(); pid and sys.exit(print("detached pid",pid) or 0); os.setsid(); f=os.open(out,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o644); os.dup2(f,1); os.dup2(f,2); os.execvp(cmd[0],cmd)' OUT.log CMD ARG1 ARG2
   ```
3. **Output goes to a file, never a pipe.** Never `| tail` or `| head` a running job: buffering makes a healthy job
   look hung.
4. **Put a memory watchdog on anything heavy.** Sample its resident memory to a second log, and decide the limit
   in advance (about 6 GB per job on this machine):

   ```bash
   while ps -p PID >/dev/null; do echo "$(date +%H:%M:%S) rss_kb=$(ps -o rss= -p PID)"; sleep 30; done > rss.log
   ```

   Run that watchdog detached or in the background, not in the foreground.
5. **Wait without blocking.** Do not use a foreground `sleep`. Start a background command that waits for the
   process and then prints the tail of its log; you are notified when it ends:

   ```bash
   until ! ps -p PID >/dev/null 2>&1; do sleep 15; done; tail -20 OUT.log
   ```
6. **Set a time limit and a kill rule before launching**, and write both down. A job that has passed its limit with
   no new output is stopped and its cost recorded; that record is a result.
7. **Before a long run, time a small one.** Run the same job at a fraction of the size and extrapolate. Many "long
   jobs" finish in seconds once the approach is right, and some will never finish.

## Reading a job that looks stuck

- Is the process alive, and is its CPU time increasing?
- Is the log growing? If not, is the program buffering, or looping without output?
- Is memory climbing steadily? That usually means an intermediate expression is blowing up; stop and change the
  method (specialise parameters, reduce more often, avoid clearing denominators).

## Shell facts for this machine

- zsh does not split unquoted variables. Use `${=var}`, or pass arguments explicitly, or put loops in a bash script.
- BSD `sed -i` needs an empty suffix argument: `sed -i '' ...`.
- Verify a kill worked before starting a replacement job.

## When finished

Record in the log or the write-up: wall time, peak memory, and the exact command. Leave no job running without a
note saying what it is and where its output goes.
