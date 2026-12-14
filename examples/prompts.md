[English](prompts.md) · [Türkçe](prompts.tr.md) · [Installation](../docs/install.md) · [GitHub research guide](../docs/github-research.md)

# Prompts for Codex

After installation, paste one block into **Codex chat**. Adapt the goal, access boundary and expected evidence. For a simple edit, just ask for the change.

| Installation | Which name should I use? |
|---|---|
| [Core](../core/skills/caes/SKILL.md) | `$caes` for product reviews, comparisons and risky migrations |
| [Full](../full/Core/profile/AGENTS.md) | `$caes-research` for discovery and selection, `$caes-diagnostics` for faults, `$caes-verification` for outcomes and regressions |

Full alone does not install `$caes`. For examples starting with Core, substitute the Full name shown below each heading. With Core alone, remove the specialist name from Full examples and ask in natural language. Core does not include the specialist files or local utilities. If a skill is missing, check the active profile and install location.

**Explicit invocation** · Core

```text
$caes How could a user resume an interrupted import? Identify the riskiest step and propose an acceptance test. Stay read-only.
```

**Natural request** · No skill name

```text
Could resuming an interrupted import create duplicate records? Review the flow and give me a test case. Do not change files.
```

[Codex](https://developers.openai.com/codex/skills/) can choose a skill from its description. The [v1.4.0 checks](../docs/evidence.md) confirmed visibility. Automatic selection and conditional reading of references in an independent model session remain unverified. Name the skill when you need a particular workflow.

Network access, package installation, extra model sessions and persistent changes still require appropriate permission. If evidence is missing, ask for observations and assumptions separately.

## 1. Audit an existing project

Core · For Full replace the first word with `$caes-research`

```text
$caes Audit this project read-only. Map its users, dependencies and critical data flows. Trace one important flow from entry to storage and recovery. Rank the three largest gaps across reliability, usability and maintenance. For each, cite a file or observation, impact, uncertainty and the smallest reproducible test.
```

## 2. Build from scratch

Core · For Full replace the first word with `$caes-research`

```text
$caes Build a small equipment booking demo in a new empty folder using the existing runtime and synthetic data. First define who can reserve an item and how overlapping bookings should behave. Implement one complete flow, test a conflict and document how to run it. Stop before installing packages or deploying.
```

## 3. Discover a missing capability

Core · For Full replace the first word with `$caes-research`

```text
$caes A warehouse can receive a shipment but sometimes only half the items arrive. Trace what the operator can do next. Identify one missing capability and one case where it would be unnecessary. Separate observed behavior from assumptions. Propose a test before adding a feature.
```

## 4. Modernize a UI

Core · For Full replace the first word with `$caes-research`

```text
$caes Review the appointment picker on a narrow screen and with a keyboard. Compare the current flow with an inline calendar. Include unavailable dates, errors and focus after cancellation. Recommend the smallest change and a task-completion measure. Mark any view you could not inspect.
```

## 5. Research GitHub dynamically

Full · [GitHub research guide](../docs/github-research.md)

```text
$caes-research We need to catch malformed CSV rows before import. Check existing tools first. Derive two public GitHub queries from the failure and show their filters. If authorized, inspect a small sample including a low-star candidate. Compare license, maintenance, evidence and local alternatives. State what was actually checked. Do not install or run third-party code.
```

## 6. Compare architectures

Core · For Full replace the first word with `$caes-research`

```text
$caes Compare the current database-backed job queue with a dedicated broker for bursty image processing. Hold durability and recovery targets constant. Include operational burden, failure modes and migration cost. Which measured workload would reverse your recommendation?
```

## 7. Acquire expertise

Full

```text
$caes-research We need expertise in time-zone handling for recurring events. Identify what we already know, a reliable primary source to check and a small exercise covering skipped and repeated local times. Specify the passing criteria and the evidence needed before reuse. Report the skill as unverified until tested.
```

## 8. Diagnose Windows

Full

```text
$caes-diagnostics On this authorized Windows test machine an application opens slowly after sign-in. Compare a cold start with a later launch. Use read-only observations to distinguish disk contention from initialization work. Summarize evidence without raw logs. Change no services, startup items or policies.
```

## 9. Diagnose a Linux service

Full

```text
$caes-diagnostics A Linux worker falls behind each morning. Using only authorized read-only metrics, align queue depth, CPU throttling and database wait time over the same interval. Rank possible causes and identify the next discriminating observation. Do not restart anything or request elevated access.
```

## 10. Review security controls

Full

```text
$caes-verification Review our documented log-redaction policy against the local tests. Using only fake values, propose a failing example and a useful message that should remain visible. Report coverage gaps and the minimum regression check. Keep production logs and credentials out of the review.
```

## 11. Improve performance

Full

```text
$caes-verification Compare the baseline and proposed report generator on the same synthetic input. Separate warm-up from repeated measurements. Check output equality, latency and peak memory. State the sample size, variability and rollback threshold. If the benchmark cannot run, provide the procedure and mark results unknown.
```

## 12. Reduce token use

Full

```text
$caes-verification Review the supplied anonymized task summaries. Compare matched tasks only. Count retries and helpers once, report missing totals and check acceptance failures. Recommend one context reduction and a quality guardrail. Do not infer tokens from characters or start new sessions.
```

## 13. Research competing products

Core · For Full replace the first word with `$caes-research`

```text
$caes Compare how two current scheduling products handle a cancelled appointment. Use authorized public documentation, date each observation and distinguish advertised behavior from hands-on evidence. Propose one original improvement for a small clinic and a way to measure its value.
```

## 14. Organize delivery

Core · For Full replace the first word with `$caes-research`

```text
$caes Plan a migration from a nightly import to incremental updates. Identify the necessary perspectives, dependencies and acceptance evidence. Give each work package one owner, a rollback point and a stop condition. Use one executor and flag any review that genuinely needs independence. Do not start agents.
```

## 15. Learn from a failure

Full

```text
$caes-verification A fixed rounding bug returned after a library upgrade. Read the supplied before-and-after tests. Draft one anonymous lesson with the triggering condition, evidence, regression case and expiry rule. Identify what must be retested for another project. Do not persist it yet.
```

## 16. Evaluate a new method

Full

```text
$caes-research Our example-based tests miss edge cases in date ranges. Compare property-based testing with extending our current cases using current primary sources if authorized. Design a small, reversible trial with the same failure seeds and review budget. Define when to adopt, defer or reject the method.
```
