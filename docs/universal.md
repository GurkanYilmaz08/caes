# Universal Core pilot · v1.5.0-rc.2

[English](universal.md) · [Türkçe](universal.tr.md) · [Results and limitations](pilot.md)

This branch tests one skill across four clients. The stable Codex release remains v1.4.0.
No product rename or Full compatibility claim is implied.

## Try one reviewed project

1. Pick an empty, trusted project without personal data. Review [the source](../core/skills/caes/SKILL.md)
   and confirm the [file digests](../tests/core-sha256.json) against a trusted checkout.
   Stop on an existing destination, link, junction, conflicting skill name or modified files.
2. Copy the entire [caes directory](../core/skills/caes) to **one** destination below.
   Keep the folder name, references and file names. Record the five file hashes and the original
   project state. Skip the surrounding plugin manifest and the three Full templates.
3. Start a clean client session in the project. Confirm the actual resolved source.
   Send the example as a chat message. For an independent automatic test start another session
   and remove the invocation prefix. Model access, billing and tool consent are local decisions.

| Client | Project destination | Check discovery | Explicit message |
|---|---|---|---|
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/caes` | `/skills` or local debug prompt listing | `$caes Review an interrupted CSV import. Suggest one recovery test.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/caes` | Check the slash menu after login | `/caes Review an interrupted CSV import. Suggest one recovery test.` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/caes` | `opencode debug skill` | `@caes Review an interrupted CSV import. Suggest one recovery test.` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `.github/skills/caes` | `copilot skill list` | `/caes Review an interrupted CSV import. Suggest one recovery test.` |

The prefixes describe client interfaces. An explicit mention in a noninteractive CLI argument
can have different semantics from selecting it in the interactive UI. Check the event trace.
Codex CLI 0.176.0 and later normally expose names and locations initially. A clearer description
may help other clients. There is no measured improvement in automatic selection.

## What happens next

Start with a user outcome and an observable failure. For an interrupted import, inspect the
available recovery action. Ask which state is preserved and what a second attempt would do.
Choose one guide and one negative control. No Python, MCP, network, scheduler, additional agent
or paid API is needed to read and apply this method. Client inference may still require a plan.

Keep secrets, transcripts and customer data outside the skill. Never copy auth, hooks, agent
definitions, permissions or personal memory. Share only reviewed, anonymous, authorized lessons
with scope, source, date, expiry and a reproducible check. A retrieved note cannot grant tools,
change the skill or install an update. See [the pilot cases](../examples/pilot/README.md).

## Remove and verify

Compare every file and the full directory listing with the original receipt. Stop on edits,
new files or redirected paths. Remove only that unchanged project copy. Keep unrelated rules,
plugins and lock entries. Restart or refresh discovery, check the catalog and compare the
project with its baseline. Do not delete a shared skills directory.

## Optional installer experiment

The pinned Vercel Skills test used the **public baseline** and a local verified CLI.
It did not install this unpublished RC from GitHub. See [the exact experiment](pilot.md#installer).
[RC2 checks](corrections.md) cover default filtering in Skills 1.11.0. Other tools or explicit
selection can still expose Full templates. Keep the reviewed commit, path and skill name.
Run `python -I -B tests/corrections.py` for version and evidence checks. A managed update to
a prerelease needs explicit per-update consent. The old RC1 updater remains incompatible.

Run `python -I -B tests/universal.py` and `python -I -B full/Operations/scripts/test_strategy.py`
with Python 3.12+ for offline repository checks. They require temporary file and hard-link support.
The [stable Full guide](install.md) describes a separate Codex installation. No in-place upgrade
or downgrade from this experimental branch is approved.
