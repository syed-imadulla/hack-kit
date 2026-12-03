<div align="center">

# 🏁 Hack Kit

### Think deeper. Challenge harder. Build smarter.

**Your hackathon teammate that asks the hard questions before the judges do.**

[![Version](https://img.shields.io/badge/version-1.7.0-blue)](CHANGELOG.md)
[![Checks](https://github.com/syed-imadulla/hack-kit/actions/workflows/check.yml/badge.svg)](https://github.com/syed-imadulla/hack-kit/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Works in](https://img.shields.io/badge/works%20in-Claude%20·%20ChatGPT%20·%20Antigravity-6E56CF)](#-get-started-in-a-minute)

### 🌐 [See it in action](https://syed-imadulla.github.io/hack-kit/)

</div>

---

## Why I built this

I built Hack Kit after making *OPD Saathi* for a healthcare AI hackathon. The coding wasn't the hard part. The first two hours were: picking a problem, agreeing on an idea, and figuring out whether anyone would actually use it.

Most teams lose right there. They pick the problem that sounds cool, build the idea every other team builds, and treat guesses as facts. Then a judge asks one question and it all falls apart.

So Hack Kit does what a good mentor would. It asks you the few questions that matter, writes everything down, and puts your idea **on trial** in front of a jury of AI personas (someone with a basic keypad phone, a front-line worker, a sceptic) so you find the weak spots while there's still time to fix them.

It never decides for you. Your team's captain makes every big call.

---

## ⚡ Get started in a minute

Pick the tool you already use:

| You use | Do this |
|---|---|
| **Claude Code** | `/plugin marketplace add syed-imadulla/hack-kit` then `/plugin install hack@hack-kit` |
| **Google Antigravity** | In your project folder: `npx github:syed-imadulla/hack-kit` |
| **ChatGPT** | Download [`hack-kit-plugin.zip`](docs/downloads/hack-kit-plugin.zip), then **Plugins → Add → New Plugin** |
| **Claude app** | Upload [`hack-kit-skill.zip`](docs/downloads/hack-kit-skill.zip) under **Settings → Capabilities → Skills** |
| **Any other chat AI** | Paste [`claude-ai/PROMPT.md`](claude-ai/PROMPT.md) as your first message |

<details>
<summary><b>More about the <code>npx</code> installer</b></summary>

It needs [Node.js](https://nodejs.org) and Git. It asks where to install, copies the skill there, and tells you what to type next. No npm account, nothing installed globally.

```bash
npx github:syed-imadulla/hack-kit                        # pick from a menu
npx github:syed-imadulla/hack-kit antigravity            # this project  (.agents/skills/hack-kit)
npx github:syed-imadulla/hack-kit antigravity --global   # every project (~/.gemini/config/skills/hack-kit)
npx github:syed-imadulla/hack-kit claude                 # Claude Code personal skill
npx github:syed-imadulla/hack-kit uninstall antigravity  # remove it again
```

Run the same command again later to update.
</details>

---

## 👉 Then just type one thing

```
/hack:go
```

That's it. Hack Kit works out where you are and does the next right step. Outside Claude Code, just say **"hack go"**.

Before anything that uses a lot of AI (a jury trial), it asks first: *"About 9 agent runs. Quick, Full, or Skip for now?"*

Want to see the map instead? `/hack:help` asks one question about where you are and shows only the commands you need.

### Which path are you on?

**🌱 First hackathon?** Five steps, start to finish. This is the default for first-timers.

```
/hack:start → /hack:pick → /hack:ideate → /hack:plan → /hack:pitch     (then /hack:ship for a PDF)
```

**🔬 No problem statement yet?** Talk to real people first.

```
/hack:research → --sheet → --interview (once per person) → --synthesise → --report → /hack:ideate
```

**🛠️ Already built something?** Check it before you pitch it.

```
/hack:verify --demo → /hack:pitch → /hack:pitch --drill → /hack:ship
```

**🧭 Experienced team?** The full 14 steps. `/hack:status --path full` switches to it anytime, without losing anything.

---

## 🎯 What you walk away with

In about 90 minutes at a 24-hour hackathon:

- **The right problem:** the one the rubric rewards, picked with scores and a trial, not the one that sounded cool.
- **A different idea:** chosen from several genuinely different directions, not the first one everyone thinks of.
- **Real users in mind:** including the least-digital person who'll actually have to use it.
- **Your guesses, written down:** ranked by "if this is wrong, does the whole idea fall apart?"
- **A verdict with fixes:** PASS, REVISE, FAIL or INCONCLUSIVE, plus what to fix first.
- **A plan your team can follow:** who does what, what's on the critical path, and who's overloaded.
- **A pitch you've practised:** with simulated judges asking the hard questions.
- **One PDF** with every decision and why you made it.

Everything is saved in a `.hackathon/` folder, so your whole team works from the same notes.

> Hack Kit judges whether the problem is real and whether your solution actually helps real people. It doesn't judge business plans, revenue or market size.

---

## 👀 What it looks like in practice

This is from Hack Kit's own test run, a mock 24-hour hackathon. The numbers are real; you can read every file in [`examples/test-run-certificates`](examples/test-run-certificates/.hackathon).

**Picking the problem.** Three statements were scored against the rubric:

```
S2 Certificates     74   no red flags                      ← chosen
S1 Farm prices      67   existing price helplines
S3 Reading levels   61   children's speech recognition is risky
```

**The idea.** The user: *Lakshmi, 19, applying for an income certificate for her scholarship.* The motto: **"One trip, not three."** The team picked a document check at the service centre over yet another app.

**The plan check** caught a tight schedule early:

```
Critical path: 14 h of the 18 h left before code freeze. Tight: start the path first.
```

**The demo check** was harsh, and right. Seven AI jurors looked at what was actually built:

```
FAIL · 0 for, 7 against
"The pitch says the voice is pre-recorded, but no recording exists yet."
"Document reading is mocked. No real scan went end to end."
```

**Pitch practice.** Asked *"Is the document reading live?"*, the team answered "Yes", and scored 1 out of 5 for honesty. The better answer came straight from their own notes: *"Reading is simulated today; the rules and the log run live."*

The team found all of this hours before judging, not on stage. That's the whole point.

---

## ⚖️ How the trial works

Your idea goes into a short evidence pack. An AI prosecutor argues it won't work, a defender argues it will, and then **12 jurors vote** (7 in quick mode). Each juror is a separate AI run that can't see the others: the end user, the least-digital user, a front-line worker, a domain expert, an engineer, a sceptic and more.

A small script counts the votes with fixed rules, so the verdict can't be nudged:

| Verdict | When |
|---|---|
| **PASS** | At least 75% say it works, the evidence isn't mostly weak, and no "make-or-break" guess is untested |
| **REVISE** | Somewhere in between |
| **FAIL** | More jurors say it doesn't work than say it does |
| **INCONCLUSIVE** | Not enough evidence to judge |

Every claim carries a label, so a confident AI guess never passes as a fact:

`[V]` checked · `[T]` from your team · `[AI]` AI's guess · `[?]` nobody knows yet

The jurors are simulated perspectives, not real experts. Use the verdict to decide what to test next, then go and talk to real people.

---

## 🔬 Research mode, for when you don't have a problem yet

Startup ideas, open themes, college projects: `/hack:research` helps you understand real people before anyone suggests an app.

You plan the interviews, take a printable sheet (`--sheet`) with you, and paste your notes, a transcript or a voice-note text into `--interview`. Hack Kit keeps what people **said**, what they **did** and what **you think** in separate boxes, and it never fills in an answer for anyone.

A checker keeps everyone honest. It flags quotes that don't match the interview word for word, "most people…" claims based on one person, and "I'd use it" being treated as proof. Research is allowed to conclude that nothing should be built. See the [illustrative example](examples/flova-research-illustrative).

---

## 📋 All the commands

You only need `/hack:go`. Here's everything else, if you're curious.

<details>
<summary><b>Show all 21 commands</b></summary>

**Find the problem**
| Command | What it does |
|---|---|
| `/hack:start` | Sets up your event profile and reads the brief like a judge |
| `/hack:decode` | Breaks down every problem statement: the real problem, the real user, hidden limits |
| `/hack:pick` ⚖️ | Scores the statements against the rubric and puts the top ones on trial |

**Shape the idea**
| Command | What it does |
|---|---|
| `/hack:users` | Thinks as every real user, including the least-digital one |
| `/hack:ideate` | Explores genuinely different directions, including "what if there's no app?" |
| `/hack:validate` | Finds evidence and plans quick tests for your riskiest guesses |
| `/hack:compete` | Checks what already exists and how you're different |
| `/hack:stress` | Lets tough perspectives attack the idea |
| `/hack:improve` | Turns the feedback into a better version, without drifting off the problem |
| `/hack:lock` 🔒 | Freezes the problem, user, journey and motto |

**Build and pitch**
| Command | What it does |
|---|---|
| `/hack:plan` | MVP plan with your real team: tasks, owners, critical path, demo script |
| `/hack:verify` ⚖️ | Trial of the plan. `--demo` checks what you actually built |
| `/hack:pitch` | Deck, form answers and judge Q&A. `--drill` to practise |
| `/hack:ship` | Everything in one PDF |

**Anytime**
| Command | What it does |
|---|---|
| `/hack:go` 👉 | Does the next right step |
| `/hack:help` | Shows only the commands you need |
| `/hack:status` | Where you are and what's next. `--merge` combines teammates' work |
| `/hack:research` 🔬 | Discover a problem through real interviews |
| `/hack:assumptions` | Your guesses, ranked by how much they matter |
| `/hack:court` ⚖️ | Put anything on trial: a feature, a fix, a pitch |
| `/hack:retro` | After the event: what you planned, built and showed, and what you learned |

Add `--quick` to any command for a faster version.
</details>

---

## 🧪 Tested honestly

I test every release on a full project, with each juror as a separate AI run, and every run has found something broken that I then fixed.

The most useful lesson came from one example where the jury votes had been written in a single pass by one AI: it passed the project **12–0**. When we actually ran the prototype, two real bugs showed up, and a proper jury failed it **0–7**. Polished agreement isn't evidence.

Read the [test report](docs/TEST-RUN.md) or browse the [examples](examples/).

---

## ❓ Questions people ask

<details>
<summary><b>Will it pick the idea for us?</b></summary>

No. It lays out the trade-offs and asks. Your captain decides.
</details>

<details>
<summary><b>How much AI usage does it take?</b></summary>

A full trial is about 15 agent runs, a quick one about 9. Hack Kit asks before every trial, and the starter path only runs one.
</details>

<details>
<summary><b>Can I use it outside hackathons?</b></summary>

Yes. Research mode works for startup ideas, college projects or any problem you want to understand first.
</details>

<details>
<summary><b>Does the AI make up interview answers?</b></summary>

No. Interview records come from your notes, and you confirm each one. Made-up practice interviews are labelled and never count.
</details>

<details>
<summary><b>Do I need internet or anything else?</b></summary>

Research steps work best with web search; without it, Hack Kit labels what it couldn't check. The PDF needs Python 3 and Chrome, or you can print the HTML version.
</details>

More in the [guide](docs/GUIDE.md): a timeline for the day, team tips, the jurors and the rules every command follows.

---

## 🙏 Credits

Built by **[Syed Imadulla](https://github.com/syed-imadulla)**. The trial format was inspired by court-style review skills such as [alexyc9381/court-skill](https://github.com/alexyc9381/court-skill) (MIT), changed to judge problems and solutions instead of business plans. The step-by-step flow was inspired by spec-driven workflows like GSD.

Found a bug, or a step that confused you? [Open an issue](https://github.com/syed-imadulla/hack-kit/issues). Hearing how real teams use it is the most useful thing for this project.

## 📄 License

[MIT](LICENSE). Use it, change it and share it, including in your own hackathon projects. Just keep the copyright notice.

<sub>© 2026 Syed Imadulla · Made for people who want to solve real problems.</sub>
