# Upstream issue for finding 50 (nested tree indent lost to a framework's list reset)

## Intent

File an issue in `jacob-consulting/django-crud-views` for finding 50, with a GSD handover that settles every
decision, so upstream can plan it without coming back to the Tabler maintainer. Correct finding 50 here where it was
wrong.

## What is and is not upstream's problem

- **Nested indent (the issue):** since #430 the indent is `:where([data-cv-experimental-navigation="tree"]
  [data-cv-experimental-panel]) { margin-inline-start: 1rem }`, on the same `<ul>` that carries the stock `tree:list`
  value `list-unstyled mb-0`. Tabler's `.list-unstyled { margin-inline-start: 0 }` wins, so nested branches lose their
  indent. Bootstrap's `.list-unstyled` does not touch the margin. Upstream's theme reference claims "`mb-0` leaves
  nested indentation intact", true only on Bootstrap.
- **Small text (context only, not requested):** the stock tree is 1rem, so Bootstrap's `.small { font-size: .875em }`
  equals upstream's `.875rem` (14px): the stock tree is unchanged. Only a theme that shrinks the tree font sees
  `small` shrink with it. Tabler keeps its restore rule (the approved 14px look).

## Approaches (indent)

- **A. Indent the items, not the list (chosen by the maintainer):** keeps #430's rule that visual defaults are
  overridable; no list utility touches `li` margins.
- B. Make the indent structural again: simple, but a theme with another indent is back to winning by load order.
- C. Docs only: no code; every theme with a margin-resetting list utility keeps a restore rule.

## Issue content (decisions)

1. Move the nested indent from the panel `<ul>` to its items:
   `:where([data-cv-experimental-navigation="tree"] [data-cv-experimental-panel] > li) { margin-inline-start: 1rem }`;
   delete the panel rule's `margin-inline-start`. The panel keeps `grid-column: 1 / -1` (structural).
2. The narrow-screen limit follows: `@media (max-width: 575.98px)` rule targets
   `… ul ul ul ul ul[data-cv-experimental-panel] > li { margin-inline-start: 0 }`, structural as today.
3. Docs (theme reference "finite class slots", button reference, `docs/migrating-1.0.md`): drop the statements tying
   list margins to nested indentation ("`mb-0` leaves nested indentation intact", "an all-side reset would also
   remove nested indentation"); say the indent sits
   on nested items, so list utilities on the `tree:list` slot cannot remove it; a theme changes it with its item
   class, e.g. `.compact-tree-item .compact-tree-item { margin-inline-start: .75rem }` (a nested item is a
   descendant of its parent item, so the rule never touches root items).
4. Out of scope: the small-text size (stock unaffected), new class keys, CSS variables, any template change.
5. Phase: not assigned here; upstream's next free phase (my call).

Acceptance: browser check of computed styles with real Bootstrap and the stock template (nested indent 16px at
every level as today, narrow-screen limit at the fourth nested level unchanged); a test stylesheet loaded first with
`.list-unstyled { margin-inline-start: 0 }` (Tabler's rule) keeps the 16px; a theme item rule as in 3 changes the
nested indent and leaves root items at 0; no `!important`, no selector repeating the stock DOM path in the theme.

## Downstream, after upstream ships it (my calls)

- Tabler drops `.cv-tabler-tree-list .cv-tabler-tree-list` and the `cv-tabler-tree-list` class on `tree:list`, and
  `test_tree_css_restores_what_tabler_overrides_since_430` keeps only the small-text assertion; browser check against
  the current look. Not part of this work.

## This work

- File the issue (labels `enhancement`, `theming`), title "Keep the experimental tree's nested indent when a
  framework's list utility resets margins (Tabler finding 50)", body as above with links to finding 50 and the
  upstream stylesheet at `6a0fe2ab`.
- Finding 50: replace the wrong Bootstrap sentence; record the issue number and the chosen fix; add the issue to the
  status file's 2026-12-02 section. Commit and push to PR #10.
