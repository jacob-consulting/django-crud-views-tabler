# Adopt upstream #430 and #428 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle the experimental navigation tree through Tabler-owned classes assigned by the class keys (upstream
#430, finding 42), record #428 (findings 47, 48) and upstream's dispositions of 43–46, and correct finding 49.

**Architecture:** Upstream's `navigation.css` now puts its visual defaults in `:where(...)` (specificity 0), so a
single theme class wins regardless of load order. The `experimental-navigation-tree:*` keys in `buttons.py` gain
`cv-tabler-tree*` classes; the "finding 42" block of `crud_views_tabler.css` styles only those classes. #428 needs no
code, only docs.

**Tech Stack:** Django, django-crud-views `crud_views_experimental` (editable sibling checkout, upstream `main` at
`6a0fe2ab`), Tabler 1.6.1 CSS, pytest + lxml, headless Chromium for the browser pass.

**Spec:** `superpowers/specs/2026-12-02-upstream-430-428-adoption-design.md`

## Global Constraints

- Branch `feature/experimental-navigation` (PR #10); commit here, no new branch.
- No new override templates; menu templates and NavBar unchanged.
- Tree CSS must not repeat upstream's DOM path: no `nav[`, no `[data-cv-experimental-navigation`, no `li > span`
  in `crud_views_tabler.css`.
- Goal for the look: no visible change against the current branch.
- Every theme CSS rule change gets its findings entry updated in the same commit (CLAUDE.md).
- Test suites run with `-n auto`.

## Review Focus

1. Dark mode: the current item's link colour on `bg-primary-lt` stays readable (Tabler's `text-primary` carries
   `!important`, so the override needs it too) — browser pass, Task 2.
2. Toggle sizing: Tabler's `.btn-icon`/`.btn-sm` have the same specificity as `.cv-tabler-tree-toggle`; if load
   order makes them win, the toggle grows. Task 2 measures it against the baseline.
3. Group headings (plain `<span>`) must keep the row padding and min height they had via the old `li > :is(a, span)`
   rule: the group key gets `cv-tabler-tree-row` too — Task 1 test.
4. A current-section ancestor (`link-section`, `fw-semibold`) still looks distinct from plain links — Task 2.
5. Narrow screen (375 px): the "This lot" card starts collapsed, long lot/batch labels wrap without horizontal
   scroll — Task 2.

---

### Task 1: Tree classes through the class keys

**Files:**
- Modify: `src/crud_views_tabler/buttons.py` (tree keys, ~lines 120–140, and the comment above them)
- Modify: `src/crud_views_tabler/static/crud_views_tabler/crud_views_tabler.css` (the "finding 42" block, ~lines
  92–135)
- Modify: `dev/crud_views_upstream_findings_roastery.md` (finding 42 only)
- Test: `tests/crud_views_tabler/test_navigation.py`

**Interfaces:**
- Produces: classes `cv-tabler-tree` (wrapper), `cv-tabler-tree-item` (item), `cv-tabler-tree-row` (link and
  group), `cv-tabler-tree-toggle` (toggle), used by Task 2's browser pass and Task 3's docs.

- [ ] **Step 1: Capture the baseline** before changing anything: run the demo (`task setup`, runserver on a free
  port), sign in as alex, open a lot detail and its flat batch detail at 1280 px in light and dark; record
  computed styles of the tree font size, an item's `grid-template-columns`/`column-gap`/`align-items`, a link's and a
  group span's `min-height`/`padding`/`text-decoration`/`font-weight`/`color`, the toggle's
  `width`/`height`/`padding`, and the current item's `color`; take screenshots. Save to the scratchpad; Task 2
  compares against them.

- [ ] **Step 2: Write the failing tests** in `tests/crud_views_tabler/test_navigation.py`:
  - replace `test_tree_css_overrides_upstream_group_underline` with
    `test_tree_css_does_not_repeat_upstream_dom_path`: the text of `crud_views_tabler.css` contains none of
    `nav[`, `[data-cv-experimental-navigation`, `li > span`;
  - `test_tree_keys_carry_theme_classes`: `cv-tabler-tree` in `tree:wrapper`, `cv-tabler-tree-item` in `tree:item`,
    `cv-tabler-tree-row` in both `tree:link` and `tree:group`, `cv-tabler-tree-toggle` in `tree:toggle`;
    `text-decoration-underline` in neither `tree:group` nor `tree:link`;
  - `test_tree_css_styles_theme_classes`: each of `.cv-tabler-tree-item`, `.cv-tabler-tree-row`,
    `.cv-tabler-tree-toggle` appears in the CSS;
  - in `test_tree_renders_with_tabler_classes`, the group `span` and the link both carry `cv-tabler-tree-row`.

- [ ] **Step 3: Run** `uv run pytest tests/crud_views_tabler/test_navigation.py --ds tests.crud_views_tabler.settings`
  → the new tests FAIL.

- [ ] **Step 4: Implement.** Append the classes to the existing Tabler values (keep the utilities that are there).
  CSS block, comment "finding 42 (upstream #430)", values copied from the current rules:
  `.cv-tabler-tree { font-size: .875rem }`;
  `.cv-tabler-tree-item { grid-template-columns: 1.75rem minmax(0, 1fr); column-gap: .25rem; align-items: center }`;
  `.cv-tabler-tree-row { min-block-size: 2rem; padding: .25rem .5rem }`;
  `.cv-tabler-tree-toggle { min-inline-size: 1.75rem; min-block-size: 1.75rem; padding: 0 }`;
  the colour rules on `a.cv-tabler-tree-row:not([aria-current])`, its `:hover`, and `a.cv-tabler-tree-row[aria-current]`
  (keep `!important` there only if Tabler's `text-primary` still wins without it). Delete the old `nav[...]` rules
  and the `li > span` counter-rule. If a measured value differs from the baseline in Task 2 because of cascade order,
  qualify with `.cv-tabler-tree .cv-tabler-tree-toggle` (theme classes only), never with upstream's path. Update the
  key comment in `buttons.py`: the tree keys carry the theme's classes; upstream's visual defaults yield to them
  since #430.

- [ ] **Step 5: Run** the theme suite (`uv run pytest -n auto tests/crud_views_tabler --ds
  tests.crud_views_tabler.settings`) and `cd example && uv run pytest -n auto roastery` → PASS.

- [ ] **Step 6: Update finding 42**: status resolved upstream by #430 (`6a0fe2ab`); "Worked around here" becomes
  "Now": the keys assign `cv-tabler-tree*`, the CSS styles those classes, no counter-rules; new test names.

- [ ] **Step 7: Commit** `refactor(theme): style the navigation tree through class keys (upstream #430)`.

### Task 2: Browser pass against the baseline

**Files:**
- Modify (only if the pass finds a difference): files from Task 1, and its test values

- [ ] **Step 1:** Repeat Task 1 Step 1's measurements and screenshots after the change, plus: cupping detail and
  nested batch detail; kim as well as alex; 375 px. Check `document.documentElement.scrollWidth === clientWidth`,
  the toggle opens/closes by mouse and keyboard (Tab, Enter) with a visible focus ring, the 375 px card starts
  collapsed, and the Review Focus items 1–5.
- [ ] **Step 2:** Every computed value equals the baseline; fix any difference in Task 1's files, rerun Task 1
  Step 5, commit `fix(theme): ...` with the findings entry updated.

### Task 3: Docs and trackers (#428, decisions, finding 49)

**Files:**
- Modify: `example/roastery/views.py` (`FlatLotTreeMixin` docstring only)
- Modify: `dev/crud_views_upstream_findings_roastery.md` (findings 43–49)
- Modify: `dev/crud_views_upstream_status.md` (new top section `## Update 2026-12-02: tree styles (#430) and flat
  navigation roots (#428)`, upstream `main` at `6a0fe2ab`, with Task 2's browser log)
- Modify: `docs/theme_internals.md` ("Tree CSS" paragraph and the class-key paragraph, ~lines 360–380)

- [ ] **Step 1: Docstring:** `FlatLotTreeMixin` says the direct `Navigation.resolve(NavigationContext(request, view,
  root))` is upstream's documented recipe (#428) for a page outside the owner's URL nesting; drop the "skips that
  check" framing.
- [ ] **Step 2: Findings:** 47 and 48 — upstream documented per-ViewSet identity and the direct `resolve` recipe
  (#428, demonstrated in upstream's questionnaire demo); remove 48's "Re-check this first after every upstream
  update" warning. 43, 45 — upstream: expected behaviour. 44 — deferred until an items-only template can replace
  copied markup. 46 — declined: the NavBar stays scoped to its owner and descendants. 49 — corrected: both lot
  branches start open (top-level entries; verified 2026-12-02, `data-cv-experimental-initial-open="true"` on both
  panels of lot detail); the earlier report was wrong, nothing to ask upstream.
- [ ] **Step 3: theme_internals.md:** tree CSS styles only the theme's classes assigned by the tree keys; upstream's
  visual defaults are in `:where()` since #430, so load order does not matter; a project that replaces a tree key in
  `CRUD_VIEWS_BUTTON_CLASSES` must keep the `cv-tabler-tree*` class in its value to keep the compact sizing.
- [ ] **Step 4: Verify:** `task test`, `uv run python example/manage.py check --fail-level WARNING`,
  `uv run ruff format . && uv run ruff check .`, `uvx nox -s docs` (strict), and `uvx nox -s
  "tests-3.14(django='6.1')" "examples-3.14(django='6.1')"` (installs upstream from GitHub `main`, which has #431)
  → all PASS.
- [ ] **Step 5: Commit** `docs: adopt upstream #428 and #430, record dispositions of findings 43–49`.
