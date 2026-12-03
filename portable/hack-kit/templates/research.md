# RESEARCH — <topic>

> Summary: <objective in one line> · <n> interviews in <n> segments · status: planning / interviewing / synthesised · strongest problem: <one line or "not yet">

Research mode is for **discovering** the problem before choosing a solution. Everything here is either a plan, a hypothesis, or a finding that cites participants in `PARTICIPANTS.md`. Hypotheses are not findings.

## 1. Objective
<What we want to understand, about whom, in one or two sentences. No product in it.>

## 2. Research questions
| # | Question | Why it matters | Status |
|---|---|---|---|
| RQ1 | | | open |

- Status: open · partly answered · answered.

## 3. Segments
| Segment | Who exactly | Why include | Target interviews | Done |
|---|---|---|---|---|
| | | | 5 | 0 |

## 4. Hypotheses (not findings)
| # | We think… | Would change our mind | Status |
|---|---|---|---|
| H1 | | | untested |

- Status: untested · supported · partly supported · contradicted.

## 5. Recruitment, consent and data rules
- **Recruitment:** <where and how participants are found; who is left out by this method>
- **Consent script:** "We're students researching <topic>. It takes about 15 minutes. We'll take notes but won't record or write your name. You can skip any question or stop anytime. Is that okay?"
- **Data rules:** participant IDs only (P001…). No names, phone numbers, account or ID numbers, exact addresses or exact amounts that identify someone. No recordings unless the participant agrees, and then they aren't stored in this folder.

## 6. Interview guide
Ask about **what happened**, not what they'd do. Never pitch an idea before the last question.

**Warm-up (2 min)**
1. "Tell me a bit about your work and a normal day."

**Past behaviour (one block per research question)**
| RQ | Question | Follow-ups |
|---|---|---|
| RQ1 | "Tell me about the last time you…" | "What happened next?" · "How often does that happen?" · "What did it cost you?" · "What did you try?" |

**Close (2 min)**
- "Is there anything about this we didn't ask that we should have?"
- "Who else should we talk to?"

**Don't ask:** "Would you use…?", "Do you have trouble with…?" (leading), "How much would you pay?" (hypothetical).

## 7. Observation checklist
- Tools, apps, notebooks, receipts or screens they actually use (describe; no photos of personal data).
- Steps they skip, repeat or work around.
- Who else is involved (family, employer, lender, shopkeeper).
- Moments of hesitation, confusion or strong emotion.

## 8. Findings
Filled by `/hack:research --synthesise`. Every finding cites participant IDs.

| # | Finding | Type | Participants | Segments | Strength | Contradicted by |
|---|---|---|---|---|---|---|
| F1 | | behaviour | P001, P003 | | weak | — |

- Type: behaviour · pain · workaround · barrier · need · context · opinion (opinions and intent are always weak).
- Strength: **strong** = 3+ participants, from what they did (past behaviour or observation) · **moderate** = 2+ participants, or mixed behaviour and opinion · **weak** = 1 participant, or opinion only.
- "Would use", "would pay" and "I like the idea" are opinions about the future. They can never make a finding moderate or strong.

## 9. Contradictions
People who experience it differently. Keep them; don't average them away.

| # | Finding | Who differs | How |
|---|---|---|---|

## 10. Segment comparison
Same criteria for every segment.

| Criterion | <Segment A> | <Segment B> | <Segment C> |
|---|---|---|---|
| Participants | | | |
| How often the problem happens | | | |
| How bad it is when it happens | | | |
| Current workaround | | | |
| What the workaround costs them | | | |
| Barriers to changing | | | |
| Evidence strength | | | |

## 11. Problem statements and opportunities
| # | Problem statement (who · situation · need · because) | Findings | Frequency | Severity | Existing alternatives | Evidence | Priority |
|---|---|---|---|---|---|---|---|
| PS1 | | F1, F2 | | | | weak | |

**Is a new product needed?** <yes / no / not yet — and why. Research is allowed to conclude that nothing new should be built.>

## 12. Limitations and open questions
- **Sample:** <n> participants (<n> per segment), recruited by <method>.
- **Who's missing:** <groups this sample can't speak for>
- **Open questions:** <what we still don't know>

## 13. Research report
Filled by `/hack:research --report`: 5–8 lines a mentor or judge can read in one minute (objective, sample, top findings with strength, contradictions, the problem worth solving or "none yet", limits).

## 14. Handoff
| Goes to | What |
|---|---|
| `USERS.md` | Personas built from findings, citing participant IDs |
| `ASSUMPTIONS.md` | Hypotheses still untested; supported ones with their finding numbers |
| `EVIDENCE.md` | Findings used as `[T]` evidence, with participant counts |
