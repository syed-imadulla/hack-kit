# FLOVA-style research example (illustrative)

> ⚠ **Everything here is made up** to show how `/hack:research` works. No real people were interviewed. The checker treats it accordingly: every finding is **weak** and flagged "not evidence".

The question: *how do people with irregular income manage money between payouts?* The team didn't start with an idea; it started with research.

| File | What it shows |
|---|---|
| [`RESEARCH.md`](.hackathon/RESEARCH.md) | Plan, interview guide, 6 findings with participant IDs, 3 contradictions, a segment comparison, 2 problem statements, limits, and the answer "a new product is not justified yet" |
| [`PARTICIPANTS.md`](.hackathon/PARTICIPANTS.md) | IDs only, 3 segments, all marked `illustrative` |
| [`interviews/`](.hackathon/interviews) | One file per person: quotes, past behaviour, observations, opinions and interpretations kept apart |
| [`USERS.md`](.hackathon/USERS.md) · [`ASSUMPTIONS.md`](.hackathon/ASSUMPTIONS.md) · [`EVIDENCE.md`](.hackathon/EVIDENCE.md) | The handoff: personas citing participants, hypotheses as partly supported or rejected |

Try the checker:
```bash
python3 scripts/research_check.py examples/flova-research-illustrative/.hackathon
```

It reports 0 errors and warns that illustrative interviews aren't evidence. A first-draft synthesis with typical AI mistakes produced **11 errors**: a reworded quote, "most… never" claims, "would use" counted as moderate evidence, a problem statement that named a solution ("AI finance assistant") and no sample size. That draft is described in [`docs/TEST-RUN.md`](../../docs/TEST-RUN.md).
