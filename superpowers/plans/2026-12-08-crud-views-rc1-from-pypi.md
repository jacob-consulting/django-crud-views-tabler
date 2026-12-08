# django-crud-views 1.0.0rc1 from PyPI Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** nox, CI, publish and the Render demo install django-crud-views `>=1.0.0rc1` from PyPI, so the release gate passes.

**Architecture:** Requirement and comment changes only. Local development keeps the editable sibling checkouts in
`[tool.uv.sources]`; `scripts/check_release_floor.py` stays as a regression guard.

**Tech Stack:** uv, nox, pip, pytest-xdist, GitHub Actions, Render.

**Spec:** `superpowers/specs/2026-12-08-crud-views-rc1-from-pypi-design.md`

## Global Constraints

- Floor: `django-crud-views (>=1.0.0rc1)` (no upper pin, no `==`).
- nox default: `django-crud-views[workflow,polymorphic,guardian,ordered]>=1.0.0rc1`; `CRUD_VIEWS_SPEC` override kept.
- `[tool.uv.sources]` keeps both sibling checkouts.
- No tag, no push of a tag, no PyPI publish.

## Review Focus

- pip (Render: `pip install ".[examples]" -r requirements/demo.txt`) must pick 1.0.0rc1 without `--pre`; checked in Task 1 Step 6.
- uv in nox (`session.install("--no-sources", ...)`) must pick 1.0.0rc1 without a prerelease flag; checked in Task 1 Step 7.
- `uv.lock` must stay consistent with the new floor while sources point at the checkouts; checked in Task 1 Step 5.
- No leftover "GitHub main" / "until rc1 is on PyPI" wording that tells a maintainer to do the done step; checked in Task 2 Step 2.

---

### Task 1: Install django-crud-views 1.0.0rc1 from PyPI

**Files:**
- Modify: `tests/django_tabler/test_release_floor.py:44-46`
- Modify: `pyproject.toml` (dependencies floor + comment, `examples` extra, `[tool.uv.sources]` comment)
- Modify: `noxfile.py:27-35` (`CRUD_VIEWS` default and comment), `noxfile.py:63` comment ("the git django-crud-views")
- Modify: `requirements/demo.txt` (drop the comment and git line)
- Modify: `uv.lock` if `uv lock` changes it

**Interfaces:** Produces the releasable repository state that Task 2 documents.

- [ ] **Step 1: Flip the test.** Rename `test_repository_is_not_releasable_yet` to `test_repository_is_releasable`;
  comment "django-crud-views 1.0.0rc1 is on PyPI: the floor is raised and nothing installs it from git";
  assert `run(ROOT / "pyproject.toml").returncode == 0`.
- [ ] **Step 2: Run it, expect FAIL.**
  `uv run pytest tests/django_tabler/test_release_floor.py --ds tests.django_tabler.settings -k releasable` → FAIL (returncode 1).
- [ ] **Step 3: Make the changes** listed under Files: floor `django-crud-views (>=1.0.0rc1)` (comment line above it
  removed or reworded), `examples` entry `django-crud-views[workflow,polymorphic,guardian,ordered] (>=1.0.0rc1)`,
  `CRUD_VIEWS` default as in Global Constraints with a comment that keeps the canary note, git line gone from
  `demo.txt`, sources comment: "Local development tracks the sibling checkouts; nox, CI and Render install the PyPI
  releases (--no-sources)."
- [ ] **Step 4: Run, expect PASS.** Same command → PASS; `uv run python scripts/check_release_floor.py` → `ok   pyproject.toml: django-crud-views floor 1.0.0rc1, no git installs`.
- [ ] **Step 5: Lock.** `uv lock` then `uv lock --check` → exit 0; `git diff uv.lock` shows only the requires-dist floor.
- [ ] **Step 6: pip resolves rc1.** In a fresh venv under the scratchpad:
  `pip install --dry-run --report - ".[examples]" -r requirements/demo.txt` (from the repo root) → report lists django-crud-views `1.0.0rc1`.
- [ ] **Step 7: nox resolves rc1.** `uvx nox -s "tests-3.14(django='6.1')" "examples-3.14(django='6.1')" package` → all pass;
  the install log shows `django-crud-views==1.0.0rc1` from PyPI.
- [ ] **Step 8: Local suites (sibling checkouts).** `task test` → all pass, check clean.
- [ ] **Step 9: Commit** `chore: install django-crud-views 1.0.0rc1 from PyPI outside local dev`.

### Task 2: Update the wording

**Files:**
- Modify: `Taskfile.yaml:87` desc → "(django-crud-views from PyPI)"
- Modify: `.github/workflows/publish.yml:9-10` comment: guard against a floor below 1.0.0rc1 or git installs coming back
- Modify: `scripts/check_release_floor.py` docstring: present tense, a guard that keeps releases on PyPI-installable crud-views
- Modify: `CLAUDE.md:25-32` paragraph: sibling checkouts for local dev; nox/CI/Render install PyPI `>=1.0.0rc1` (`CRUD_VIEWS`, `CRUD_VIEWS_SPEC`); floor `>=1.0.0rc1`, `check_release_floor.py` guards `publish.yml`
- Modify: `docs/development.md` Local setup sentence, the nox paragraph (~line 65), Releasing: drop step 1, renumber, keep the guard sentence
- Modify: `CHANGELOG.md` 0.1.0 entry: "Requires django-crud-views 1.0.0rc1 or later."

- [ ] **Step 1: Edit the files above.**
- [ ] **Step 2: No stale wording.** `grep -rn "GitHub main\|GitHub \`main\`\|until django-crud-views 1.0.0rc1\|Until django-crud-views 1.0.0rc1\|0\.30" --exclude-dir=superpowers --exclude-dir=dev --exclude-dir=.venv --exclude=uv.lock .`
  → only `tests/django_tabler/test_release_floor.py` parametrize cases.
- [ ] **Step 3: Docs and lint.** `uvx nox -s docs` → pass; `uv run ruff format --check . && uv run ruff check .` → clean.
- [ ] **Step 4: Commit** `docs: django-crud-views 1.0.0rc1 comes from PyPI`.
- [ ] **Step 5: Open the PR** from `chore/crud-views-rc1-from-pypi`; CI green.
