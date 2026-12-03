#!/usr/bin/env python3
"""Work out the next Hack Kit step from the .hackathon/ folder. Used by /hack:go.

Usage: python3 next_step.py [.hackathon folder] [--json]

Looks at, in order: unmerged teammate work, research in progress, the phase table in STATE.md
(following the profile's path: starter or full), and the built product. Prints the next command,
a one-line reason, whether it runs a trial (costs agent runs), and up to two alternatives.
"""
import json
import re
import sys
from pathlib import Path

FULL = ["start", "decode", "pick", "users", "ideate", "validate", "compete", "stress",
        "improve", "lock", "plan", "verify", "pitch", "ship"]
STARTER = ["start", "pick", "ideate", "plan", "pitch"]
STARTER_NO_PLAN = ["start", "pick", "ideate", "lock", "pitch"]
OUTPUT = {"start": "BRIEF.md", "decode": "STATEMENTS.md", "pick": "PICK.md", "users": "USERS.md", "ideate": "IDEAS.md",
          "validate": "EVIDENCE.md", "compete": "COMPETE.md", "stress": "STRESS.md", "improve": "IMPROVE.md",
          "lock": "CORE.md", "plan": "PLAN.md", "verify": "VERDICT.md", "pitch": "PITCH.md", "ship": "SUMMARY.md"}
TRIALS = {"pick": 9, "verify": 15, "improve": 9}  # rough agent runs (full verify; quick runs ~9)
WHY = {
    "start": "set up the event profile and read the brief like a judge",
    "decode": "understand every problem statement before choosing",
    "pick": "choose the problem the rubric rewards",
    "users": "think as every real user, including the least-digital one",
    "ideate": "explore genuinely different ideas before committing",
    "validate": "find evidence and plan tests for the riskiest assumptions",
    "compete": "check what already exists and how you're different",
    "stress": "let tough perspectives attack the idea",
    "improve": "turn the feedback into a better version",
    "lock": "freeze the problem, user, journey and motto",
    "plan": "plan the MVP with your real team",
    "verify": "put the planned solution on trial",
    "pitch": "write the deck and practise judge questions",
    "ship": "compile everything into one PDF",
}


def done(status):
    s = status.lower()
    return s.startswith(("done", "skipped", "folded")) or s.startswith("✅")


def phase_table(state):
    rows = {}
    for m in re.finditer(r"^\|\s*\d+\s*\|\s*([a-z]+)[^|]*\|\s*([^|]*)\|", state, re.M | re.I):
        name, status = m.group(1).lower(), m.group(2).strip()
        if name in FULL and name not in rows:
            rows[name] = status
    return rows


def profile_path(state):
    m = re.search(r"^\|\s*Path\s*\|\s*([^|]+)\|", state, re.M | re.I)
    if not m:
        return "full"
    return "starter" if "starter" in m.group(1).lower() else "full"


def skip_list(state):
    m = re.search(r"^\|\s*Skip phases\s*\|\s*([^|]+)\|", state, re.M | re.I)
    return {x.strip() for x in m.group(1).split(",")} if m else set()


def step(cmd, reason, alternatives=(), trial=None):
    name = cmd.split()[0].replace("/hack:", "")
    runs = trial if trial is not None else TRIALS.get(name)
    return {"next": cmd, "reason": reason, "trial": bool(runs), "agent_runs": runs or 0,
            "alternatives": list(alternatives)[:2]}


def research_step(folder):
    r = folder / "RESEARCH.md"
    if not r.exists():
        return None
    text = r.read_text(encoding="utf-8")
    interviews = list((folder / "interviews").glob("P*.md")) if (folder / "interviews").is_dir() else []
    field = [f for f in interviews if not re.search(r"\|\s*Source\s*\|\s*illustrative", f.read_text(encoding="utf-8"), re.I)]
    findings = re.search(r"^##\s+(?:\d+\.\s*)?Findings.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    has_findings = bool(findings and re.search(r"^\|\s*F\d+\s*\|\s*[^|\s]", findings.group(1), re.M))
    if len(field) < 2 and not has_findings:
        n = len(field)
        return step("/hack:research --interview",
                    f"{n} field interview(s) so far; talk to at least 2 people per segment, then record each one",
                    ["/hack:research --sheet (printable interview sheet)"])
    if not has_findings:
        return step("/hack:research --synthesise", f"{len(field)} interviews recorded; time to find the patterns",
                    ["/hack:research --interview (record another)"])
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from research_check import check
        errs = check(folder)["errors"]
    except Exception:
        errs = []
    if errs:
        return step("/hack:research --synthesise", f"the research check found {len(errs)} problem(s) to fix first")
    if "## 13. Research report" in text and re.search(r"## 13\. Research report\s*\nFilled by", text):
        return step("/hack:research --report", "findings are ready; write the one-minute summary for mentors",
                    ["/hack:ideate (start from the problem statements)"])
    return None


def next_step(folder):
    folder = Path(folder)
    if not (folder / "STATE.md").exists():
        return step("/hack:start", "no project yet: set up the event, profile and brief",
                    ["/hack:research (no problem statement yet? discover one first)"])
    state = (folder / "STATE.md").read_text(encoding="utf-8")

    pending = [f.name for f in folder.glob("*.md") if re.search(r"^## Pending from ", f.read_text(encoding="utf-8"), re.M)]
    if pending:
        return step("/hack:status --merge", f"teammates' work is waiting in {', '.join(sorted(pending))}")

    rows = phase_table(state)
    if not rows:  # no phase table (e.g. a research-only project): a phase counts as done if its file exists
        rows = {p: ("done" if (folder / f).exists() else "not started") for p, f in OUTPUT.items()}
    path = profile_path(state)
    skips = skip_list(state)
    order = STARTER if path == "starter" else FULL
    if path == "starter" and "plan" in skips:
        order = STARTER_NO_PLAN
    order = [p for p in order if p not in skips or p == "start"]

    research_started = (folder / "RESEARCH.md").exists()
    if research_started:
        r = research_step(folder)
        if r:
            return r

    for p in order:
        status = rows.get(p, "not started")
        if done(status):
            continue
        if research_started and p in ("start", "decode", "pick") and not (folder / "STATEMENTS.md").exists():
            continue  # research replaces start's statements, decode and pick when there were no statements
        alts = []
        if p == "verify" and not (folder / "DEMO.md").exists():
            alts.append("/hack:verify --demo (after building: judge what you actually built)")
        if p == "pitch" and (folder / "PLAN.md").exists() and not (folder / "DEMO.md").exists():
            alts.append("/hack:verify --demo (check the built product before pitching)")
        if p == "ideate" and not research_started and path == "full":
            alts.append("/hack:research (talk to real users first)")
        reason = WHY.get(p, "")
        if path == "starter":
            reason += f" (starter step {order.index(p) + 1} of {len(order)})"
        return step(f"/hack:{p}", reason, alts)

    if path == "starter" and not done(rows.get("ship", "")):
        return step("/hack:ship", "all 5 starter steps are done; make the PDF if you want one",
                    ["/hack:pitch --drill (practise judge questions)"])
    if not (folder / "DEMO.md").exists() and (folder / "PLAN.md").exists():
        return step("/hack:verify --demo", "everything is planned and pitched; check what you actually built",
                    ["/hack:pitch --drill"], trial=9)
    if not (folder / "RETRO.md").exists():
        return step("/hack:retro", "all phases are done; after the event, capture what you learned",
                    ["/hack:pitch --drill (one more practice round)"])
    return step("/hack:status", "everything is done. Nice work.")


def main():
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return 0
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    res = next_step(Path(args[0]) if args else Path(".hackathon"))
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False))
    else:
        cost = f" · runs a trial (about {res['agent_runs']} agent runs)" if res["trial"] else ""
        print(f"Next → {res['next']}: {res['reason']}{cost}")
        for a in res["alternatives"]:
            print(f"   or  {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
