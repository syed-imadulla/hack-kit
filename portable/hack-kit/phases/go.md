> **Note:** this file comes from the Hack Kit plugin. `.hackathon/<FILE>.md` means a real file if you can write files (Antigravity, Codex), or that section of the Idea Pack in a chat. Templates are in `templates/`. Where it says to launch subagents, run them separately if your tool can, otherwise simulate them one after another and say so. Where it says to run a script, run `python3 <skill folder>/scripts/<name>.py` if you can run commands; otherwise apply the same rules by hand.

# /hack:go — Do the next right thing

> **Anytime** · Reads: `STATE.md` and whatever the next step needs · Writes: whatever the next step writes · Next: `/hack:go` again

## Before you start
Load the `hack-kit` skill rules. You don't need to know the 20 commands: this one picks the next step for the team and runs it.

## Goal
Remove the "what do I run now?" moment. One line saying what comes next and why, one question if it matters, then the step itself.

## Steps

### 1. Work out the next step
Run:
```bash
python3 "<skill folder>/scripts/next_step.py" .hackathon --json
```
It returns `next` (a command), `reason`, `trial` (true if it runs a jury), `agent_runs` and up to 2 `alternatives`. It checks, in order: teammates' unmerged work, research in progress, the phase table along the profile's path (starter or full, with skipped and folded phases left out), then the demo check and retro.

If Python isn't available, decide the same way by hand: no `.hackathon/` → `/hack:start`; any `## Pending from` section → `/hack:status --merge`; research started but fewer than 2 field interviews → `/hack:research --interview`; otherwise the first phase on the path that isn't done, skipped or folded.

### 2. Say it in one line, then ask only if it matters
Show:
```
Next → /hack:<command>: <reason>
```
- **If it runs a trial** (`trial: true`), ask one question (AskUserQuestion) before anything else: **"This step runs a Hack Court trial: about <n> agent runs. How?"** Options: **Quick (7 jurors, recommended when time or usage is tight)** · **Full (12 jurors)** · **Skip the trial for now**. Skip means run the step without its trial and mark the decision `[?]` in STATE.md.
- **If there are alternatives**, add them as options in the same question: "Go ahead" (first, recommended) plus each alternative.
- **If there's no project yet**, ask: "Do you have problem statements?" → Yes: `/hack:start` · No, we need to find a problem first: `/hack:research`.
- With `--auto`, skip the question for steps that don't run a trial.

### 3. Run it
Read the chosen command's instructions (`<skill folder>/commands/<command>.md`) and carry them out fully, exactly as if the team had typed that command, including its own questions, files and checks. Pass along any flag the answer implies (`--quick` for a quick trial; `--interview`, `--demo` and so on from the suggestion).

### 4. Hand back
End with that command's own Finish lines, then one more line: **"Run `/hack:go` again for the next step."**

## Output
Whatever the chosen command writes. `/hack:go` itself only adds "go → /hack:<command>" to the decisions log.

## Finish
The chosen command's summary, then: **Next → `/hack:go`**.
