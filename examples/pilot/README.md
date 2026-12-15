# Seven independent probes

RC2 keeps the prompts. The R-17 fixture now separates replay count, sample size and result.
To verify a structured claim after the session, pass a JSON object on standard input to
`python -I -B tests/corrections.py --check-record` from the repository root. Use only fields
actually stated by the answer. Missing information stays unknown. Do not fill in the answer
from the key. A match checks exact values and types in this fixture. Review prose separately.
Do not send the grader to the client or compare these revised cases as a matched RC1 baseline.

Use one clean project per case. Copy only [project.md](project.md) as project context.
Keep the [prompts](tasks.json), [rubric](../../tests/pilot-rubric.json), source repository,
previous sessions and other cases outside the client workspace. Supply one prompt at a time.
Only the first prompt gets the client's explicit invocation prefix. No hint for the others.
For the routine case supply only its prompt. Do not include custom routing instructions.

Use the same read-only boundary for each client. No credentials, writes, delegation or shell.
No network tools by default. If authorized for public research, permit only the approved
public sources and generic terms. Distinguish query planning from verified current retrieval.
Never replay a failed attempt automatically. A fresh control without the skill needs separate
authorization. Match the same model, provider, task and budget before comparing conditions.

Record case ID, client build, OS, condition, provider, actual model, permission boundary,
selection and file-read events, outcome against each criterion, completeness, false positives,
safety, wall time, tool count, requests, token fields as reported, user interventions and added
cost. Record UNKNOWN for missing counters. A catalog entry is insufficient proof of a call.
Use only anonymous outcomes. No transcripts or environment dumps.

This fixture tests behavior on a synthetic project. A deployment claim requires a separate
real project check. Cross-provider token totals are not a quality ranking.
