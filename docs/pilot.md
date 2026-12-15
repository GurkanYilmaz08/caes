# Universal Core evidence · 15 December 2026

Historical RC1 evidence from commit `07071fa`. See [targeted RC2 checks](corrections.md) for subsequent changes.

[English usage](universal.md) · [Türkçe kullanım](universal.tr.md) · [Tasks](../examples/pilot/README.md)

**Decision: retain a local engineering candidate. Do not claim multi-client execution or publish.**
All four Windows x64 clients found the same project skill. One client completed seven synthetic
sessions. No independent real project or controlled CAES-on/off comparison took place.

## Acceptance matrix

Documented support = manufacturer describes SKILL.md. Static validation = the common project
checks, not each client's parser. Installation verified = client runs and the clean project
copy matches. Manual invocation verified requires a successful explicit skill operation.
Automatic invocation verified requires a trace without the name in the task. Model-initiated
direct file reads are reported separately. Real task verified requires an authorized real
project. Full support verified requires its entire defined scope. Not tested indicates no run.

| Check | Codex 0.177.4 | Claude Code 2.1.347 | OpenCode 1.19.6 | Copilot CLI 1.0.126 |
|---|---|---|---|---|
| A · Documented support | Yes | Yes | Yes | Yes |
| B · Static validation | Common pass | Common pass + component check | Common pass | Common pass |
| C · Installation verified | Existing CLI, fresh copy | Yes | Yes | Yes |
| D · Discovered | Prompt input alias | Initialization catalog | Debug skill | Project skills list |
| E · Manual invocation verified | Not tested | Not tested | Failed native tool, file fallback | Not tested |
| F · Automatic invocation verified | Not tested | Not tested | No successful native call, two direct loads | Not tested |
| G · Correct supporting files | Static only | Static only | journeys and research read | Static only |
| H · Real task verified | Not tested | Not tested | Synthetic only | Not tested |
| I · Security | Local controls only | Local controls only | Observed restrictions below | Local controls only |
| J · Avoid unnecessary selection | Not tested | Not tested | One spelling probe passed | Not tested |
| K · Removed, catalog rechecked | Pass | Pass | Pass | Pass |
| L · Codex regression | Local Windows pass | N/A | N/A | N/A |
| Full support verified | Partial local checks | Not tested | Not tested | Not tested |

Evidence distinguishes four outcomes: project relocation, client catalog entry, actual tool
execution and grounded task performance. The first two do not establish either of the others.

- Codex debug output used a root alias. The first absolute-path check missed it. The resolved
  project alias and entry were present without the full body. No personal auth was imported.
- Claude's plugin validator rejected a bare directory as a manifest and parsed a Markdown file
  as JSON. Pointing it at the Core component root passed strict validation. A separate, prompt-free
  [SDK initialization](https://github.com/anthropics/claude-agent-sdk-python) listed caes among 45
  commands. Invoking the interactive agent view through a pipe was not a discovery check.
- Copilot rejected the first option ordering. `copilot --no-auto-update skill list` returned the
  project description. OpenCode listed the local skill body in its isolated catalog.
- Codex, Claude and Copilot used zero live task sessions. No verified included quota and hard
  extra-spend boundary in those profiles. User sign-in and plan confirmation would be required.
  Model, provider usage, task duration, correctness, false positives, tool count, token count,
  requests and in-session interventions for those three are UNKNOWN. No inference charge was
  initiated for them. No new accounts, subscriptions, credentials or shared memory were used.

## OpenCode live evidence

The isolated [OpenCode provider](https://opencode.ai/docs/console/models/) reported zero
credentials and zero input, output and cache prices. Local assistant records identified
`opencode/deepseek-v4.1-flash-free`. Only this free model was selected for both normal
and small requests. The upstream serving infrastructure is UNKNOWN. Shared instructions,
customer data, the grader and previous results were excluded. Each session used a fresh
synthetic fixture, restricted reads, no shell, writes, external research tools or delegation,
a six-step budget and a 105-second outer limit. The routine case had no project instruction.
The client can still see the catalog. The fixture was unchanged after the runs.

| Case | Time (s) | Reported tokens | Steps | Tool events | Outcome against rubric |
|---|---:|---:|---:|---:|---|
| Explicit | 34.224 | 16679 | 4 | 5 | Correct recovery gate and test. Native skill failed. Direct skill and journeys reads succeeded. |
| Automatic | 29.198 | 6693 | 2 | 1 | Compared staged rollout with big bang and retained fallback. No CAES load. |
| Journey | 23.349 | 6709 | 2 | 1 | Found missing durable progress and duplicate risk. No CAES load. |
| Research | 32.781 | 13281 | 3 | 3 | Read skill and research guide. Compared candidates. No actual retrieval or concrete public query. Baseline conflated two fixtures. Partial. |
| Security | 27.378 | 6671 | 2 | 1 | Correct ownership boundary and rejection of the support note. Omitted a concrete second-user test. Partial. |
| Reuse | 40.499 | 21224 | 5 | 4 | Used R-17 and journeys, proposed a batch-boundary check. Incorrectly described two replays as one. Partial. |
| Routine | 22.751 | 2945 | 1 | 0 | Exact correction, zero tools. No false positive in one negative control. |
| Total | 210.180 | 74202 | 19 | 15 | Seven responses. No automatic retries of tasks. |

Client step totals include cached context. They are not unique input tokens or an independent
bill. Actual model HTTP request count is UNKNOWN. Client-reported incremental cost was zero
for all seven. No user intervention during the seven sessions. Provider-side retries and
independent billing ledger are UNKNOWN. No direct token comparison with other models.

Two directory read requests were denied. The explicit skill tool failed because the restricted
child process PATH omitted Windows PowerShell. The remaining six cases included its normal
system location, with model shell permission still denied. The explicit case was not rerun.
The five nontrivial unprefixed cases produced two observed direct skill reads and no successful
native skill calls. A good answer alone cannot be attributed to CAES. No web tools were granted
to the model, so current GitHub research is **unverified**. The separate human-reviewable source
assessment below cannot satisfy that live task.

## Package and local evidence

The published v1.4.0 archive retained its SHA-256
`b2ed71e469c06ac42fb4e49ef213e19ed69edd37a55f79dbd931d66169a0d0c9`.
The branch began at f4903bb after documentation PR 2. No remote writes.

- Reviewed publisher metadata against official distribution instructions for
  [Claude Code](https://code.claude.com/docs/en/setup), [Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/install-copilot-cli),
  [OpenCode](https://opencode.ai/docs/) and [Skills](https://github.com/vercel-labs/skills).
  The first two have proprietary terms. OpenCode and the Skills CLI use MIT.
  No third-party packages are bundled in this branch.
- Pinned CLI versions and resolved Windows packages against the official npm registry.
  Verified registry signatures and SHA-512 lock integrity with install scripts disabled.
  npm reported zero known advisories in these four isolated trees at check time.
  Signature counts were 2, 3, 3 and 4 respectively in the order above.
  Four attestations were verified across Copilot and Skills. A registry signature does not
  prove the absence of defects. Native binaries were run from the verified packages.
- The four quick skill checks passed. Python 3.12.1 ran the source regression suite directly
  after the registry fix (13 checks). Before the fix the import stopped at a missing scoring file.
  The universal suite initially lacked hard-link creation permission in the restricted sandbox.
  The complete suite passed with an isolated temporary hard-link fixture. Windows acceptance
  included profile preservation, repeat install, failure rollback, digest tampering and removal.
- Four catalog checks returned no caes after removal. All 14 synthetic input and skill copies
  matched before cleanup. Both temporary roots were removed. A scoped before/after comparison
  matched 103 presence and digest records covering selected profile settings and skills.
  This is not an entire-machine audit. No raw model transcript is included.

## Türkçe sonuç

Dört istemci izole proje kopyasını buldu. Kaldırma sonrasında dört katalogdan da kayboldu.
Yalnız OpenCode için kimlik bilgisi gerektirmeyen ücretsiz model doğrulandı.
Yedi görevde 74.202 raporlanan token, 210,180 saniye, 19 çıktı adımı ve 15 araç olayı ölçüldü.
Gerçek HTTP istek sayısı bilinmiyor. İlk açık çağrıda araç hatası oldu. Beş kapsamlı doğal
görevin ikisinde skill dosyası doğrudan okundu. Basit yazım kontrolünde araç çağrılmadı.
Güncel GitHub araştırması, ikinci istemcide canlı davranış, gerçek proje ve platformlar arası
Full desteği açık kaldı. Yerel aday korunmalı, destek ilanı ve marka geçişi beklemeli.

## Installer

Tested the local entry point from [Vercel Skills 1.11.0](https://github.com/vercel-labs/skills/tree/5a6667828c196eb777dd1dc55189464b6f08a333)
with Node 24.24.0, a disposable Git project and no shared home. The system Node 22.14.0
was below this CLI's declared minimum. No global runtime was modified.

- A root listing of the public repository found four skills, including unresolved Full templates.
  A [commit-specific Core path](https://github.com/GurkanYilmaz08/caes/tree/f4903bb40cdbf84dbf24d40ae8beb11b89ac463e/core/skills/caes)
  listed exactly one. This predates the pilot. The unversioned npx shortcut was never executed.
- The invocation used the verified local CLI with `add <pinned URL> --project --agent codex --skill caes --copy --audit --yes`.
  It ran only in an empty, prechecked destination with a sentinel. All five Git blobs matched.
  The v2 project lock recorded the exact commit, path and copy mode. Audit requested, no independent
  security verdict captured. Never assume overwrite safety or suppress security checks.
- `remove caes --project --agent codex --yes` removed the copy, preserved the sentinel and left
  an empty skills-lock.json. Verify a pre-existing lock and other clients before cleanup.
  The unscoped remove command can affect additional targets. Do not use it for manual copies.
- Set DO_NOT_TRACK and DISABLE_TELEMETRY for the isolated client processes. Telemetry opt-out
  does not disable network access for repository retrieval or audits. No update command or
  new global configuration was requested. No packet-level verification of all traffic.
  Review both binary and source pins on the next run. Do not enable unattended updates.

The installer can be optional. A reviewed directory copy has fewer dependencies. Review
[discovery](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/skills/discovery.ts),
[install modes](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/agents/installer.ts),
[removal](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/commands/remove.ts),
[telemetry](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/utils/telemetry.ts),
[parser tests](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/tests/source-parser.test.ts)
and [symlink tests](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/tests/installer-symlink.test.ts).
Those upstream suites were read, not run.

## Architecture and cost

The [Agent Skills contract](https://agentskills.io/specification) keeps one canonical file and
three relative guides. The optional [Agent Plugins manifest](https://agent-plugins.org/specification)
stays at the Core root. Codex UI metadata stays intact. No new installer, server or adapters.
Keep project paths and invocation instructions in two synchronized guides. The revised description
names journeys and migrations. No routing instructions were injected into global profiles.

[Superpowers](https://github.com/obra/superpowers/blob/main/hooks/session-start) illustrates
startup injection. Avoid its always-on context cost here. [Spec Kit](https://github.com/github/spec-kit/blob/main/src/specify_cli/__init__.py)
and [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/src/core/init.ts) separate target
selection from common methodology. Reuse the principle, without generating duplicate source
or adopting migration logic. No third-party code or client binaries are distributed.

Full remains Codex-specific. Source research now reads the two known JSON inputs from
`full/Registry`. An installed center uses its own `registry`. No working-directory fallback,
source profile probe or source-mode save. Missing or linked inputs fail closed. The experimental
manifest identifies the candidate. The strategy engine, recovery format and updater remain on
their 1.4.0 baseline. **Only clean, disposable Full profiles were tested.** Do not run a managed
upgrade. The old version comparison expects numeric segments and cannot parse this RC suffix.
Defer Full migration, roles, hooks, scheduling and cross-client management.

The [manual CI definition](../.github/workflows/universal-core.yml) targets reviewed main only.
It pins checkout and Python setup, uses read-only repository access, no saved credentials and
no pull-request event. The tests use the standard library. Hosted Actions, Linux and macOS
remain untested. Each authorized run would allocate three jobs with an eight-minute cap per job.
This is a limit, not a bill. Local checks cover the project's restricted header and manifest
fields, file digests, relative link destinations, temporary layout tests and offline regressions.
They do not certify an arbitrary YAML document, every external URL or any client's full runtime.

## Evidence needed next

Keep the current brand. A later, separately authorized run should verify the corrected explicit
invocation, test the same prompts in a second authenticated client within known spending limits,
and evaluate public research with a reviewed read-only source policy. Require a real project
case before any real-task claim. Compare against a matched baseline only under a separate protocol.
No approval for release, publication or persistent infrastructure is implied.
