# vault-tools

Free upkeep for Markdown vaults in private GitHub repos. Python 3 standard library only. No AI, no paid services, zero Claude usage.

## Layout in a vault repo
Copy `scripts/brain_tools.py` to `scripts/` and the files in `workflows/` to `.github/workflows/`.

## Script: `scripts/brain_tools.py <command> <vault-root>`
- `index` rebuilds `00-index.md` (one group per top-level folder, archive last, inbox skipped).
- `check` validates front matter, links, duplicate stems and secrets. Exits non-zero on errors. Warns on duplicate aliases and active notes not updated for 90 days. Secret findings show file and line only, never the value.
- `stkit` (for the st-kit repo): fails on phone numbers, emails, thousand-separated amounts and, with `--names file`, listed names.
- `archive` moves `done` notes untouched for 30+ days into `archive/`, sets status `archived`, rebuilds the index.
- `changelog --since <rev>` prepends `YYYY-MM-DD — subject` lines (newest first) to `changelog.md`, skipping `[bot]` commits.
- `health` writes `health-report.md` (stale notes, broken links, duplicates, warnings).

Run locally: `python3 scripts/brain_tools.py check .`

## Workflows
- `brain-upkeep.yml`: on push to main touching .md files, or manual. Runs check (fails on errors), then index, changelog, archive, and commits `[bot] upkeep`. Skips when the head commit starts with `[bot]`.
- `brain-weekly.yml`: Sunday 01:00 UTC (08:00 Jakarta). Commits `[bot] weekly health`. If repo secret `NTFY_TOPIC` is set, sends a content-free ping to ntfy.sh.
- `stkit-guard.yml`: on push and pull request. Names come from repo secret `STKIT_NAMES`, written to a temp file at run time and never committed.

## Cost
All of this costs zero Claude usage. Private repos get a free monthly allowance of GitHub Actions minutes; each job takes seconds.
