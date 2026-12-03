---
id: 5
date: 2026-12-03
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: debugging
---
## Prompt summary
Same 'Continue' turn: the assistant debugged its own tests and the CSP draft.

## Exact prompt
```text
Continue
```

## Complete response
```text
Findings while debugging:
1) T-14 contained 'or True' assertions that could never fail -> made strict (T-14 PASS with real assertion).
2) With a draft Content-Security-Policy default-src 'none', the runner crashed with IndexError because an AssertionError had an empty message -> runner fixed to record repr(e).
3) After the fix the draft CSP run showed 12 of 24 checks failing (scripts, CSS and images blocked); the corrected CSP passed 24 of 24. Evidence: docs/evidence/csp_experiment.txt.
```

## Output used
The fixed runner and the corrected CSP.

## Problems found
Weak test assertions; runner crash on empty assertion message; over-strict CSP.

## Changes made
Edited docs/evidence/run_checks.py and src/index.html.

## Verification sources
docs/evidence/csp_experiment.txt, docs/evidence/results.json (24 of 24 PASS).
