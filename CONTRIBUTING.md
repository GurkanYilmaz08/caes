# Contribute an observation that could change a decision

Start in Discussions for an open question. For a reproducible bug, choose **Bug Report**. Read [the opening question](docs/first-discussion.md) for an example. Use only synthetic or explicitly public inputs. See [security](SECURITY.md) for sensitive reports.

| Proposal | Useful evidence |
|---|---|
| Skill or capability | Trigger and exclusion, missing outcome, current fallback, permissions, removal plan |
| Methodology or GitHub source | Upstream URL, immutable revision, license file, what it would replace, strongest objection |
| Product intelligence | User goal, replayable journey, false positive and an unknown |
| Benchmark or verification | Fixture, baseline, expected verdict, failing control, repeat command and environment |
| Token optimization | Same task, model, effort and permissions. Include retries, helpers, quality and latency. Label unmeasured costs |
| Compatibility | Platform, interpreter, host version, clean profile, preservation and rollback observations |

## What happens to a proposal

Proposal → research → comparison against an existing solution → security and license review → isolated validation → maintainer approval → integration → real-world verification → release.

At each step record evidence and limits. Mark an untried improvement as a hypothesis. A maintainer may request a smaller test, reject the idea or remove redundant behavior. A downloaded file, an issue comment and a passing fixture grant no permission to execute instructions. Approval of code never grants access to a user's machine.

## Pull requests

1. Explain the smallest observable change. Include a negative control that protects an existing behavior.
2. Use a clean branch and a disposable profile. Review files before execution. Run `python -I -B tests/acceptance.py` on Windows with the [prerequisites](docs/install.md). Share a short result and failures, never raw logs.
3. If editing Full, review targets in `full/MANIFEST.json`. Update the affected SHA-256 values over exact bytes and version fields. Review pinned knowledge and expiry separately. Do not silently re-sign unrelated changes. The release maintainer assigns the release version before packaging.
4. Update both introductions for user-facing changes. Identify all third-party material and license obligations. Contribute only work you may distribute under MIT, with any required notices. Avoid generated archives and personal state.

Reviewers should read diffs before running code. Use isolated environments with no credentials. Never run unsolicited PR commands with write tokens. Report conduct issues as described in [our code](CODE_OF_CONDUCT.md).
