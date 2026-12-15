[English](README.md) · [Türkçe](README.tr.md)

<img src="docs/caes.svg" width="72" alt="CAES">

# CAES — Codex Autonomous Engineering System

*Don't just execute. Discover, reason, improve and evolve.*

**Stable v1.4.0** · [MIT](LICENSE) · [Windows isolated tests](docs/evidence.md) · Hosted CI unverified

[Universal Core v1.5.0-rc.2 pilot](docs/universal.md) · [Targeted checks](docs/corrections.md) · [RC1 baseline](docs/pilot.md) · Unreleased.

CAES is an independent, community-led engineering project for Codex. It is not affiliated with, endorsed by or supported by OpenAI.

**Every link works. Can the reader get back to the task they started?** A link checker can miss that question. CAES helps an engineering agent identify what the user is trying to achieve, compare alternatives, and turn the most consequential assumption into a test. It combines reusable workflows with optional local software. The underlying model stays unchanged.

[Quick start](#quick-start) · [Installation](docs/install.md) · [Architecture](docs/architecture.md) · [Examples](examples/README.md) · [Evidence](docs/evidence.md) · [Challenge the design](docs/first-discussion.md)

## Your first request in Codex

After installation, paste one of these into Codex chat.

- **Core** · `$caes How can a user resume an interrupted import? Suggest one missing step and one test.`
- **Full** · `$caes-research Suggest two GitHub queries for CSV validation. Stop before going online.`
- **Natural request** · “Could restarting an import create duplicates? Review without editing files.”

Full alone does not install `$caes`. Automatic skill selection in an independent model session remains unverified.

[16 copyable prompts](examples/prompts.md) · [GitHub research guide](docs/github-research.md)

## Try the problem first

In our [two-guide example](examples/reader.json), each page has an exit. At the bottom, each guide points to the other. A single return control always leads to the index. A user who came from the other guide may have lost their place.

| Change to the same example | Review signals | Confirmed missing routes |
|---|---:|---:|
| Original | 4 | 0 |
| Show the index at the end of guide A | 2 | 0 |
| Also return to the actual entry point | 0 | 0 |

A link labeled “All guides” might be doing exactly what it promises. A control labeled “Return to my results” sets a different expectation. The [acceptance test](tests/acceptance.py) measures the change in signals. Deciding which behavior is right still requires user evidence.

## Quick start

Choose one entry point. Core works independently. Full includes its own specialist workflows.

| | [Core](core/skills/caes/SKILL.md) | [Full](full/OPERATIONS.md) |
|---|---|---|
| Best for | First audit or design decision | Repeatable checks and local operations |
| Install | Copy the caes skill folder | Preview and approve a separate profile |
| Requirements | A compatible skill host | Windows tested, Python 3.12+, Git and Codex CLI |
| Included | One skill and three focused references | Three skills, eight role definitions, CLI, registry, playbooks and knowledge |
| Background jobs | None | Off by default |

**Core.** Review and copy `core/skills/caes` into a trusted project's `.agents/skills/caes`. Stop if that name already exists. Reopen the project.

**Full.** From a reviewed checkout, preview an isolated profile with PowerShell.

```powershell
python -I -B ./full/setup.py --home (Join-Path $HOME 'caes-demo/.codex')
```

Follow the [install and recovery guide](docs/install.md) to compare digests, apply, verify, back up or uninstall. Run `python -I -B tests/acceptance.py` to exercise temporary profiles without adopting one. Existing Full playbooks and role prompts include Turkish.

## What happens during a task?

1. **Define the objective.** Name the user, the next action and the cost of failure. Look for missing capabilities, incomplete journeys and modernization opportunities.
2. **Choose the work.** Select relevant perspectives and order independent work packages. Keep one executor by default. Eight available roles do not imply eight model calls.
3. **Resolve uncertainty.** Reuse valid lessons. Compare the current product, contemporary alternatives and a small local change on the same criteria. With permission, research current docs and GitHub by problem. Review security and licensing before adoption.
4. **Implement within scope.** Preserve a working baseline and recovery plan. Verify the product-specific outcome with a negative control.
5. **Learn selectively.** Save an authorized, anonymous lesson with a recheck condition. Surface a candidate again when a relevant task can test it. A project result is stronger evidence than a catalog entry.

See the [five architecture flows](docs/architecture.md) and [ten scenarios](examples/README.md).

## What works today?

| Layer | What it does |
|---|---|
| Executable in Full | Checks origin, journeys, product gates, integrity and rollback. Queries public metadata on demand. Supports Technology Radar, Security Watch, candidate review and scoped briefs |
| Guided by skills and playbooks | Strategic analysis, competitor comparison, design critique, adaptive organization, evidence review, learning and error prevention. Results depend on the host and observations |
| Open research | Reliable discovery in unseen projects, independent automatic routing, advanced UX evaluation and cost comparisons against stock Codex |

## Safety and cost

Start offline. Use focused context, prior evidence, conditional requests and bounded research instead of cloning every repository. Stop once evidence settles the decision. Count retries and helper usage where measured. Never trade a missed regression for a smaller prompt.

CAES adds no telemetry. Public research requires authorization. Treat remote content as data. Discovery grants no installation, execution or scheduling rights. Keep profiles, recovery files and logs private. [Security policy](SECURITY.md).

## Evidence and limits

Windows acceptance includes clean installation, recovery after a simulated failure and all 512 directed graphs on three nodes. The [evidence report](docs/evidence.md) includes partial and blocked network attempts and explains why older token results cannot establish superiority over standard Codex. No live model session was used to validate this release. Linux, macOS and directory publication remain unverified.

## Help us find a bad assumption

[What would you remove first?](docs/first-discussion.md) Share an anonymized counterexample, a better method or a repeatable benchmark. Start with [Contributing](CONTRIBUTING.md), the [issue templates](.github/ISSUE_TEMPLATE) and our [code of conduct](CODE_OF_CONDUCT.md).

[Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [License](LICENSE) · [Acknowledgements and third-party notices](THIRD_PARTY_NOTICES.md)

Thanks to the maintainers of Pstack, MADR, XState and the wider skills community for making engineering decisions and test methods open to scrutiny.
