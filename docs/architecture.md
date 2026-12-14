# How CAES makes a decision

Core provides scoped instructions and three references. Full retains the existing engineering center, with new deployment-specific paths resolved at setup. Its profile contains three skills, one instruction block and eight optional role files. It does not spawn eight processes. The diagrams show decisions, including human steps. Only the checks and data operations described below are implemented in code.

## Task lifecycle

```mermaid
flowchart LR
  A[User objective] --> B[Strategic analysis] --> C[Opportunity discovery]
  C --> D[Adaptive organization] --> E[Research] --> F[Reasoning]
  F --> G[Authorized implementation] --> H[Verification] --> I[Learning] --> J[Evolution]
  H -->|Failed control| F
```

For a routine change skip the exploratory path. Pick an observable outcome, protect the known-good path and report the result. For larger work the smallest useful product question is often what the user must do immediately after success.

## Capability acquisition

```mermaid
flowchart TD
  D[Discovery] --> E[Evaluation] --> S[Security and license review]
  S --> T[Isolated testing] --> A[Approval] --> I[Integration]
  I --> U[Real usage] --> V[Verification] --> K[Knowledge]
  S -->|Unresolved| H[Hold or reject]
  V -->|Regression| R[Rollback and reassess]
```

Discovery returns candidates. A recorded transition is a planning control. Human approval and actual integration are separate. No external code is activated by a score. The registry tracks lifecycle and evidence fields. Real usage requires independent project evidence.

## Continuous improvement

```mermaid
flowchart LR
  R[Technology Radar] --> Q[Candidate queue] --> T[Relevant task]
  T --> E[Technical evaluation] --> A[Capability acquisition]
  A --> P[Project contribution] --> L[Verified learning]
  L -->|Expiry or changed version| E
```

A saved radar run can supply candidates to a later brief. An opportunity belongs in a task only when the decision might change. Give the affected flow, difference, risk, expected outcome, evidence and adoption status. An agent must actually read and evaluate the brief. Scheduling and outbound notifications are off by default.

## Organization and budget

```mermaid
flowchart TD
  G[Goal and risk] --> P[Select perspectives]
  P --> W[Work packages and dependencies] --> O[One writer per file]
  O --> Z[Integration and acceptance]
  G --> C{Known and bounded?}
  C -->|Yes| S[One executor and a direct check]
  C -->|No| B[Load focused context and valid prior evidence]
  B --> X{Material gap?}
  X -->|Yes| Y[Approved bounded research or independent review]
  X -->|No| S
```

Architecture, development, diagnostics, innovation, knowledge, research, security/quality and verification are available role definitions. A database migration may need recovery and compatibility perspectives in the same executor. A UX investigation may need accessibility and customer support perspectives with no extra model call. Add a reviewer only for a separable question with enough expected value. Record total tokens including retries and helpers if metered. Mark missing counts unknown. Stop on sufficient evidence, exhausted budget or a blocking risk.

## Full commands

From the installed center prefix commands with `python -I -B caes.py`. See the [Turkish reference](../full/OPERATIONS.md) and [fixtures](../full/Operations/scripts/test_strategy.py).

| Command | Implemented behavior | Limit |
|---|---|---|
| brief, knowledge, candidates | Filter local lessons, queue and findings. Two pinned methods expire after 30 days | No automatic learning from conversations |
| journey | Checks graph reachability, incomplete observations, exit visibility and observed returns | Takes supplied JSON. Does not operate a browser |
| origin | Compares evidence to an independently supplied HTTPS origin and routes | No crawling or ranking measurement |
| product | Weighs supplied goals and observations with blocking and unknown states | No inferred market value |
| inventory, status, doctor, verify | Registry, operational state, integrity and bundled tests | Presence is distinct from host authorization |
| security, radar, review | Previews advisory checks, discovery and review. With approved --public fetch public data, with --save retain results | Five npm packages for Security Watch. No access to private projects |
| backup, restore, uninstall, update | Managed profile operations with preview and explicit application | Review migrations separately. Updates require the same target set |
| schedule | Read-only status | No registration during setup |

For a local capability decision run `python -I -B scripts/research.py plan --novel`. The separate network mode requires authorization, for example `python -I -B scripts/research.py run --public --novel --public-terms "state machine testing"`. Read-only public samples include selected source, license and test bytes. No clone or execution. Simple routing makes no discovery calls. Medium caps discovery at two repositories and 26 calls, complex at three and 40. Check incomplete results and rate limits. ETags belong to the feed cache. Do not treat an old advisory response as a fresh safety verdict.

The [Windows adapter](../full/Operations/Windows/windows.ps1) and period policy are optional source for a separately reviewed deployment. The adapter assumes an interactive standard user, a compatible PowerShell, UTC+3 Istanbul policy and an operator-provided window, interpreter and file pins. No active window, identifiers, registration recipe or task history is distributed. Keep it off unless local timing, executable identity, permissions, end date and removal have been separately validated.
