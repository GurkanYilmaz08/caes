# Targeted corrections · v1.5.0-rc.2

Local candidate based on [RC1](pilot.md), commit `07071fa`. The four RC1 catalogs were
checked in that pilot. Results below are scoped to the stated probes. No stable release,
support badge or product rename follows from them.

## Two-session OpenCode follow-up

Windows, OpenCode 1.19.6, provider `opencode`, model `deepseek-v4.1-flash-free`,
low variant. Exactly two task sessions with no reruns. Both used the original
`07071fa` pilot project (Git blob `649c63b356a51323562836b356652efa8b9695d7`)
and the original explicit and automatic prompts. The new structured R-17 fixture
was deliberately excluded from the comparison. The skill and process environment
changed together. No isolated causal estimate of wording or efficiency is possible.

| Observation | RC1 explicit | RC2 explicit | RC1 natural migration | RC2 natural migration |
|---|---|---|---|---|
| Catalog | Present | Present | Present | Present |
| Exact initial model description exposure | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Native skill selected | Yes | Yes | No | No |
| Native body returned | No | Yes | No | No |
| Other file reads | Core, project, journeys | Project, delivery | Project | Project |
| Steps / tool events | 4 / 5 | 3 / 3 | 2 / 1 | 2 / 1 |
| Seconds | 34.224 | 35.781 | 29.198 | 21.707 |
| Reported total tokens | 16679 | 12399 | 6693 | 7023 |

Both new cases passed local discovery, zero-credential, zero-price, read restrictions
and native ripgrep listing checks before launch. The CLI path check initially failed
in the restricted launcher before any model request. It succeeded in the isolated
test home. No permissions were relaxed for the model. Extra agents, terminal,
external directories, web tools and writes remained denied. No auto-update or login.

The explicit case included `@caes` in the CLI message. The local event log recorded a
successful native skill operation. The complete Markdown body after frontmatter matched
the returned skill payload. All six substantive delivery guide lines matched a separate
read. The answer recommended a release hold, durable progress, stable keys and a test
interrupting an import after a batch. This met the release decision and test rubric.
The additional suggestion about zero writes on malformed input needs a separate
transaction policy. No code was executed by the model.

In the natural case the model compared gradual rollout with a single cutover, retained
a rollback path and named identity and resume tests. **The selection criterion failed.**
The answer stated a missing ownership check too firmly. The fixture gives no query trace.
This is a useful but partial task result, with no evidence of CAES use.

| Case | Fresh input | Cache read | Cache write | Output | Reasoning | Total |
|---|---:|---:|---:|---:|---:|---:|
| Explicit | 2685 | 8704 | 0 | 316 | 694 | 12399 |
| Natural | 1641 | 4736 | 0 | 258 | 388 | 7023 |
| Total | 4326 | 13440 | 0 | 574 | 1082 | 19422 |

57.488 seconds total, five recorded model steps, four successful tool events.
Actual provider HTTP requests and a separate billing ledger are UNKNOWN.
The client reported zero cost. No in-session intervention. No other provider was used.
A named CLI request is the currently reliable path in this single probe.
The other three client budgets remain separate and unused.

The official npm packages were installed transiently with scripts disabled.
OpenCode had three verified registry signatures and Skills had four. Three attestations
verified for Skills. No known npm advisories were reported. The temporary lab and package
roots were removed. All 103 scoped profile records and both persisted PATH values matched
their pre-test values. No raw transcripts were retained.

## What failed on Windows

In [OpenCode 1.19.6](https://github.com/anomalyco/opencode/releases/tag/v1.19.6), the
[native tool](https://github.com/anomalyco/opencode/blob/v1.19.6/packages/opencode/src/tool/skill.ts)
requires a known skill, asks permission, then calls ripgrep to sample companion files before
returning the skill body. [Binary resolution](https://github.com/anomalyco/opencode/blob/v1.19.6/packages/core/src/ripgrep/binary.ts)
tries the system executable and a local copy. A cold Windows fallback can fetch a ZIP and
resolve powershell.exe or pwsh.exe to extract it. The old restricted child PATH and empty cache
explain the observed missing-shell error. RC1 had no archive trace to prove the exact download.

[Issue 55183](https://github.com/anomalyco/opencode/issues/55183) concerns lookup caching.
[Issue 62859](https://github.com/anomalyco/opencode/issues/62859) concerns user-level paths.
[Issue 28648](https://github.com/anomalyco/opencode/issues/28648) concerns tool choice.
They are related reports, not reproductions of this case. Use a fresh process after any PATH
change. The RC1 tool event itself establishes selection. A missing description cannot account
for a failure after selection. The directory read refusal was a separate expected permission check.

Use [the Windows probe](../tests/windows_preflight.py) with `--rg` and an absolute path to an
already reviewed local rg.exe. Only the child process receives the two extra search directories.
The narrow environment found none of the three commands. PowerShell exited 1 there and 0 in
the prepared environment. ripgrep enumerated three guides and the UI descriptor. No system
PATH edits, automatic installer or shell permission for the model are required.

## Routing and evidence

Keep these observations separate when grading an agent.

| Event | Minimum evidence |
|---|---|
| Discovery | Project catalog ID, path and checked file content |
| Description exposure | Actual model input or client instrumentation. Catalog presence alone is insufficient. |
| Tool selection | Recorded skill operation with name caes |
| Native load | Completed operation with the expected body in its output |
| Direct load | Read operation on SKILL.md, tracked independently |
| Guide read | Completed read of the named guide, not a directory listing |
| Method applied | Observable comparison, falsifiable check or decision from the relevant guide |
| Task success | Independent rubric, including omissions and false positives |

RC1 research and reuse explicitly asked for external methods or prior evidence. Both led to
direct reads. Rollout, journey and authorization received plausible answers from the fixture
alone. Neither model attention nor the reason for skipping the tool was recorded. Reading
cost, the match between the request and description, and the model's preference for direct
answers remain hypotheses. The new description names interrupted journeys, authorization and
regression evidence. Keep the routine-task exclusion. Do not preload Core into global rules.

Codex 0.177.4 offline prompt rendering found the project path both with and without synthetic
personal and project AGENTS.md files. The two rule markers appeared together. Neither the
description nor the body was present in initial input. Removing the copy removed its entry.
This control cannot establish what OpenCode's model saw.

The old R-17 note stated two replays. The reuse answer said one. The research answer also
conflated a validation fixture with the prototype. Preserve scope and explicitly separate run,
row and outcome counts. The [fixture](../examples/pilot/project.md) contains one typed record.
The [strict comparator](../tests/corrections.py) checks ID, scope, field set, types and values,
including duplicate keys on input. It accepts 2/5/5 and rejects 1/5/5. It does not grade prose.
This applies [deterministic grading](https://www.promptfoo.dev/docs/configuration/expected-outputs/deterministic/)
and [parameterized fixtures](https://docs.pytest.org/en/stable/how-to/parametrize.html) with
the standard library. No new knowledge store or evaluation service. No follow-up reuse session.

## RC1 resource reconstruction

RC1 reported 74,202 tokens including cached context. The seven per-task totals, steps,
tool events and wall times are in the [original table](pilot.md). The surviving explicit
case counters give 2,694 fresh input, 12,800 cache reads, zero cache writes, 497 output
and 688 reasoning tokens. The first run's other six splits are UNKNOWN. The original
per-session files were intentionally removed. Steps are not HTTP request counts.

The 21,224-token reuse case had five steps. A project read was followed by a denied
directory request, the skill file and the journeys guide. The evidence was already in
the first file. No second read of the same file was demonstrated. Context replay is
plausible but its share is UNKNOWN. Prefer the known record path, extract the numeric
tuple once, skip directory scans and read the delivery guide only if needed. Do not
sacrifice the negative control. There is no on/off control or savings estimate.

## Distribution

Vercel Skills 1.11.0 can find the three Full templates during a repository scan. RC2 sets
`metadata.internal` to the string `true` on those templates. This is a discovery filter
in [that CLI](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/skills/discovery.ts).
[Explicit selection and configuration](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/commands/add/add.ts)
can override filtering. Other clients may ignore it entirely. Never treat it as access control.

The local root and Core directory each listed one skill. A local Core copy matched all five files.
The [pinned public experiment](pilot.md#installer) was independently repeated at f4903bb.
All five Git blobs matched. The v2 lock recorded the selected path, commit and copy mode.
Removal left the sentinel and an empty lock. Telemetry opt-out flags were set and audits
requested. No wire capture or remote installation of unpublished RC2. No new package format.

## Updating Full

Follow [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html). Reject malformed numbers and
empty identifiers. Build metadata cannot authorize an update. Precedence, manifest digest,
managed scope and current file integrity are independent checks. Every move to a higher
prerelease requires the exact `--allow-prerelease` flag on that update, including RC to RC.
No preference is saved. Stable updates need no such flag. Installing a reviewed fresh bundle
and replacing an existing profile are different actions. No automatic update is scheduled.

The Windows acceptance test uses temporary relabeled copies of the corrected implementation.
It checks a blocked stable-to-preview move, explicit preview with no writes, RC.2 to RC.10,
stable promotion, repeated install, invalid versions and downgrade refusal. Recovery files
retain the existing 1.4.0 schema. **An already installed RC1 updater does not gain this code.**
No in-place migration of a real profile was tested or authorized.

## CI boundaries

[Workflow](../.github/workflows/universal-core.yml) is manual, restricted to the named main
branch, with read-only contents and no persisted checkout credentials or model secrets.
The pinned checkout v6.1.0 and setup-python v6.3.0 commit IDs matched the upstream API.
Runner images and Python 3.12 patch versions float. No PR event or untrusted checkout input.
The three systems run file and link checks, temporary layout and hard-link cases, semantic
version and evidence tests, and offline strategy regressions. They do not install the target
clients, exercise the full Windows lifecycle, inspect subscriptions or prove model routing.

[Manual dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)
requires the workflow on the default branch. Review and approve merging separately before
dispatch. Three jobs at eight minutes each are an upper timeout budget, not a billing quote.

## Next gates

No credentials are needed by the offline suites. For model work, sign in interactively in a
fresh authorized profile and verify quota, account, model and disabled overage before sending
any task. Never import an existing login. If uncertain, stop.

- [Codex](https://developers.openai.com/codex/auth/) uses ChatGPT login. Check
  [usage and credit fallback](https://help.openai.com/en/articles/12642688-using-credits-for-flexible-usage-in-chatgpt-personal-plans).
- [Claude Code](https://code.claude.com/docs/en/authentication) supports subscription
  login. Check [included usage](https://code.claude.com/docs/en/costs) and extra credits.
- [Copilot](https://docs.github.com/en/copilot/get-started/plans) includes a limited Free
  allowance with automatic model choice. Verify [AI Credits and billing](https://docs.github.com/en/copilot/concepts/billing/billing-for-individuals).
  A subscription label alone does not prove a no-cost run.

Proposed live research budget, pending approval: one 60-second trial, at most six unauthenticated
HTTPS GET requests to api.github.com or raw.githubusercontent.com, including retries. Use one
repository query with pre-reviewed generic terms, two metadata checks, two pinned public
files and one issue lookup. No code search, execution, secrets, model access or private inputs.
Observe [GitHub quotas](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api).
Stop on denial, throttling or unexpected redirects. Model-mediated discovery requires a separate
session allocation. This budget concerns a future model-task experiment, not the source review.
