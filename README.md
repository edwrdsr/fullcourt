# FullCourt

FullCourt is an independent cybersecurity prototype for continuous control assurance in live sports and entertainment. Its scope includes collecting timestamped evidence, tracking risk findings, verifying remediation, and reporting control posture.

## Phase 1

The command-line entry point displays help. The policy catalog defines the first two controls. GitHub collection, evaluation, SQLite persistence, and remediation are planned for later phases.

```powershell
.\.venv\Scripts\python.exe -B .\main.py --help
.\.venv\Scripts\python.exe -B -m pytest -p no:cacheprovider
```

The following are expected outcomes based on the manually observed branch rules for `edwrdsr/fullcourt-sandbox` on `main`.

| Control | Expected outcome | Manual observation |
| --- | --- | --- |
| FC-001 Required pull request approval | `PASS` | The `pull_request` rule requires one approving review. |
| FC-002 Required CI status checks | `FAIL` | The response did not include a `required_status_checks` rule. |

## Planned architecture

1. `main.py` will coordinate the assessment for the configured repository and branch. `.env.example` documents the settings for future phases.
2. `collectors/github.py` will read GitHub branch rules. `engine/evidence.py` will represent those observations with their source and collection time.
3. `engine/evaluator.py` will apply the definitions in `policies/controls.yaml` to the evidence and produce `PASS`, `FAIL`, or `UNKNOWN`. An API failure yields `UNKNOWN` when the required evidence is unavailable.
4. `database/storage.py` will use `database/schema.sql` to preserve evidence and assessment history in SQLite for reporting and later remediation verification.

Keeping GitHub access, policy decisions, and persistence separate lets the evaluator be tested with recorded evidence. GitHub access defaults to read-only, and external writes require explicit authorization. The future interface will use flat surfaces, scoreboard-style metrics, and compact tables in the broadcast operations style specified in `AGENTS.md`.
