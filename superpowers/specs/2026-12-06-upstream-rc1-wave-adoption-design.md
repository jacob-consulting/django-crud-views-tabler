# Adopt the upstream rc1 waves (6a0fe2ab..b6dc4f10)

Upstream `main` moved from `6a0fe2ab` (last adoption, 2026-12-02) to `b6dc4f10`: 13 merged PRs of the 1.0.0rc1
run-up (#450, #452, #454–#459, #461–#465). The sibling checkout's branch `gsd/phase-07.3-…` is `main` plus three
planning-only commits, so it tests the same code.

## Intent

Keep the theme and the Acme Roasters demo green against upstream `main` (nox, CI, Render and upstream's new Tabler
canary #454 all install it), stop the theme from using private core helpers now that #464 offers public ones, and
record where each upstream change stands.

## What changed upstream, and what it means here

Measured against the checkout before any change: theme 128, shell 36, crispy 36 tests pass; the example does not
import. With the one rename below applied temporarily: example 304 passed, `check --fail-level WARNING` clean,
`makemigrations --check` clean.

- **#457 (#438) rename, breaking, no alias:** `OrderedUpDownPermissionRequired` → `OrderedDownViewPermissionRequired`.
  Only use: `example/catalog/views.py`. Adopt.
- **#464 (#446) public icon lookup:** `get_icon_renderer(prefix)` and `resolve_icon(value)`. Upstream's agent opened
  this repo's PR #13 moving `crud_views_tabler/checks.py` off `_get_renderers`/`_icon_str`. Its CI failed only because
  core `main` lacked the function then.
- **#455 (#437):** new migration `crud_views_workflow` 0003 (verbose names only). Local databases need `migrate`
  (`task setup` does it); the Render demo migrates on deploy.
- **#458 (#444):** new `crud_views.W111` (layout without `cv_content`). Quiet for `project/crud_views.html`.
- **#465 (#447):** semantic icon aliases moved from `W352` to `W357`. The theme and example silence neither.
- **#455 (#437), also:** `crud_views/shared/config.html` removed upstream; the theme never overrode it. No other stock template the
  theme overrides changed (only `view_list.content.html` and the object-detail accordion group, neither overridden).
- **#463 (#448):** upstream raised its own dependency floors (Guardian 3.3.1, polymorphic 4.6.0, pydantic 2.9,
  Django 4.2.8). These come in through django-crud-views; the theme's floor stays `>=0.30` (unchanged policy).
- **#454 (#441):** upstream now runs this repo's nox session as an advisory canary through `CRUD_VIEWS_SPEC`, which
  PR #11 already supports.
- Docs, i18n, tutorial, internal refactors, and #456's sorting/404/message fixes (#450, #452, #456, #459, #461, #462): nothing to change here.
- **#432** (finding 50) is still open: the tree's nested-indent rule stays.

## Approaches (for PR #13)

- **A. Merge #13 on its own, then a small adoption PR on top (chosen by the maintainer).** Keeps upstream's #464
  cross-reference to its tested companion and its authorship; two short reviews.
- **B. Fold #13's two files into one adoption PR and close #13.** One review, but breaks that link.

## Design

1. **PR #13:** re-run its failed test jobs against current core `main`; when green, squash-merge it (as #10 was).
   Reviewed: same W001 id, text and hint; the remap guard is kept; `resolve_icon` also resolves semantic aliases, so a
   missing `tabler:` path is reported for the alias and its target (covered by its second test).
2. **Branch `chore/upstream-rc1-adoption` off `main` after #13, one PR:**
   - the rename in `example/catalog/views.py`;
   - `uv.lock` refreshed for the sibling's new metadata (floors), without lowering the lockfile `revision` (the
     current file is revision 5; an older local uv rewrote it as 3);
   - `dev/crud_views_upstream_status.md`: an "Update 2026-12-06" section with the dispositions above;
   - `dev/crud_views_upstream_findings_roastery.md`: a new finding only if the work turns up an upstream bug or
     awkwardness (none known now);
   - this spec.
3. **Verification:** `task test` (four suites plus check), ruff, `uvx nox -s docs`, local `migrate`, and, because
   upstream's `adapters.js`, `formset.js`, `modal.js`, `toggle.js`, `tooltip.js` and `viewset.js` changed, a browser
   smoke check of the demo (modal delete, a line formset add/remove, a conditional toggle, toolbar tooltips) with no
   console errors. *Builder's call:* the pages used.
4. No release; the memory note gets this round and the still-open #432.

## Non-goals

- No change to the sibling checkouts; no dependency-floor bump; no adoption of upstream's new template recipes or other
  optional APIs beyond #13.
- Finding 45 and #432 stay open as they are.
