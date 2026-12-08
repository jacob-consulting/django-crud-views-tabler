# django-crud-views 1.0.0rc1 from PyPI — design

Short design (small change). Approved 2026-12-08.

## Intent

django-crud-views 1.0.0rc1 is on PyPI (tag `v1.0.0rc1` = upstream `main` 125c9207, so nothing is lost). Every build
that cannot see the sibling checkouts (nox, CI, `publish.yml`, the Render demo) installs it from PyPI instead of
GitHub `main`, which makes the theme releasable: `scripts/check_release_floor.py` passes.

## Goals / non-goals

- Goal: nox, CI, publish and the Render demo resolve django-crud-views `>=1.0.0rc1` from PyPI; the release gate passes.
- Non-goal: local development. `[tool.uv.sources]` keeps the editable sibling checkouts (maintainer's decision), so
  `task up` / `task test` keep tracking upstream work.
- Non-goal: tagging or publishing v0.1.0. Pushing a tag publishes to PyPI; that stays a separate step the maintainer
  starts.
- Anti-goal: an rc pin that blocks rc2 / 1.0.0 for users.

## Approaches

- **Chosen: follow the checklist in `docs/development.md` "Releasing" step 1**, floor `>=1.0.0rc1`.
- Pin `==1.0.0rc1`: rejected, blocks later releases for users; the gate only checks the floor.
- PyPI version in `[tool.uv.sources]`: rejected, the maintainer keeps the checkouts there.

## Changes

- `noxfile.py`: `CRUD_VIEWS` default becomes `django-crud-views[workflow,polymorphic,guardian,ordered]>=1.0.0rc1`;
  keep the `CRUD_VIEWS_SPEC` override (upstream's downstream canary); update the comments.
- `requirements/demo.txt`: remove the git line and its comment.
- `pyproject.toml`: floor `django-crud-views (>=1.0.0rc1)`; comments on the floor and on `[tool.uv.sources]` updated.
  My call: the `examples` extra gets the same `>=1.0.0rc1` bound, so the pre-release resolves when the extra is
  installed on its own.
- `tests/django_tabler/test_release_floor.py`: `test_repository_is_not_releasable_yet` flips to asserting the
  repository is releasable.
- Wording that says "until rc1 is on PyPI" / "GitHub main": `Taskfile.yaml` (test:matrix desc), `CLAUDE.md`,
  `docs/development.md` (drop the done checklist step), `publish.yml` comment, `scripts/check_release_floor.py`
  docstring (keep the check itself as a regression guard), `CHANGELOG.md`.
- `uv.lock`: refresh if the floor change requires it (`uv lock`).

## Verification (left to the builder)

- `python scripts/check_release_floor.py` → ok.
- `uv lock --check`; package suites and example suite with `-n auto`; `manage.py check --fail-level WARNING`.
- At least one nox `tests-*` and `examples-*` session, confirming pip/uv resolve 1.0.0rc1 from PyPI with no
  pre-release flag; `nox -s package`.
- CI green on the PR.

## Amendment (2026-12-08): no sibling checkouts by default

A checkout without `../django-crud-views` could not `uv sync`, so the maintainer reversed the local-dev non-goal:
`[tool.uv.sources]` is commented out, so local development also installs from PyPI and `uv.lock` pins the PyPI
releases. To develop against an unreleased upstream (say rc2), uncomment the block and `uv sync`; never commit it or
the `uv.lock` it changes. nox keeps `--no-sources`. Docs (`README.md`, `CLAUDE.md`, `docs/development.md`,
`docs/demo.md`, Taskfile) describe the toggle. Verified on a fresh clone with no sibling projects.
