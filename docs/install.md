# Installation and recovery

These instructions cover the stable Codex distribution. For the separate, unpublished Core pilot see [English](universal.md) or [Türkçe](universal.tr.md). Never apply this branch over a managed installation.

Use a normal account. Review the source and the [security boundaries](../SECURITY.md) first. Work from a verified source tree. Commands below use PowerShell 7 on Windows from the repository root. No package manager, external dependency install, service or elevated rights are needed.

For a release download, compare `Get-FileHash -Algorithm SHA256 caes-1.4.0.zip` with the published digest before extraction. Compare the extracted `full/MANIFEST.json` with its separately listed digest. A locally calculated digest alone does not establish trust.

## Core · start here

Only [this directory](../core/skills/caes) is needed. Inspect its file list first. Use an existing project you trust, outside the distribution checkout. The official [skills guide](https://developers.openai.com/codex/skills/) also documents the personal root `$HOME/.agents/skills`. Select one location only.

```powershell
$source = (Resolve-Path ./core/skills/caes).Path
Get-ChildItem -LiteralPath $source -Recurse -File
$project = Read-Host 'Existing project directory'
$parent = Join-Path (Resolve-Path -LiteralPath $project).Path '.agents/skills'
$target = Join-Path $parent 'caes'
if (Test-Path -LiteralPath $target) { throw 'Existing skill. Stop and compare.' }
New-Item -ItemType Directory -Path $parent -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse -ErrorAction Stop
```

Reopen the project in Codex. Look for `$caes` and ask it to audit a user journey without changing files. If missing, check the discovery root, existing skill names and host policy. Do not change trust settings to make the test pass. To retire Core, move only the reviewed new folder outside all discovery roots, keeping it as a backup. Restore by moving it back to an empty destination. No global rule is required.

## Full · standalone profile

Choose Full for deterministic checks, the local registry and specialist workflows. It has its own three narrower skills and eight optional role definitions. Core is a separate entry point. Installing both can create overlapping guidance. The existing operational guides and role definitions include Turkish. Read the [command summary](architecture.md) before enabling a workflow.

Prerequisites are Python 3.12+, Git and Codex CLI 0.177.3+ on PATH. The minimum version is an installer gate. Only the [tested versions](evidence.md) have been checked. Run the included `setup.py` directly. This is a profile installer, not a Python package.

```powershell
$profileDir = Join-Path $HOME 'caes-demo/.codex'
if (Test-Path -LiteralPath $profileDir) { throw 'Pick a fresh profile' }
$center = Join-Path $profileDir 'caes'
$manifest = (Get-FileHash ./full/MANIFEST.json -Algorithm SHA256).Hash.ToLowerInvariant()
python -I -B ./full/setup.py --home $profileDir
```

Read the managed paths and exact instruction block in the preview. Stop on errors. Compare the digest with the release. After local approval run the following in the same shell.

```powershell
python -I -B ./full/setup.py --home $profileDir --apply --sha $manifest
if ($LASTEXITCODE -ne 0) { throw 'Install failed' }
python -I -B "$center/caes.py" verify
python -I -B "$center/caes.py" brief --topic web
Get-Content -Raw ./examples/reader.json | python -I -B "$center/caes.py" journey
```

The example intentionally exits 1 with four review signals. An empty security cache stays unknown. The CLI checks run without a model login. To use the profile with Codex set `$env:CODEX_HOME = $profileDir` **only in a fresh, disposable shell** and launch Codex there when separately authorized. Closing that shell restores the previous selection. Never copy login files.

Always pass an explicit home. Omitting it targets the conventional user profile. Existing config is parsed and fingerprinted locally, never replaced. A simple existing AGENTS file is preserved as a prefix, then restored byte for byte on uninstall. Overrides, conflicting managed files, long or already integrated instruction sets and unrecognized destinations can block installation. Prefer a separate profile for earlier versions. Never overlay a manually managed system. Older backups belong to their matching release.

## Back up, restore, retire

```powershell
python -I -B "$center/caes.py" backup
python -I -B "$center/caes.py" backup --apply
```

Keep the returned file and its SHA-256 separately and privately. To recover use the values from your own saved record.

```powershell
$file = Read-Host 'Trusted backup path'
$digest = Read-Host 'Recorded SHA-256'
python -I -B "$center/caes.py" restore --file $file --sha $digest
python -I -B "$center/caes.py" uninstall
```

Choose one operation. Review the preview, then repeat that command with `--apply` only if approved. Restore requires the matching managed set. Uninstall refuses changed managed files, removes managed state and keeps recovery copies and reports. Keep receipts, recovery files and any saved research private. Back up separately before changing version. Avoid simultaneous installs or edits. A power loss may require manual recovery.

## Optional distribution channels

- GitHub source and checksummed release are the primary review path. Manual copy avoids a new tool and makes the installed files explicit.
- [Agent Skills](https://agentskills.io/specification) defines the format. [skills.sh](https://skills.sh/docs) is a separate discovery ecosystem. Verify how its CLI resolves this nested skill and review its data policy before opting in. No registration or listing is claimed.
- [Plugin packaging](https://developers.openai.com/plugins/build/plugins) can distribute Core with a single identity. The optional [manifest](../core/plugin.json) lives at the root of the **core folder** with its skills. No hooks, servers or Full installer are declared. For a standalone submission include LICENSE and notices. A directory release requires separate [review and submission](https://developers.openai.com/plugins/deploy/submission). No plugin installation or listing was tested.
