#!/usr/bin/env python3
"""Check research mode files against the research-integrity rules.

Usage: python3 research_check.py [.hackathon folder] [--json]

Reads RESEARCH.md, PARTICIPANTS.md and interviews/P00n.md, and reports:
  errors   (exit 1): quotes that don't appear word for word in the cited participant's interview,
           findings without participants, unknown participant IDs, overstated strength,
           generalising from one participant, intent counted as evidence, missing sample or
           recruitment disclosure, problem statements without findings, personal data.
  warnings: illustrative (made-up) interviews cited as evidence, missing contradictions section,
           segments with fewer than 2 interviews, assumptions marked validated on one participant.
"""
import json
import re
import sys
from pathlib import Path

PID = re.compile(r"\bP\d{3}\b")
QUOTE = re.compile(r"[\"“”]([^\"“”]{3,})[\"“”]")
GENERAL = re.compile(r"\b(all|most|everyone|everybody|always|never|nobody|no one|every|majority)\b", re.I)
INTENT = re.compile(r"\b(would use|will use|would pay|will pay|would download|would try|would like|interested in|"
                    r"likes? the idea|wants? an app|would switch|willing to pay)\b", re.I)
PII = [
    (re.compile(r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)"), "a phone number"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "an email address"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "a 12-digit ID number"),
    (re.compile(r"\b(?:a/?c|account)\s*(?:no\.?|number)?\s*[:#]?\s*\d{6,}", re.I), "an account number"),
    (re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), "a PAN number"),
]
STRENGTHS = {"strong", "moderate", "weak"}
SOLUTION = re.compile(r"\b(app|apps|application|platform|chatbot|bot|assistant|dashboard|website|tool|software|AI)\b")


def section(md, title):
    """Text of a '## <n>. Title' or '## Title' section, up to the next '## '."""
    m = re.search(rf"^##\s+(?:\d+\.\s*)?{re.escape(title)}\b.*?$", md, re.M | re.I)
    if not m:
        return None
    rest = md[m.end():]
    nxt = re.search(r"^##\s", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def table(md):
    """Rows of the first Markdown table in md, as dicts keyed by lower-case header."""
    if md is None:
        return []
    lines = [l for l in md.splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return []
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    head = [h.lower() for h in cells(lines[0])]
    rows = []
    for l in lines[2:]:
        c = cells(l)
        if len(c) == len(head) and any(x for x in c):
            rows.append(dict(zip(head, c)))
    return rows


def col(row, *names):
    for n in names:
        for k, v in row.items():
            if k.startswith(n):
                return v
    return ""


def norm(s):
    return " ".join(s.replace("’", "'").replace("‘", "'").split()).lower()


def load_interviews(folder):
    out = {}
    d = folder / "interviews"
    for f in sorted(d.glob("P*.md")) if d.is_dir() else []:
        text = f.read_text(encoding="utf-8")
        meta = {r.get("field", "").lower(): r.get("value", "") for r in table(text)}
        quotes = section(text, "Quotes") or ""
        out[f.stem] = {
            "file": f"interviews/{f.name}",
            "text": text,
            "participant": meta.get("participant", ""),
            "segment": meta.get("segment", ""),
            "source": meta.get("source", "").lower(),
            "quotes": norm(" ".join(QUOTE.findall(quotes))),
            "has_sections": all(section(text, s) is not None for s in
                                ("Quotes", "Past behaviour", "Observations", "Opinions and future intent", "Interpretations")),
        }
    return out


def check(folder):
    folder = Path(folder)
    errors, warnings, info = [], [], {}
    rpath, ppath = folder / "RESEARCH.md", folder / "PARTICIPANTS.md"
    if not rpath.exists():
        return {"errors": [], "warnings": ["No RESEARCH.md: research mode not used."], "info": {}}
    research = rpath.read_text(encoding="utf-8")
    participants = table(ppath.read_text(encoding="utf-8")) if ppath.exists() else []
    if not ppath.exists():
        errors.append("PARTICIPANTS.md is missing.")
    interviews = load_interviews(folder)

    # Participants and interview files
    people = {}
    for r in participants:
        pid = col(r, "id")
        if pid.lower() in ("p00n", "") and not col(r, "segment"):
            continue  # template placeholder row
        if not PID.fullmatch(pid or ""):
            if pid:
                errors.append(f"PARTICIPANTS.md: '{pid}' isn't an ID like P001.")
            continue
        src = col(r, "source").lower() or "field"
        people[pid] = {"segment": col(r, "segment"), "source": src}
        if pid not in interviews:
            errors.append(f"{pid}: listed in PARTICIPANTS.md but interviews/{pid}.md is missing.")
    for pid, iv in interviews.items():
        if pid not in people:
            errors.append(f"{iv['file']}: not listed in PARTICIPANTS.md.")
        if iv["participant"] and iv["participant"] != pid:
            errors.append(f"{iv['file']}: says participant {iv['participant']}, file name says {pid}.")
        if not iv["has_sections"]:
            errors.append(f"{iv['file']}: needs separate Quotes, Past behaviour, Observations, Opinions and future intent, "
                          f"and Interpretations sections.")
        if pid in people and iv["source"] and iv["source"] != people[pid]["source"]:
            errors.append(f"{pid}: source is '{people[pid]['source']}' in PARTICIPANTS.md but '{iv['source']}' in the interview.")
    field = {p for p, v in people.items() if v["source"] == "field"}
    illustrative = {p for p, v in people.items() if v["source"] != "field"}
    info.update(participants=len(people), field=len(field), illustrative=len(illustrative))

    # Personal data anywhere in the research files
    for name, text in [("RESEARCH.md", research), ("PARTICIPANTS.md", ppath.read_text(encoding="utf-8") if ppath.exists() else "")] + \
                      [(iv["file"], iv["text"]) for iv in interviews.values()]:
        for rx, what in PII:
            if rx.search(text):
                errors.append(f"{name}: looks like it contains {what}. Remove it; use participant IDs only.")

    # Findings
    findings = [r for r in table(section(research, "Findings")) if col(r, "finding")]
    info["findings"] = len(findings)
    fids, fstrength = set(), {}
    for r in findings:
        fid = col(r, "#") or "?"
        fids.add(fid)
        text = col(r, "finding")
        pids = sorted(set(PID.findall(col(r, "participants"))))
        strength = col(r, "strength").lower()
        if not text:
            continue
        if not pids:
            errors.append(f"{fid}: cites no participants. Every finding needs participant IDs.")
            continue
        unknown = [p for p in pids if p not in people]
        if unknown:
            errors.append(f"{fid}: cites unknown participant(s) {', '.join(unknown)}.")
        real = [p for p in pids if p in field]
        if strength and strength not in STRENGTHS:
            errors.append(f"{fid}: strength '{strength}' should be strong, moderate or weak.")
        if not real and pids:
            warnings.append(f"{fid}: rests only on illustrative interviews ({', '.join(pids)}). It is not evidence.")
        note = " (illustrative interviews don't count)" if len(real) < len(pids) else ""
        if strength == "strong" and len(real) < 3:
            errors.append(f"{fid}: marked strong with {len(real)} field participant(s){note}. Strong needs 3+.")
        if strength == "moderate" and len(real) < 2:
            errors.append(f"{fid}: marked moderate with {len(real)} field participant(s){note}. Moderate needs 2+; "
                          f"one participant is weak.")
        fstrength[fid] = strength
        if len(pids) == 1 and GENERAL.search(text):
            errors.append(f"{fid}: generalises (\"{GENERAL.search(text).group(0)}\") from one participant.")
        if INTENT.search(text) and strength in ("strong", "moderate"):
            errors.append(f"{fid}: rests on stated intent (\"{INTENT.search(text).group(0)}\"). Intent is weak evidence, "
                          f"not adoption.")
        for q in QUOTE.findall(text):
            if not any(norm(q) in interviews.get(p, {}).get("quotes", "") for p in pids):
                errors.append(f"{fid}: the quote \"{q[:60]}\" isn't in the Quotes section of {', '.join(pids)}. "
                              f"Quote exactly or paraphrase without quotation marks.")

    # Quotes anywhere else in RESEARCH.md that name a participant must also be real
    for line in research.splitlines():
        if line.startswith("|") and "| F" in line[:6]:
            continue  # findings handled above
        pids = PID.findall(line)
        for q in QUOTE.findall(line) if pids else []:
            if not any(norm(q) in interviews.get(p, {}).get("quotes", "") for p in pids):
                errors.append(f"RESEARCH.md: the quote \"{q[:60]}\" is attributed to {', '.join(sorted(set(pids)))} "
                              f"but isn't in their interview Quotes.")

    # Contradictions
    if findings and section(research, "Contradictions") is None:
        errors.append("RESEARCH.md: no Contradictions section. Keep people who differ; don't average them away.")
    elif findings and not table(section(research, "Contradictions")):
        warnings.append("RESEARCH.md: no contradictions recorded. Check whether anyone experienced it differently.")

    # Segments
    seg_counts = {}
    for p in field:
        seg_counts[people[p]["segment"]] = seg_counts.get(people[p]["segment"], 0) + 1
    info["per_segment"] = seg_counts
    for r in table(section(research, "Segments")):
        s = col(r, "segment")
        if s and seg_counts.get(s, 0) < 2:
            warnings.append(f"Segment '{s}': {seg_counts.get(s, 0)} field interview(s). Comparisons need 2+.")

    # Problem statements
    for r in table(section(research, "Problem statements")):
        ps = col(r, "#") or "?"
        if not col(r, "problem"):
            continue
        cited = set(re.findall(r"\bF\d+\b", col(r, "findings")))
        if SOLUTION.search(col(r, "problem")):
            errors.append(f"{ps}: names a solution (\"{SOLUTION.search(col(r, 'problem')).group(0)}\"). A problem statement "
                          f"describes who, situation, need and why, with no product in it.")
        rank = {"weak": 0, "moderate": 1, "strong": 2}
        claimed = col(r, "evidence").lower().split()[0] if col(r, "evidence") else ""
        best = max((rank.get(fstrength.get(f, ""), -1) for f in cited), default=-1)
        if claimed in rank and best >= 0 and rank[claimed] > best:
            errors.append(f"{ps}: evidence '{claimed}' is stronger than its strongest finding.")
        if not cited:
            errors.append(f"{ps}: cites no findings.")
        elif cited - fids:
            errors.append(f"{ps}: cites finding(s) that don't exist: {', '.join(sorted(cited - fids))}.")

    # Limitations: sample size and recruitment
    if findings:
        lim = section(research, "Limitations") or ""
        nums = [int(n) for n in re.findall(r"\b(\d+)\s+participants?\b", lim)]
        if not nums:
            errors.append("Limitations: state the sample size (\"<n> participants\").")
        elif len(field) and nums[0] != len(field):
            errors.append(f"Limitations: says {nums[0]} participants, but PARTICIPANTS.md has {len(field)} field interviews.")
        if not re.search(r"recruit", lim, re.I):
            errors.append("Limitations: say how participants were recruited.")

    # Assumptions validated on one participant
    apath = folder / "ASSUMPTIONS.md"
    if apath.exists():
        for line in apath.read_text(encoding="utf-8").splitlines():
            if line.startswith("|") and re.search(r"\|\s*validated\s*\|", line, re.I):
                pids = set(PID.findall(line))
                if len(pids) == 1:
                    warnings.append(f"ASSUMPTIONS.md: validated on one participant ({pids.pop()}). "
                                    f"Consider 'partly supported'.")

    return {"errors": errors, "warnings": warnings, "info": info}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return 0
    folder = Path(args[0]) if args else Path(".hackathon")
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 2
    res = check(folder)
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        i = res["info"]
        if i:
            per = ", ".join(f"{k or '?'}: {v}" for k, v in i.get("per_segment", {}).items()) or "none"
            print(f"Research: {i.get('field', 0)} field interview(s) ({per}); {i.get('illustrative', 0)} illustrative; "
                  f"{i.get('findings', 0)} finding(s)")
        for e in res["errors"]:
            print(f"  ✗ {e}")
        for w in res["warnings"]:
            print(f"  ⚠ {w}")
        print("Research integrity: OK" if not res["errors"] else f"Research integrity: {len(res['errors'])} error(s)")
    return 1 if res["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
