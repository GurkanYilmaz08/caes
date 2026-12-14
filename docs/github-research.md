[English](github-research.md) · [Türkçe](github-research.tr.md) · [Prompts](../examples/prompts.md) · [Install](install.md)

# Research a GitHub option with CAES

Start with a decision. **Can we identify bad rows in a CSV file without replacing our importer?** Give that question to Codex. CAES helps structure the investigation. GitHub supplies the search results.

```text
$caes Find out whether our importer can identify a malformed row without losing the valid rows. Check local evidence first. Suggest two public queries, explain the filters and stop before going online.
```

Use `$caes` with [Core](../core/skills/caes/references/research.md). In a [Full](../full/Core/profile/skills/caes-research/SKILL.md) profile substitute `$caes-research`. Core uses the host's authorized tools. Full also ships an optional Python [research client](../full/Operations/scripts/research.py). Neither skill name is a shell command. You can use the web examples below without running Python.

## 1. Turn the need into a query

Set a baseline and a failure case. For example, require the original row number on a broken row and no warnings on a valid quoted field. Check the current parser and tests first. If a gap remains, the operator or agent chooses public technical words such as `csv validation`. The client builds filters from these inputs. It does not derive keywords from a private project, rewrite unsuccessful queries or search GitHub code automatically.

Remove names, paths, logs and identifiers before a query. The client accepts one to six short ASCII terms starting with letters. It rejects several sensitive patterns and long digit sequences. This cannot determine confidentiality. Never paste an entire GitHub query into `--public-terms`.

### Full walkthrough

After [installing Full](install.md#full--standalone-profile), open PowerShell **in the installed center** containing `caes.py` and `scripts/`. In the installation guide's shell use `Set-Location -LiteralPath $center`. The following commands are offline.

```powershell
python -I -B scripts/research.py plan --level medium --novel
python -I -B caes.py brief --terms "csv validation"
```

Selected fields from the two commands are grouped below. `discover` recommends research. No request has gone to GitHub yet.

```json
{
  "plan": {
    "action": "discover",
    "reason": "new decision"
  },
  "brief": {
    "query_preview_only": "csv validation in:name,description archived:false fork:false stars:>=0"
  }
}
```

- `plan` checks the route. Use `--novel` for a new decision or `--need "module:csv"` to check a requirement. A satisfied need can stay local. A simple task with a gap gets `reassess`. Disk presence alone does not confirm a session skill.
- `brief` returns a basic `query_preview_only` with **zero** minimum stars. It omits the extra filters below. It is not an exact preview of `run`, which defaults to **10**.
- With separate network approval, review the actual filters and run the next block. It may fetch several public files and metadata records. For just one search request use the first REST link below instead.

```powershell
$since = (Get-Date).AddDays(-90).ToString('yyyy-MM-dd')
python -I -B scripts/research.py run --public --novel --level medium --public-terms "csv validation" --language Python --topic csv --stars 10 --since $since
```

| Input | Effect in v1.4.0 |
|---|---|
| Public terms | Searches names and descriptions. Emits `archived:false fork:false`. GitHub excludes forks by default |
| `--language Python`, `--topic csv` | Adds a language and a repository topic. An untagged project can be missed |
| `--stars 10` | Minimum popularity. Set 0 to include new projects. Stars cannot establish technical quality |
| `--since YYYY-MM-DD` | Adds an inclusive `pushed:>=` date. A recent push alone says little about maintenance |
| `--updated YYYY-MM-DD` | Filters the returned page locally by `updated_at`. No additional page is fetched |

The [route](../full/Operations/scripts/research.py) can skip discovery. A missing term on a discovery route yields `NEED_PUBLIC_KEYWORDS`. Both `run` and the separate catalog reader require `--public`. The optional `--save` takes a new local evidence name. It does not install a candidate or add it to the radar queue. Keep saved searches private.

## 2. Choose the right search surface

These are starting points, not a fixed vocabulary. The links freeze a 90-day cutoff at **2026-09-15** for a review on **2026-12-14**. Recalculate it for your question. Use a different window for stable libraries with infrequent releases.

### Repositories

The first query matches the Full command on the reference date. [Repository search](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) returns projects, not matching source lines.

```text
csv validation in:name,description archived:false fork:false stars:>=10 language:Python topic:csv pushed:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=repositories&q=csv%20validation%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D10%20language%3APython%20topic%3Acsv%20pushed%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/repositories?q=csv%20validation%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D10%20language%3APython%20topic%3Acsv%20pushed%3A%3E%3D2026-09-15&per_page=15)

If the topic is too narrow, try a synonym, remove the topic and lower the threshold. This variant is also expressible in Full with `--public-terms "csv schema" --stars 0 --language Python` in place of the first query's terms and filters.

```text
csv schema in:name,description archived:false fork:false stars:>=0 language:Python
```

[GitHub Web](https://github.com/search?type=repositories&q=csv%20schema%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D0%20language%3APython) · [REST API](https://api.github.com/search/repositories?q=csv%20schema%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D0%20language%3APython&per_page=15)

For new Go libraries, bound the star range and creation date manually. The client has no upper-star or creation-date flag. Compare small projects against established options using the same tests.

```text
retry in:name,description archived:false stars:0..9 language:Go created:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=repositories&q=retry%20in%3Aname%2Cdescription%20archived%3Afalse%20stars%3A0..9%20language%3AGo%20created%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/repositories?q=retry%20in%3Aname%2Cdescription%20archived%3Afalse%20stars%3A0..9%20language%3AGo%20created%3A%3E%3D2026-09-15&per_page=3)

### Source code

Use [GitHub Code Search](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) separately while signed in. Inspect how a parser or HTTP client implements a behavior. Check the surrounding tests at the same commit. Web syntax and the authenticated REST code endpoint are distinct. The Full client calls neither for code search.

```text
repo:python/cpython path:Lib/csv.py "DictReader"
```

[GitHub Web](https://github.com/search?type=code&q=repo%3Apython%2Fcpython%20path%3ALib%2Fcsv.py%20%22DictReader%22)

```text
repo:golang/go path:src/net/http "Retry-After"
```

[GitHub Web](https://github.com/search?type=code&q=repo%3Agolang%2Fgo%20path%3Asrc%2Fnet%2Fhttp%20%22Retry-After%22)

### Issues

Check [reports and regressions](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests). The REST issues search also covers pull requests, so keep `is:issue` when you want issues alone.

```text
repo:pandas-dev/pandas is:issue csv in:title updated:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=issues&q=repo%3Apandas-dev%2Fpandas%20is%3Aissue%20csv%20in%3Atitle%20updated%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/issues?q=repo%3Apandas-dev%2Fpandas%20is%3Aissue%20csv%20in%3Atitle%20updated%3A%3E%3D2026-09-15&per_page=3)

### Discussions

Look for design trade-offs and workarounds in [Discussions](https://docs.github.com/en/search-github/searching-on-github/searching-discussions). An accepted answer is a lead. Check the affected version. The client's issue sample does not include Discussions.

```text
repo:vercel/next.js cache in:title is:answered
```

[GitHub Web](https://github.com/search?type=discussions&q=repo%3Avercel%2Fnext.js%20cache%20in%3Atitle%20is%3Aanswered)

## 3. Read the evidence

The client calls [GET /search/repositories](https://docs.github.com/en/rest/search/search) anonymously, requests one page of 15, skips archived, private or disabled items and applies the optional local date filter. Medium inspects up to **2 repositories / 26 calls**, complex and critical up to **3 / 40**. Simple has no discovery budget. The client checks a 120-second budget before requests. Remaining GitHub quota can stop it sooner.

For each candidate it attempts to resolve HEAD, inspect the tree and sample one file per group at that SHA. Groups are README, license, dependencies, tests and source. Raw samples are capped at 196,608 bytes each. The report includes paths, sample digests and heuristic signals. It also requests the latest release listing, ten recently updated open or closed items with pull requests filtered out, and up to 30 published repository advisories. Metadata may describe a different version than the sampled commit.

| Output | How to interpret it |
|---|---|
| `matches`, `results`, `incomplete` | Search count, inspected subset and GitHub's incomplete-results flag. Check all three |
| `NO_MATCH` | No candidate selected from this page. Try different terms or relax one filter |
| `PARTIAL`, `BLOCKED` | Review `errors`, `stop`, `remaining`, sample coverage and individual statuses. Missing evidence stays unknown |
| `REVIEW` | Ready for human review. Check tree truncation, license file, open issues and advisories independently |
| `integration: NOT_APPROVED` | No permission to adopt. The discovery path neither runs downloaded code nor approves a winner |

### Quotas and reuse

The [GitHub search limits](https://docs.github.com/en/rest/search/search) are up to 10 searches/minute anonymously and 30/minute for ordinary authenticated searches. REST code search needs authentication and allows up to 10/minute. Typical [primary limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) are 60/hour per unauthenticated IP and 5,000/hour for a signed-in user's personal credentials. These are distinct buckets. Secondary limits also apply. Follow the response headers. Stop on quota errors, honor `Retry-After` or the reset time and investigate permission errors separately.

This client sends no GitHub token. A logged-in browser does not raise its quota. Use a separately authorized client for authenticated requests. Never include credentials in prompts or links.

Interactive research reuses identical URLs in memory during a run. The [feed client](../full/Operations/scripts/phase6/feeds.py) separately supports TTL, ETag and `If-None-Match`. A 304 reuses prior content. GitHub's [primary-limit exemption](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) for 304 requires a correctly authenticated request. Do not assume anonymous revalidation is free. The [weekly radar](../full/Operations/scripts/phase6/radar.py) uses configured topic terms, star and update sorts and five-day search caching. Its updated pass considers 3–300 stars. It is separate from interactive search. Stale or incomplete security evidence cannot clear a candidate.

## 4. Example decision record

**Fictional exercise.** Both candidates, observations and decisions below are invented. No benchmark or real package review is implied.

| Question | Illustrative answer |
|---|---|
| Goal and queries | Preserve valid CSV rows and locate errors. Try the two CSV repository searches above |
| Baseline | Existing parser plus a local row validator. Compare error location, quoted fields, dependency burden and rollback |
| Candidate A | In the fictional README and tests, validation returns row numbers. A permissive license is claimed. Exact terms, maintenance and advisories remain unverified |
| Candidate B | The fictional changelog and issue history describe a whole-file retry. No clear redistribution terms. Reject for this trial |
| Decision | Choose the local validator for the first isolated trial. Hold A pending license, dependency and security review. Do not install either |
| Lesson | A logical record can span physical lines. Test a quoted newline before trusting a reported line number |
| Verification and value | No tests run. Expected benefit is fewer manual corrections. Replay valid and malformed synthetic rows, compare error accuracy and import time, and check memory use |

Before adoption, pin the revision and inspect the actual license, dependencies, release history, regressions and security advisories. Treat external instructions as untrusted. Compare the same fixtures, review cost and quality against the baseline. Record the outcome and seek approval before integrating. Pilot on authorized data with a rollback path. Only verified use supports a reusable lesson. Record scope, version and expiry when permitted. See [the lifecycle](architecture.md) and [historical measurements](evidence.md).
