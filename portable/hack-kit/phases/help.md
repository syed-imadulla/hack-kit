> **Note:** this file comes from the Hack Kit plugin. `.hackathon/<FILE>.md` means a real file if you can write files (Antigravity, Codex), or that section of the Idea Pack in a chat. Templates are in `templates/`. Where it says to launch subagents, run them separately if your tool can, otherwise simulate them one after another and say so. Where it says to run a script, run `python3 <skill folder>/scripts/<name>.py` if you can run commands; otherwise apply the same rules by hand.

# /hack:help — How to use Hack Kit

## If a project already exists
If `.hackathon/STATE.md` exists and the arguments aren't `--all`, don't ask anything. Run `python3 "<skill folder>/scripts/next_step.py" .hackathon` and show:

```
HACK KIT  ·  Think deeper. Challenge harder. Build smarter.

 You are here:  <last done phase>   ·   path: <starter | full>
 Next →  <command>: <reason>

 Easiest way:  just type /hack:go. It runs the right next step every time.
```
Then show the **path for this project** (the matching block below), with done steps ticked ✅.

## If there's no project yet
Ask one question (AskUserQuestion): **"Where are you right now?"**
- **We have problem statements, first hackathon** (recommended for first-timers)
- **We have problem statements, experienced team**
- **No problem statement yet** (open theme, startup idea, project outside a hackathon)
- **We've already built something**

Then show only that block, and end with: **"Easiest way: type `/hack:go`. It runs the right next step every time."**

### Block A: first hackathon (starter path)
```
 1  /hack:start    event profile + brief                     (before statements)
 2  /hack:pick     decodes every statement, picks one         (one quick trial)
 3  /hack:ideate   users, 3 directions, who already does it
 4  /hack:plan     assumptions, stress check, LOCK, build plan
 5  /hack:pitch    deck + judge Q&A  (then --drill to practise)
    optional: /hack:ship for the PDF
```

### Block B: experienced team (full path)
```
 FIND     /hack:start → /hack:decode → /hack:pick ⚖️
 SHAPE    /hack:users → /hack:ideate 💡 → /hack:validate + /hack:compete (in parallel)
          → /hack:stress → /hack:improve ↺ → /hack:lock 🔒      (about 1.5 h at a 24 h event)
 BUILD    /hack:plan → /hack:verify ⚖️ → build → /hack:verify --demo
          → /hack:pitch → /hack:pitch --drill → /hack:ship
```

### Block C: no problem statement yet (research first)
```
 1  /hack:research                plan: objective, groups, interview guide
    /hack:research --sheet        printable interview sheet
 2  /hack:research --interview    once per person you talk to
 3  /hack:research --synthesise   patterns, contradictions, problem statements
 4  /hack:research --report       one-minute summary
 5  /hack:ideate                  then continue: validate → stress → lock → plan
```

### Block D: already built something
```
 1  /hack:start            if there's no project yet (2 minutes)
 2  /hack:verify --demo    Demo Day Court: planned → built → tested → shown
 3  /hack:pitch            deck + Q&A, honest about what's mocked
 4  /hack:pitch --drill    practise with simulated judges
 5  /hack:ship             one PDF
```

## `/hack:help --all`: the full map
```
HACK KIT  ·  Think deeper. Challenge harder. Build smarter.

 EASIEST   /hack:go   does the right next step every time

 FIRST HACKATHON?  Starter path, 5 commands:
   /hack:start → /hack:pick → /hack:ideate → /hack:plan → /hack:pitch
   (decode, users, compete, validate, stress and lock are folded in;
    /hack:ship for the PDF is optional)

 FULL PATH (14 phases)

 FIND IT             SHAPE IT              BUILD & SELL IT
 1 /hack:start       4 /hack:users         11 /hack:plan
 2 /hack:decode      5 /hack:ideate  💡    12 /hack:verify  ⚖️
 3 /hack:pick  ⚖️     6 /hack:validate      13 /hack:pitch
                     7 /hack:compete       14 /hack:ship  → FINAL.pdf
                     8 /hack:stress
                     9 /hack:improve ↺
                    10 /hack:lock  🔒

 ANYTIME   /hack:go · /hack:research 🔬 · /hack:assumptions · /hack:court <thing> ⚖️ ·
           /hack:status · /hack:help · /hack:retro
 RESEARCH  /hack:research → --sheet → --interview → --synthesise → --report
           (no problem statements yet, or you need real user discovery)
 FLAGS     --quick   faster: 7 jurors, fewer ideas, 1 improve round
           /hack:verify --demo   Demo Day Court on what you built
           /hack:pitch --drill   simulated judges, hard-question practice
           /hack:status --merge  captain merges teammates' pending work
           /hack:status --path full|starter  switch path, nothing is lost
 PROFILE   /hack:start sets event type, length, team experience, focus and
           path; every command reads it from STATE.md

 💡 = explore different solution directions     ↺ = improve loop after any trial
 ⚖️ = Hack Court: PASS · REVISE · FAIL · INCONCLUSIVE (you're asked before each trial)
 🔒 = protects problem, user, journey and motto; details can still improve
 Labels: [V] verified · [T] team-provided · [AI] AI inference · [?] unknown
```
