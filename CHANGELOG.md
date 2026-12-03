# Changelog

## 1.6.0 — 2026-12-03 · "Easy mode"
Hack Kit is now much easier to use: one command to remember, help that fits your situation, a clear cost question before trials, and easier field interviews.

### Added
- **`/hack:go`: the only command you need to remember.** It works out the next step and runs it, following that command's own instructions in full. It checks, in order:
  - teammates' unmerged work;
  - research in progress;
  - the next phase on your profile's path (starter or full, with skipped and folded phases left out);
  - then the demo check and retro.

  The decision comes from a new tested script, `scripts/next_step.py` (12 tests), not from guesswork. It also falls back on which files exist when a project has no phase table.
- **A cost question before every trial**, in the Hack Court rules: *"about N agent runs: Quick (7 jurors), Full (12) or Skip for now?"* Quick is recommended on the starter path, in quick mode or when time is short. No trial starts without the team agreeing.
- **`/hack:research --sheet`:** a printable one-page interview sheet with the consent script, the questions and their follow-ups, and five note boxes that match the interview record. There's a new `templates/interview-sheet.md`, and `compile.py --only FILE.md` prints any single file to HTML or PDF without touching the source.
- **`/hack:research --interview` accepts transcripts and voice-note text,** in any language. Quotes are kept word for word (originals plus a translation), unclear parts are marked `[unclear]`, and topics not covered are marked "not asked". Nothing is filled in.

### Changed
- **`/hack:help` asks one question** (first hackathon? experienced team? no problem statement yet? already built something?) and shows only those 4–5 commands. Inside a project, it shows where you are and the next step. `--all` shows the full map.
- Every command's Finish ends with "or just type `/hack:go`". The README, website, guide, app skill, portable package and copy-paste prompt all lead with `/hack:go` ("hack go" or "go" outside Claude Code).

## 1.5.0 — 2026-12-03 · "Research first"
Hack Kit can now help a team **discover** a real problem through field research before anyone proposes a solution, inside or outside a hackathon. Shaped by a review based on FLOVA's user research.

### Added
- **`/hack:research`**, with 4 modes:
  - plan (objective with no product in it, research questions, segments, hypotheses, consent script, a non-leading interview guide, observation checklist);
  - `--interview` (one record per participant from the team's notes, keeping quotes, past behaviour, observations, opinions and interpretations apart; the team confirms before it's saved; the AI never fills in responses);
  - `--synthesise` (findings citing participant IDs, contradictions, segment comparison, problem statements, "is a new product needed?", and a handoff to USERS, ASSUMPTIONS and EVIDENCE);
  - `--report` (a one-minute summary with sample and limits).
- **Lean files:** `RESEARCH.md`, `PARTICIPANTS.md` (IDs only) and `interviews/P00n.md`, from 3 new templates. Findings feed the existing `USERS.md`, `ASSUMPTIONS.md` and `EVIDENCE.md`, so evidence isn't duplicated. Interview files stay out of the PDF.
- **10 research-integrity rules** in the shared skill: intent isn't adoption, no generalising from one person, quotes never rewritten, contradictions kept, AI personas are hypotheses, sample and recruitment always disclosed, "partly supported" is a real status, and research may conclude no product is needed.
- **`scripts/research_check.py`** enforces them in code. It flags:
  - quotes not found word for word in the cited participant's interview;
  - findings without participants, or citing unknown ones;
  - strength above what the participants allow (strong needs 3+, moderate 2+);
  - generalising from one participant;
  - intent counted as evidence;
  - problem statements that name a solution or overstate their evidence;
  - a missing sample size or recruitment method;
  - missing contradictions;
  - personal data (phone, email, ID and account numbers);
  - illustrative interviews used as evidence.

  23 tests. `/hack:status`, `/hack:lock` and `lint_project.py` run it.
- **Four test types** in `/hack:validate` experiment cards: problem discovery, concept, usability and behaviour. Only behaviour tests show adoption.
- **"Partly supported"** status for assumptions. Interview-based assumptions need more than one participant to be validated.
- New example: `examples/flova-research-illustrative`, a fully labelled made-up research project.

### Changed
- `/hack:users` builds personas from research findings and labels anything else `[AI] hypothesis`. `/hack:ideate` starts from research problem statements. `/hack:assumptions` seeds from research hypotheses. `/hack:start` suggests research when there are no problem statements.
- Hack Court evidence packs carry research findings with their strength and participant count. Jurors may question research, but nothing they say is added to research files.
- The portable package (ChatGPT, Codex, Antigravity) and the Claude app skill include research mode and the checker.
- `claude-ai/PROMPT.md` was out of date (missing profiles, the starter path, retro and research). It is now synced with the website prompt, and `check.py` keeps the two matched.

## 1.4.0 — 2026-11-20 · "Anywhere"
Hack Kit now runs in ChatGPT, Codex and Google Antigravity as well as Claude.

### Added
- **`docs/downloads/hack-kit-plugin.zip`: one portable package.** It contains:
  - a root `plugin.json` (Agent Plugins schema, read by Antigravity and ChatGPT);
  - `.codex-plugin/plugin.json` (ChatGPT and Codex);
  - the full skill under `skills/hack-kit/`: every phase, templates, jurors, profiles, and the Python scripts for tallying, profiles, plan checks, merging, retro and the PDF.
- **ChatGPT:** upload the zip under Plugins → Add → New Plugin.
- **Antigravity:** copy `skills/hack-kit/` into `.agents/skills/` (one project) or `~/.gemini/config/skills/` (every project), or install the unzipped folder as a plugin. Antigravity can run the bundled scripts.
- The website's install section has ChatGPT and Antigravity tabs; the README lists every way to use the kit.
- `check.py` verifies the package: both manifests at the archive root, the root manifest following the Agent Plugins schema, the skill and the scripts.

### Changed
- `profile.py` finds `profiles.json` in either the repo layout or the portable skill layout. `lint_project.py` works without `check.py`. Both now run from inside the package.
- The portable skill uses tool-neutral wording ("the AI" instead of "Claude", `<skill folder>/scripts/` instead of plugin paths). The Claude app skill is unchanged.

## 1.3.0 — 2026-11-19 · "Start simple"
A shorter way in for first-time teams.

### Added
- **Starter path: 5 commands.** `/hack:start` → `/hack:pick` → `/hack:ideate` → `/hack:plan` → `/hack:pitch`, then `/hack:ship` if you want the PDF.
  - The other phases are folded in as short versions, never dropped: decode → pick; users and compete → ideate; validate, stress and lock → plan. For ideathons, which have no plan phase, they move to `/hack:lock`.
  - Only one trial runs (in pick, quick jury of 7, about 9 agent runs).
  - Beginner teams get it by default (`--path auto`); anyone can choose it in `/hack:start`.
  - `/hack:status --path full` switches to all 14 phases at any time. Nothing is lost: short versions are saved under `## Short version (starter path)`, so the full command can extend them later.
- `profile.py --path auto|full|starter`, and a `paths` section in `profiles.json`. The Profile table shows the path, the commands in order and what is folded where.
- A **"🌱 Starter path"** button on the website's flow section highlights the 5 commands and shows what each one also covers.
- `/hack:help`, the README, the guide and the Claude app skill all show the starter path.
- `check.py` verifies that the starter path covers every phase and that each command on it explains what it folds in. 8 new profile tests.

### Fixed
- `retro.py` no longer prints a template placeholder as the "next phase", and no longer says a project "stopped before /hack:plan" when a plan exists. It also finds the assumptions table when the `## All assumptions` heading is missing. 1 new test.

## 1.2.2 — 2026-11-19 · honesty fixes
A review of v1.2 found places where the kit or its examples claimed more than the evidence showed. All are fixed.

### Fixed
- **`merge.py` no longer loses data.** Free-text notes in a teammate's pending section used to be dropped silently. They are now kept under `## Merged from teammates`, with who added which rows and which conflicts were flagged. A teammate's row number is kept when it's free (it used to be renumbered). 5 new tests.
- **`retro.py` reports only what the files show.**
  - "Lessons learned" are derived from the evidence it found, each with its source. With no evidence, it says so.
  - With no detectable mistakes, it no longer prints 3 stock mistakes.
  - An open "collapses" assumption is called a *direct cause* only when a trial was actually capped by it; otherwise it's an *open risk*.
  - The Demo Day Court line uses the real vote counts and juror reasons (it was hard-coded to "0 NOT GUILTY").
  - A missing drill honesty score is reported as missing (it defaulted to 1.75).
  - Text is shortened at word boundaries, never mid-word.
  - Unbuilt features are no longer labelled "Real".
  - Goal status comes from the latest trial, not from "CORE is at v2".
  - Generic advice is marked "general practice, not from this project's data". 6 new tests.
- **PDS Anna-Mitra example made honest.**
  - Its 7 trials were written in one pass by one model (82 of 84 votes NOT GUILTY). They are moved to `court-illustrative/` and labelled as format examples.
  - A **real Demo Day Court** was run (2 lawyers and 7 jurors as separate subagents) on evidence from actually running the prototype. Result: **FAIL 0–7**. It found that one card could be dispensed 20 times a month and that a 500 kg "free" receipt could be printed.
  - The prototype now has a monthly entitlement guard and 4 tests (32 total). A re-trial hasn't been run.
  - The voice line is relabelled text-only, and the unverifiable backup-video claim is flagged.
  - 11 hand-written files the kit never produces are moved to `.hackathon/extras/`.
  - Broken `file:///` links and the wrong GitHub owner in the examples are fixed.
- **Docs:** 7 internal AI working reports moved to `docs/internal/`. The README roadmap is updated. The website shows "Phase N of 14" (retro is "After the event") and describes `/hack:start` and `/hack:retro` accurately.

## 1.2.1 — 2026-11-19 · "FieldTrip"
Website UI refresh with the FieldTrip vintage color system, Hack Court 2.0 two-column layout, and an interactive 15-phase workflow split-view dashboard.

### Changed
- **FieldTrip vintage color system:** Applied consistent four-color palette (Deep Navy `#182335`, Vintage Coral `#E15546`, Soft Peach `#EEAF9D`, Warm Cream `#EAE4CC`) across all website sections and the PDF compiler.
- **Typography hierarchy:** Georgia serif for headings, Inter/system-ui for body text, monospace for code labels and technical elements. Improved font sizes, line heights and paragraph widths.
- **Hack Court 2.0 layout:** Redesigned as a compact two-column desktop layout. Left column contains the 3D rotating juror carousel; right column contains the section heading, five-step explanation, demo trial button, voting results and verdict evaluation metrics. Bench shadow removed. Spacing between carousel and metrics card improved.
- **Interactive workflow split-view:** Replaced the below-the-grid detail layout with a two-panel dashboard. Left panel shows all 15 stations with group labels and active/done state. Right panel updates live with the selected station's details (phase, command, description, questions, files written, next command). Keyboard navigation (← →), play/pause, and mobile scroll-to-detail with a back button are all preserved.
- **CSS cleanup:** Merged duplicate `.tree` selector (`overflow-x: auto` folded into the primary block).
- **compile.py:** FINAL.html output now styled with the FieldTrip palette.

## 1.2.0 — 2026-11-19 · "Prove it"
Post-hackathon learning, deterministic merging, standardized test infrastructure, verified causal retrospective, and complete 14-phase real-world civic showcase.

### Added
- **`/hack:retro` & `scripts/retro.py`:** Post-hackathon retrospective system that parses the completed `.hackathon/` project and connects the dots across phases. Features multi-dimensional feature reporting (planned, built, tested, mocked, shown, not implemented) without mutual exclusion bugs, and rigorous causal analysis distinguishing directly evidenced causes from contributing factors and correlations. Writes `RETRO.md`.
- **`templates/retro.md`:** 10-section retrospective template with executive summary, goals vs outcomes, idea evolution, assumptions analysis, delivered features ladder, jury feedback, and actionable improvements.
- **`scripts/merge.py`:** Deterministic, transactional parser for merging teammate `## Pending from <name>` sections. Validates table structures, appends new rows with attribution, skips exact duplicates, tags conflicting rows with `CONFLICT` annotations, and guarantees zero data loss and idempotency. Integrated directly with `/hack:status --merge`.
- **Real-World Showcase (`examples/pds-anna-mitra/`):** Full 14-phase demonstration for Public Distribution System (PDS) quota transparency and outage resilience. Demonstrates statutory NFSA PMGKAY decoupling, genuine SQLite3 WAL database, 2-tap dispense (<15ms), SHA-256 hash-chaining, HMAC signatures with key rotation, independent monotonic clock validation, split-brain duplicate conflict detection, and 28 passing unit & integration tests.
- **Standard unittest discovery:** All test suites migrated to standard `unittest.TestCase` format, supporting `python3 -m unittest discover -s tests` with 87 granular unit tests across tallying, profiles, planning DAGs, merging, and retrospectives.

### Changed
- CLI scripts (`lint_project.py`, `compile.py`, `profile.py`, `onetrip.py`) now support `-h`/`--help` and provide clean, friendly guidance instead of unhandled tracebacks on missing arguments.
- `compile.py` compiles `DEMO.md` and `RETRO.md` when present in `.hackathon/`.
- 19 commands total (14 phases + 5 anytime/post-event commands).

## 1.1.0 — 2026-11-19 · "Build smarter"
The kit now adapts to your event and checks what you actually built, not just what you planned.

### Added
- **Event profiles.** `/hack:start` asks the event type (college, SIH, AI/ML, ideathon, hardware, corporate), length (12 h, 24 h, 36 h, 48 h+), team experience and judging focus. `scripts/profile.py` turns that into a `## Profile` table in STATE.md, and every phase command reads its settings: questions asked, research depth, jury size, ideation width, plan depth, drill length. Ideathons skip the plan phase and the demo court; SIH swaps the statement owner onto the quick jury.
- **Beginner mode.** Fewer questions per step and a one-line "why" for each step.
- **Team-aware `/hack:plan`.** A team table (skills, hours) and a task table (owner, skills, hours, dependencies, status). `scripts/plan_check.py` finds the critical path, overload and spare hours, skill gaps, integration points, dependency loops and whether the plan fits before code freeze. Tasks marked `maybe` are tracked but not counted. Plans also get failure scenarios and AI test cases.
- **`/hack:verify --demo` (Demo Day Court).** Planned → built → tested → shown: a feature ladder where a feature counts only if it was run, a timed demo walk, a failure drill, the AI test cases, a **disclosure check** (each "this is mocked" line must match what exists now), a trial of the built product, and a fix list ranked by juror agreement. Writes `DEMO.md` and updates the pitch's built-vs-mocked answer.
- **`/hack:pitch --drill`.** A simulated panel of 3 judges built from your rubric asks one hard question at a time. It never writes your answers; it scores clarity, evidence, honesty and length, shows a stronger answer from your own files, and checks every pitch claim against `DEMO.md`.
- **Safe parallel work.** One owner per file; teammates write `## Pending from <name>` sections and only the captain merges with `/hack:status --merge`. Conflicts are marked, never overwritten.
- **Lighter context.** Commands read each file's summary line first and open the rest only when needed.

### Changed
- `tally.py` accepts harmless wording differences ("Moderate", " guilty ") instead of rejecting the vote. Unknown words are still rejected; the raw votes file is never edited.
- `lint_project.py` warns about mock disclosures in DEMO.md that aren't true yet, and no longer flags rubric weights such as "Problem judge (25%)".
- The test-run example now includes the v1.1 run: profile, plan check, prototype, Demo Day Court and drill.

## 1.0.1 — 2026-11-19 · test-run fixes
All 11 problems found in the first end-to-end test run ([docs/TEST-RUN.md](docs/TEST-RUN.md)) are fixed.

- `/hack:pick` adds an **evidence boost**: open the 2 strongest sources per shortlisted statement before the trial. Unopened search snippets are `[AI]`.
- Decision rule: INCONCLUSIVE only when abstentions are **more than** 1/3; PASS needs 75% NOT GUILTY of **all** valid votes; a PASS is **capped to REVISE** while a "collapses" assumption is untested (`tally.py --open-collapses`).
- Domain seats no longer duplicate the end user (civic: clerk, policy officer, NGO advocate; agriculture: agronomist, trader, FPO leader; education: literacy specialist, parent, school admin; finance: compliance, fraud analyst, literacy trainer; climate: field scientist, local authority, response volunteer).
- The sceptic always sits on the quick jury (7 seats).
- Evidence packs include existing solutions; the team's own plans are always `[T]`.
- `/hack:improve` compares with the stress doubts when there's no earlier solution trial, and stops when the remaining P0s are experiments.
- New brief pack (`compile.py --brief`) and `scripts/lint_project.py` (run by `/hack:status`).
- New example: `examples/test-run-certificates`, the full test project with real trial records. Its votes are now test fixtures.

## 1.0.0 — 2026-11-19 · "Think deeper"
**Think deeper. Challenge harder. Build smarter.** Shaped by independent reviews of v0.3.

### Added
- **`/hack:ideate`** (phase 5): explores 6 solution directions (user, process, access, integration, prevention and technology shift), constraint removal and combinations. Scores the trade-offs, lets the team pick, and logs rejected ideas.
- **`/hack:improve`** (phase 9, and after any trial): turns feedback into a revised CORE version, with a reason for each change, a no-drift guardrail, team approval, a version comparison, a quick re-trial and a stop rule.
- **`/hack:assumptions`** (anytime) and a living `ASSUMPTIONS.md`: importance, confidence, evidence, kill test, how to test, pass/fail rule, and dated status history.
- **Evidence labels** everywhere: `[V]` verified, `[T]` team-provided, `[AI]` inference, `[?]` unknown. Only `[V]` and `[T]` can validate.
- **Hack Court 2.0:**
  - labelled evidence packs;
  - a third juror vote, INSUFFICIENT EVIDENCE, plus evidence strength, weakest assumption, missing info, and fixes rated for impact and effort;
  - PASS / REVISE / FAIL / INCONCLUSIVE decisions;
  - a contradiction check and ranked improvements;
  - domain seats for healthcare, agriculture, education, finance, civic and climate (the jury stays at 12);
  - raw votes saved unedited, and retries logged.
- `scripts/tally.py`: checks juror replies and applies the decision rule, with tests in `tests/`.
- **Experiment cards** in `/hack:validate`: hypothesis, who, procedure, pass/fail, and observations from the team only.
- **Time guard:** quick mode and 12 h events shrink the new thinking steps automatically.
- `scripts/check.py` and GitHub Actions: manifests, command structure, templates, jury, vote counter, PDF build, app-skill sync and website safety.
- `scripts/build_claude_ai.py`: the Claude app skill is now **generated** from the plugin, including every phase's full instructions, the templates and the court rules.
- Templates for `PICK`, `IDEAS`, `IMPROVE` and `ASSUMPTIONS`. `MIGRATION.md`.

### Changed
- 14 phases and 18 commands. `/hack:pick` now chooses the **problem**; `/hack:ideate` chooses the idea.
- `STATE.md` schema 2: last updated, event length, a phase table, a decisions log with rejected options, locked items, pending items and CORE version. Older projects upgrade automatically.
- Lock protects the problem, main user, core journey and motto. Details can still improve through `/hack:improve`.
- `/hack:stress` finds and ranks doubts and failure scenarios; fixes are applied in `/hack:improve`.
- `/hack:compete` adds a differentiation statement based on user value ("different technology isn't innovation").
- Principles 14–17: evidence before confidence, riskiest assumption first, technology isn't innovation, keep the decision history.
- The README, website, guide, one-paste prompt and example were updated for v1.0.

### Removed
- `scripts/build_skill_zip.sh` (replaced by `scripts/build_claude_ai.py`).

## 0.3.1 — 2026-11-19
### Changed
- The website's juror ring is now interactive: drag or swipe to spin it with momentum, tilt it up and down, hold to fan the cards out, tap a card to flip it. Arrow keys spin it, and Enter flips the front card. Auto-spin pauses when the ring is off-screen.
- Author, copyright and credits are now **Syed Imadulla** (LICENSE, plugin manifest, README, website, example).

## 0.3.0 — 2026-11-19
### Added
- Project website in `docs/` (GitHub Pages): an interactive 12-phase flow, a 3D demo courtroom trial, a `.hackathon/` folder preview, install tabs with copy buttons, flip cards for the 13 rules, a 24 h timeline and an FAQ.
  - Self-contained: no external scripts, fonts or trackers. A strict Content Security Policy blocks inline scripts and outbound connections.
  - Respects reduced-motion settings; keyboard and screen-reader friendly.
- `docs/downloads/hack-kit-skill.zip`: a ready-to-upload Claude app skill.
- `scripts/build_skill_zip.sh` to rebuild that zip.

## 0.2.0 — 2026-11-19
### Added
- `/hack:help`: a command map and quick start.
- Templates for `STATEMENTS`, `STRESS` and `SUMMARY`.
- `docs/GUIDE.md`: the full hackathon playbook (before, during and after the event).
- A fallback for finding the plugin when `${CLAUDE_PLUGIN_ROOT}` isn't expanded.
- PDF output now has page numbers and a date on the cover.
- `CONTRIBUTING.md` and this changelog.

### Changed
- Every command now uses the same layout: phase banner, Before you start, Goal, Steps, Output, Finish.
- Each template has the same name as the file it produces (`users.md` → `USERS.md`, and so on).
- `PICK-VERDICT.md` is renamed to `PICK.md`.
- Every output file starts with a title and a `> Summary:` line.
- Rewrote the README with a flow diagram, a quick start and an FAQ.

## 0.1.0 — 2026-11-19
- First release: 14 `/hack:` commands, the problem-focused trial (`hack-court`), templates, the PDF compiler, the claude.ai version and the OPD Saathi example.
