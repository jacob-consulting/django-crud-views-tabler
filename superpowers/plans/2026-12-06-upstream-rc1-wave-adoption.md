# Upstream rc1 waves adoption Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Bring the theme and the Acme Roasters example up to django-crud-views `main` @ `b6dc4f10`: merge PR #13
(public icon API), fix the example for the #457 rename, and record the dispositions.

**Architecture:** Two PRs in order. PR #13 (already open, upstream's companion to their #464) is re-checked and
squash-merged first; then one adoption PR from `chore/upstream-rc1-adoption` off the updated `main`.

**Tech Stack:** Django, django-crud-views (editable sibling `../django-crud-views`), uv, pytest-xdist, nox, gh,
Playwright (headless Chromium) for the smoke check.

**Spec:** `superpowers/specs/2026-12-06-upstream-rc1-wave-adoption-design.md`

## Global Constraints

- Upstream baseline: `main` @ `b6dc4f10` (previous adoption `6a0fe2ab`). Sibling checkouts are read-only.
- The theme's declared floor stays `django-crud-views (>=0.30)`; no dependency-floor bump.
- `uv.lock` must keep `revision = 5` (local uv 0.12.19 rewrites it as 3).
- No release. #432 and finding 45 stay open; the `.cv-tabler-tree-list .cv-tabler-tree-list` rule stays.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; PR bodies end with
  `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- Test suites always run with `-n auto`.

## Review Focus

- A local database created before this change: `/` and a workflow page (e.g. an order detail) must still load after
  `migrate` applies `crud_views_workflow` 0003 — Task 2 Step 5 runs `migrate` and Task 3 opens workflow pages.
- An icon setting that is a semantic alias to a missing `tabler:` name now warns twice (alias and target) — covered
  by PR #13's `test_semantic_value_uses_public_resolution`; Task 2's `check --fail-level WARNING` proves the example
  has none.
- Upstream's changed JS (`adapters.js`, `formset.js`, `modal.js`, `toggle.js`, `tooltip.js`, `viewset.js`) under
  `window.tabler`: modal, formset add/remove, conditional toggle and toolbar tooltip must work with no console
  errors — Task 3.
- The ordered category up/down actions (the renamed class's only user) must still be permitted for kim/alex —
  covered by the existing `catalog/tests.py`, which currently fails to import and must pass in Task 2.

---

### Task 1: Merge PR #13 (public icon API in the W001 check)

**Files:** none locally (PR #13: `src/crud_views_tabler/checks.py`, `tests/crud_views_tabler/test_public_icon_checks.py`)

- [ ] **Step 1: Re-run the failed jobs**

Run: `gh run rerun --failed $(gh run list --branch agent-phase07-public-icons --workflow tests.yml --limit 1 --json databaseId -q '.[0].databaseId')`
then `gh pr checks 13 --watch`.
Expected: `tests (3.12)` … `tests (3.15)`, `docs`, `lint` all pass. If a test job fails for a reason other than the
missing `get_icon_renderer`, stop and report it.

- [ ] **Step 2: Confirm the private helpers are gone on the PR head**

Run: `gh pr diff 13 | grep -c "_get_renderers\|_icon_str"` — expected only the two `-` lines (output `2`).

- [ ] **Step 3: Squash-merge and update main**

Run: `gh pr merge 13 --squash --delete-branch && git switch main && git pull --ff-only`
Expected: `main` contains the merge; `grep -n get_icon_renderer src/crud_views_tabler/checks.py` matches.

---

### Task 2: Adoption branch — rename, lockfile, full test run

**Files:**
- Modify: `example/catalog/views.py` (import and every use of the ordered permission class)
- Modify: `uv.lock`
- Test: `example/catalog/tests.py` (existing; currently an ImportError)

- [ ] **Step 1: Branch**

Run: `git switch -c chore/upstream-rc1-adoption`. The untracked spec and plan files come along.

- [ ] **Step 2: Watch it fail**

Run: `cd example && uv run pytest catalog/tests.py -q`
Expected: collection error `cannot import name 'OrderedUpDownPermissionRequired' from 'crud_views.lib.views'`.

- [ ] **Step 3: Rename** `OrderedUpDownPermissionRequired` → `OrderedDownViewPermissionRequired` in
  `example/catalog/views.py` (import list and all uses). `git grep OrderedUpDown` must then return nothing.

- [ ] **Step 4: Refresh the lock**

Run: `uv lock`. If `git diff uv.lock` shows `-revision = 5` / `+revision = 3`, restore line 2 to `revision = 5`
and run `uv lock --check` — expected exit 0. Remaining diff: only the sibling's new requires-dist floors.

- [ ] **Step 5: Migrate the local database**

Run: `uv run python example/manage.py migrate` — expected `Applying crud_views_workflow.0003_workflowinfo_verbose_names... OK`
(or "No migrations to apply" on a fresh DB).

- [ ] **Step 6: Full verification**

Run: `task test`, `uv run ruff format --check . && uv run ruff check .`, `uvx nox -s docs`,
`uv run python example/manage.py makemigrations --check --dry-run`.
Expected: theme ≥ 128 + PR #13's 14 cases, shell 36, crispy 36, example 304 passed; check "no issues"; ruff clean;
docs build strict OK; "No changes detected".

- [ ] **Step 7: Commit**

```bash
git add example/catalog/views.py uv.lock
git commit -m "fix(example): rename to OrderedDownViewPermissionRequired (upstream #457); refresh lock"
```

---

### Task 3: Browser smoke check of upstream's changed JavaScript

**Files:** script in the scratchpad only (not committed).

**Interfaces:** consumes the running demo from Task 2 (`uv run python example/manage.py runserver 127.0.0.1:<free port>`).

- [ ] **Step 1: Write a Playwright script** (`uv run --with playwright python <script>`; `playwright install chromium`
  if needed) that logs in as `alex`/`demo`, collects `console` errors and `pageerror`s, and on pages the implementer
  picks from the demo: opens a delete modal and cancels it; adds and removes a line in the order line formset (or a
  cupping score formset); flips a conditional-group toggle; hovers a context-action toolbar button and asserts a
  `.tooltip` appears below it.

- [ ] **Step 2: Run it** — expected: every interaction succeeds and zero console/page errors. Any failure is
  investigated (superpowers:systematic-debugging); an upstream cause becomes a new finding in
  `dev/crud_views_upstream_findings_roastery.md` in Task 4's commit.

---

### Task 4: Record the dispositions, open the PR

**Files:**
- Modify: `dev/crud_views_upstream_status.md` (new section above "Update 2026-12-02")
- Add: `superpowers/specs/2026-12-06-upstream-rc1-wave-adoption-design.md`, this plan
- Modify (only if Task 3 found something): `dev/crud_views_upstream_findings_roastery.md`

- [ ] **Step 1: Write "## Update 2026-12-06: rc1 waves (#450–#465)"** in the style of the 2026-12-02 section: upstream
  `main` at `b6dc4f10`, design link, and one bullet per item of the spec's "What changed upstream" list with its
  disposition (adopted / via PR #13 / no change, with reason), the measured suite counts from Task 2 Step 6, the smoke
  check result from Task 3, and "#432 still open".

- [ ] **Step 2: Commit**

```bash
git add dev/ superpowers/specs/2026-12-06-upstream-rc1-wave-adoption-design.md superpowers/plans/2026-12-06-upstream-rc1-wave-adoption.md
git commit -m "docs: upstream rc1 waves (6a0fe2ab..b6dc4f10) status, design and plan"
```

- [ ] **Step 3: Push and open the PR** (`gh pr create`, title "Adopt upstream rc1 waves (#450–#465)", body: summary
  of dispositions, verification, link to #13), then `gh pr checks --watch`. Expected: all checks green.

- [ ] **Step 4: Update memory** `experimental-navigation-pr10.md` (or a new note linked from it): this adoption,
  upstream baseline `b6dc4f10`, #432 still open.
