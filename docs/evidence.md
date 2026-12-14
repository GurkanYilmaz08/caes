# Evidence and open questions

## Reproduce offline

On Windows with [Full prerequisites](install.md) run `python -I -B tests/acceptance.py` from a reviewed checkout. The test creates temporary profiles and never registers tasks. Inspect [the regression cases](../full/Operations/scripts/test_strategy.py) and [the input](../examples/reader.json). No benchmark in this release invoked a new model.

| 14 December 2026 · Windows, Python 3.12.1, Git 2.49.0, Codex CLI 0.177.4 | Observed |
|---|---|
| Official skill-creator quick validator | Core and three Full skills accepted. Static checks only |
| Core | Fresh project copy, references and retirement checked. CLI debug prompt-input listed the project skill path and a separate CODEX_HOME skill path. The body and journey reference were absent from initial input |
| Discovery caveat | An early search for the full description missed the listed path. A simulated personal home did not expose the skill. Prefer project scope for reproduction |
| Full | Preview with no profile write, install with a space and non-ASCII path, second install zero changes, 12 pinned files, three skills and eight roles visible in debug input |
| Recovery | Preserved existing config, instructions, unrelated skill and plugin. Altered guide detected, removal refused, restored, verified and uninstalled. Failure injected after seven writes rolled back. Altered package rejected |
| Safety | No registered schedule in the clean profile. Empty security data remains unknown. Public research without the flag is refused |
| Regression | Both checks in verify succeeded. One covers time boundaries and idempotence, the other includes 13 strategy tests. All 512 directed three-node graphs with a single designated anchor were compared with independent forward traversal |
| Product | Required missing backup blocked the gate. Reader review count changed from 4 to 2 to 0. None of these counts measures satisfaction |

The reader check compares reachability with the actions visible at completion. Add **index** to A’s end_view. Then change the second visit’s destination to **b**. The test verifies both transitions. A user might still have lost their scroll position. Unknown observations must stay unknown.

## Live discovery, separate from offline tests

Unauthenticated GitHub, reviewed generic terms, medium budget per attempt. Results drift over time.

| Query | Result |
|---|---|
| architecture decision records | PARTIAL. 45 matches, stopped after 3 requests with a network or format error. Root cause unresolved |
| statecharts | BLOCKED. One HTTP 403 with search quota exhausted |
| pytest-cov | REVIEW after quota reset. 7 matches, 21 requests, two candidates with five sample categories each, no reported request errors. Integration remained NOT_APPROVED |

The last result checks discovery, not method superiority or installation safety. The interactive workflow and scheduled adapter have separate limits.

## Historical observations from earlier builds

These are aggregate observations. No private traces are distributed. They are not measurements of this release.

- **Origin.** A path-only check accepted all 11 paths in both a build and a deployed observation of one site. An independently supplied origin exposed 11 mismatches in each. These are related samples. The synthetic regression changes hosts, redirects, indexing and metadata.
- **Phase 4.** Four runs in A–B–B–A order, seven synthetic questions per run, same model and medium effort, no helpers. Both variants achieved 18/18 per run. Old instructions totaled 45,824 tokens in 22.203 s, revised instructions 43,795 in 23.047 s. Both may have had shared global CAES context. Two error events per response were not diagnosed. Character counts are separate. No clean stock-Codex comparison or statistical advantage follows.
- **Delegation.** Separate low-effort exercise with two synthetic sets. Direct execution totaled 40,103 tokens and 8.77 s. Delegation used 246,913 main plus 166,678 helper tokens, totaling 413,591 in 53.48 s. Both scored 8/8. Helper model settings and some failed preparation costs were unavailable. These totals cover the completed comparisons only.
- **Windows scheduling.** Earlier controlled real triggers used 10/12, 10/40 and 1/40 requests for security, radar and review. Five conditional security responses and one review response returned HTTP 304. This does not validate registration on another machine.
- **Discovery by an agent.** One historical isolated reviewer found two accessibility candidates and discussed alternatives. No estimate of recall, general autonomy or current routing reliability follows.

## Still open

Live automatic selection and conditional reading by an independent model, clean comparison against stock Codex, unrestricted project generalization, Linux, macOS, plugin directory behavior, hosted CI and fresh Windows task registration have not been verified for this release.
