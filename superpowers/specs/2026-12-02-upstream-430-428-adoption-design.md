# Adopt upstream #430 and #428 (findings 42, 47, 48) and correct finding 49

Branch `feature/experimental-navigation` (PR #10). Upstream `main` at `6a0fe2ab` (#431 closes #430; #429 closes #428).

## Intent

Bring the theme and the demo up to date with the two issues the maintainer implemented upstream on 2026-12-02 from
Tabler's findings, and record upstream's decisions on the other navigation findings.

## What changed upstream

- **#430 (finding 42):** `navigation.css` wraps its visual defaults (sizes, padding, gutter, gap, type) in
  `:where(...)`; structural rules (grid placement, wrapping, focus, disclosure) keep their specificity. The hard-coded
  `li > span` group underline is gone; `experimental-navigation-tree:group` now defaults to
  `fw-medium text-decoration-underline`. Other defaults: `tree:list` `list-unstyled mb-0`, `tree:toggle`
  `btn btn-outline-secondary p-2`. Upstream's documented recipe: replace whole slot values with ordinary theme classes
  and style those classes.
- **#428 (findings 47, 48):** docs and upstream demo only. `Navigation.resolve(NavigationContext(request, view, root))`
  is now the documented way to show an owner's tree on a page outside its URL nesting; per-ViewSet identity is
  documented.
- **Decision notes** (`superpowers/notes/2026-12-02-tabler-navigation-findings.md` upstream): 44 deferred, 46 declined,
  43 and 45 expected behaviour, 49 a downstream error.

## Approaches (tree CSS)

- **A. Minimal:** drop the `nav` prefixes and the group counter-rule, keep selectors on upstream's DOM path. Smallest
  diff, still coupled to upstream markup.
- **B. Upstream's recipe (chosen by the maintainer):** the theme's tree class keys assign Tabler-owned classes and
  `crud_views_tabler.css` styles only those classes. Follows the fix order in CLAUDE.md (class key first) and stops
  depending on upstream's markup.

## Design

1. **Class keys (`buttons.py`):** add theme classes to the existing Tabler values, e.g.
   - `tree:wrapper` `cv-experimental-navigation-tree cv-tabler-tree` (`.875rem` text),
   - `tree:item` `position-relative cv-tabler-tree-item` (1.75rem gutter, `.25rem` gap, centred),
   - `tree:link` existing utilities + `cv-tabler-tree-row` (2rem minimum row; padding stays with `px-2 py-1`),
   - `tree:group` existing value + `cv-tabler-tree-row` (no underline: Tabler's value never had one),
   - `tree:toggle` existing value + `cv-tabler-tree-toggle` (1.75rem target, no padding).
   Exact class names and the split between utilities and CSS are the builder's call; the comment above the keys is
   updated.
2. **CSS (`crud_views_tabler.css`):** the "finding 42" block uses those classes only: no `nav` prefix, no
   `[data-cv-experimental-navigation]` path, no `li > span` counter-rule, no `!important` beyond what the link colour
   against Tabler's `text-primary` utility needs (re-check whether the current-item colour rule can lose it).
   The link colour, hover tint and current-item colour stay (Tabler's choices), now on `.cv-tabler-tree-row`.
3. **Tests:** replace `test_tree_css_overrides_upstream_group_underline` with checks that the tree CSS no longer
   repeats upstream's DOM path, and that the rendered tree carries the theme classes. Existing roastery tree tests
   must still pass. A browser pass on lot, session and batch pages (light and dark, sidebar and narrow screen)
   compares against the current look: no visible change is the goal.
4. **Demo (findings 47, 48):** no code change. `FlatLotTreeMixin`'s docstring points to upstream's documented
   recipe.
5. **Findings document:** 42 moves to resolved by #430 (what the theme does now); 47 and 48 record #428 and drop
   48's "re-check first" warning; 43, 44, 45, 46 record upstream's dispositions; 49 is corrected: both lot branches
   start open (verified 2026-12-02, `data-cv-experimental-initial-open="true"` on both panels); the earlier report
   was wrong. `dev/crud_views_upstream_status.md` gets an update for upstream `6a0fe2ab`;
   `docs/theme_internals.md` "Tree CSS" and the class-key paragraph describe the new approach.

## Non-goals

No new override templates; no change to the menu templates (finding 44 stays deferred); no NavBar change (46).

## Verification

`task test`, `manage.py check --fail-level WARNING`, ruff, docs build, the nox `tests`/`examples` sessions against
GitHub `main` (now has #431), and the browser pass above.
