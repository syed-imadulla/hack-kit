> **Note:** this file comes from the Hack Kit plugin. `.hackathon/<FILE>.md` means a real file if you can write files (Antigravity, Codex), or that section of the Idea Pack in a chat. Templates are in `templates/`. Where it says to launch subagents, run them separately if your tool can, otherwise simulate them one after another and say so. Where it says to run a script, run `python3 <skill folder>/scripts/<name>.py` if you can run commands; otherwise apply the same rules by hand.

# /hack:research — Discover the problem first

> **Anytime (best before `/hack:ideate`)** · Reads: `BRIEF.md`, `STATEMENTS.md`, `PICK.md`, `RESEARCH.md`, `PARTICIPANTS.md`, `interviews/` · Writes: `RESEARCH.md`, `PARTICIPANTS.md`, `interviews/P00n.md`, and hands off to `USERS.md`, `ASSUMPTIONS.md`, `EVIDENCE.md` · Next: `/hack:research --interview`, then `/hack:ideate`

## Before you start
Load the `hack-kit` skill rules, especially **Research integrity**. Read `.hackathon/STATE.md`, `BRIEF.md`, and if they exist `STATEMENTS.md`, `PICK.md`, `RESEARCH.md` and `PARTICIPANTS.md`. If `.hackathon/` doesn't exist, create it and a minimal `STATE.md` from `templates/state.md`: research mode works outside hackathons too.

Pick the mode from the arguments: no flag → **plan**; `--sheet` → **printable interview sheet**; `--interview` → **record an interview**; `--synthesise` → **find patterns and problems**; `--report` → **write the report**. If `RESEARCH.md` already has a plan and no flag was given, show the progress (interviews done per segment) and suggest the next mode.

## Goal
Understand how real people handle a situation today (what they do, how often, what it costs, what they've tried) **before** anyone proposes a product. Research is allowed to conclude that nothing new should be built.

When to use it: there are no problem statements yet (a theme, an open track, a startup idea, a project outside hackathons), or the chosen problem needs real user discovery before ideation. At a 24-hour hackathon, plan for 3–5 short venue or phone interviews in about an hour; outside hackathons, 5+ per segment.

## Steps

### Mode 1 — Plan (`/hack:research`)
1. **Objective.** Ask (one AskUserQuestion round, prefilled from the brief or chosen problem): what do we want to understand, and about whom? Write it **without a product in it**. "Understand how people with irregular income manage daily earnings and upcoming payments" is right; "Validate our budgeting app" is wrong.
2. **Research questions.** Write 3–6 questions about behaviour and context (RQ1…): how they do it today, how often it goes wrong, what it costs, what they've tried, who else is involved.
3. **Segments.** Propose 2–3 segments that might experience it differently, including the least-digital one. Ask the team to confirm, and set a target number of interviews per segment.
4. **Hypotheses.** List what the team currently believes (H1…), each with "what would change our mind". These are guesses, labelled `[T]` or `[AI]`; they are never findings.
5. **Recruitment and consent.** Where and how to find participants, who that method leaves out, the consent script, and the data rules (IDs only, no recordings stored).
6. **Interview guide.** For each research question, one "tell me about the last time…" question and 3–4 follow-ups (what happened next, how often, what it cost, what they tried). Add a warm-up and a close. List what **not** to ask: "would you use…?", leading "do you have trouble with…?", "how much would you pay?".
7. **Observation checklist.** Tools, notebooks, screens and workarounds to watch for, and who else is involved.

Write `.hackathon/RESEARCH.md` from `templates/research.md` (sections 1–7) and an empty `PARTICIPANTS.md` from `templates/participants.md`. Show the guide and ask: **"Ready to interview?"** (Yes, print the guide · Change something first).

### Mode 1b — Printable interview sheet (`/hack:research --sheet`)
Make a one-page sheet the interviewer can carry (printed or on a phone), so notes come back already sorted.
1. Write `.hackathon/INTERVIEW-SHEET.md` from `templates/interview-sheet.md`, filled from the guide in `RESEARCH.md` section 6:
   - at the top: participant ID box, segment, date, method, and the consent script to read aloud;
   - the questions in order, each with its follow-ups, and a short "what to listen for" hint;
   - five labelled note boxes: **Exact words** (in quotes) · **What they did** · **What I saw** · **What they think or would do** · **My reading**;
   - at the bottom, the "don't ask" list and "no names, numbers or photos of personal data".
2. If Python is available, also make a printable page: `python3 "<skill folder>/scripts/compile.py" .hackathon --only INTERVIEW-SHEET.md --md-only` and tell the team to open the HTML and print it (one copy per interview).
3. Say: "After each interview, run `/hack:research --interview` and paste the sheet's notes, or a transcript."

### Mode 2 — Record an interview (`/hack:research --interview [P00n]`)
The team runs the interview; this mode turns their notes into a clean record. **The AI never invents, completes or "improves" what a participant said.**

1. Ask for the next free ID (or use the one given), the segment, the method (in person, phone, video), the date and a one-line context with **no identifying details**.
2. Ask the team to paste their notes in any form: the filled interview sheet, typed notes, **a transcript**, or **text from a voice note** (any language; keep quotes in the original language and add a translation in brackets). Then sort them, showing the result for confirmation:
   - **Quotes:** only words the team marks as exact, in quotation marks, unchanged. If unsure, it's a paraphrase and goes under past behaviour.
   - **Past behaviour:** real incidents, frequency, costs, workarounds.
   - **Observations:** what the interviewer saw.
   - **Opinions and future intent:** "I would use…", "I'd pay…", "I like it". Weak evidence.
   - **Interpretations:** the team's reading, kept separate.
3. If notes contain names, phone numbers, account or ID numbers or exact addresses, remove them and say so.
   - **Transcripts:** keep quotes word for word from the transcript, but only the lines that matter (usually 2–6). Never stitch two sentences into one quote. Where the transcript is unclear, write `[unclear]`; never guess.
   - **Gaps:** if something the guide asks about wasn't covered, write "not asked" or "not discussed". Never fill it in.
4. Ask one question: **"Is this exactly what you heard?"** (Yes, save · Fix something). Never save an unconfirmed record.
5. Write `.hackathon/interviews/P00n.md` from `templates/interview.md`, add a row to `PARTICIPANTS.md` (Source: field), and update the "Done" count in `RESEARCH.md` section 3.
6. Suggest 1–2 follow-up questions for the next interview, based on gaps. Don't draw conclusions from one interview.

If the team wants to practise without real people, an **illustrative** interview may be written, but it must say `Source: illustrative` in both the interview file and `PARTICIPANTS.md`, and it never counts as evidence.

### Mode 3 — Synthesise (`/hack:research --synthesise`)
Needs at least 2 field interviews. With fewer, say so and stop.
1. **Findings (section 8).** Group what participants did and said into findings. Each finding cites the participant IDs it comes from and gets a strength by the rule in the template: strong needs 3+ participants and past behaviour or observation; one participant is always weak; opinions and intent are always weak.
2. **Contradictions (section 9).** List every participant whose experience differs from a finding, and how. Never drop them to make a pattern cleaner.
3. **Segment comparison (section 10).** Fill the same criteria for every segment. Write "not enough data" where a segment has fewer than 2 interviews.
4. **Problem statements (section 11).** Write 1–3, each as who · situation · need · because, citing finding numbers, with frequency, severity, existing alternatives and evidence strength. Then answer honestly: **is a new product needed?** (yes / no / not yet).
5. **Hypotheses (section 4).** Mark each supported, partly supported, contradicted or untested, citing findings.
6. **Limitations (section 12).** Sample size per segment, recruitment method, who's missing, open questions.
7. **Check.** Run:
   ```bash
   python3 "<skill folder>/scripts/research_check.py" .hackathon
   ```
   Fix every error it reports (an unsupported quote, a finding without participants, an overstated strength, a missing limitation) before going on. Show the warnings.
8. **Handoff (section 14).** With the team's OK:
   - `USERS.md`: personas built from findings, citing participant IDs. A persona not built from participants is labelled "hypothesis `[AI]`".
   - `ASSUMPTIONS.md`: untested hypotheses as open assumptions; supported ones with finding numbers. Use **partly supported** when evidence is thin or mixed.
   - `EVIDENCE.md`: findings used as `[T]` evidence, always with "<n> of <m> participants".

### Mode 4 — Report (`/hack:research --report`)
Write section 13 of `RESEARCH.md`: objective, sample (n per segment, recruitment), the top findings with strength, the key contradictions, the problem worth solving (or "none yet"), and the limits, in 5–8 lines. Run `research_check.py` first and include its error count (it must be 0). `/hack:ship` adds `RESEARCH.md` and `PARTICIPANTS.md` to the Idea Pack; interview files stay out of the PDF for privacy.

## Output
- `.hackathon/RESEARCH.md`, `.hackathon/PARTICIPANTS.md`, `.hackathon/interviews/P00n.md`.
- After synthesis: updated `USERS.md`, `ASSUMPTIONS.md` and `EVIDENCE.md`.
- In STATE.md's decisions log: "research <mode>: <one line>".

## Finish
Give 3 lines: interviews done per segment; the strongest finding with its strength (or "none yet"); the open question that matters most.
**Next →** after planning, `/hack:research --interview`; after 2+ interviews, `/hack:research --synthesise`; after synthesis, `/hack:ideate` (it starts from the problem statements). If there were no problem statements, `/hack:users` comes first.
