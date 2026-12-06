# django-crud-views upstream questions: current state

Status snapshot for the five points in
[crud_views_upstream_questions.md](crud_views_upstream_questions.md). That document keeps the analysis, the code
paths and the options per point; this one says only where each point stands today and what is left to do. The
questions document is not edited.

## Update 2026-12-06: rc1 waves (#450–#465)

Upstream `main` at b6dc4f10 (from 6a0fe2ab: #450, #452, #454–#459, #461–#465). Design:
`superpowers/specs/2026-12-06-upstream-rc1-wave-adoption-design.md`. Before any change the theme, shell and crispy
suites passed against the checkout; the example did not import.

- **#457 (#438), adopted:** `OrderedUpDownPermissionRequired` is now `OrderedDownViewPermissionRequired`, with no
  alias. Its one use, `example/catalog/views.py`, is renamed.
- **#464 (#446), adopted through PR #13:** upstream's companion PR moved `crud_views_tabler/checks.py` (W001) onto the
  public `get_icon_renderer()` and `resolve_icon()`; the theme no longer imports private core helpers. A semantic
  alias to a missing `tabler:` name now warns for the alias and its target.
- **#455 (#437):** new migration `cvw.0003_workflowinfo_verbose_names` (verbose names only, a no-op in SQL); existing
  databases record it on `migrate` (`task setup` runs it). The same PR removed `crud_views/shared/config.html` and
  translated the list column headers (`view_list.content.html`) and the object-detail accordion count badge; the theme
  overrides none of these. No stock template the theme overrides changed in the range.
- **#456 (#436), no change:** sorting by workflow state, 404 for an unknown polymorphic content type, clearer
  E002/E003/E200/E201 messages.
- **#458 (#444), no change:** the new `crud_views.W111` (layout without `cv_content`) stays quiet for
  `project/crud_views.html`.
- **#465 (#447), no change:** semantic icon aliases moved from `W352` to `W357`; neither is silenced here.
- **#463 (#448), no change:** upstream raised its own floors (Guardian 3.3.1, polymorphic 4.6.0, pydantic 2.9,
  Django 4.2.8); they arrive through django-crud-views. `uv.lock` is refreshed; the theme's floor stays `>=0.30`.
- **#454 (#441), no change:** upstream's advisory canary runs this repo's nox session through `CRUD_VIEWS_SPEC`
  (supported since PR #11).
- **#450, #452, #459, #461, #462:** docs, CI, tutorial and API classification; nothing to change.
- **Leftovers, not done here** (stability policy from #459/#464): the theme's `src/` imports no private core name,
  but tests still do: `tests/crud_views_tabler/test_theme.py` (`_get_default_button_classes`,
  `_THEME_BUTTON_CLASSES`) and `example/dashboard/tests.py` (`_REGISTRY`); upstream's `stability.md` points theme tests
  at the public `get_button_classes()`. The example and the theme's test app also import from
  `crud_views.lib.views.form` and `crud_views.lib.views.list`, which have no stability promise; the stable path is
  `crud_views.lib.views`.
- **#432** (finding 50) is still open; the theme's nested-indent rule stays.

Verification (sibling checkout's `src/` at b6dc4f10, plus a later upstream change to four `card:*` button defaults
that the theme overrides): theme 142, shell 36, crispy 36, example 304 passed; `check --fail-level WARNING` clean; ruff and the
strict docs build clean. The JavaScript files that changed upstream (`adapters.js`, `formset.js`, `modal.js`,
`toggle.js`, `tooltip.js`, `viewset.js`, plus the experimental `tree.js` and object-detail `tabs.js`; refactors only,
the last two not exercised in the browser) were smoke-checked in headless Chromium as alex: row menu,
delete modal open and close, context tooltips placed below, line formset add and delete mark, the wholesale
conditional group; no console errors.

## Update 2026-12-02: tree styles (#430) and flat navigation roots (#428)

Upstream `main` at 6a0fe2ab (#431 closes #430; #429 closes #428), plus upstream's decision notes on findings 42–49.
Design: `superpowers/specs/2026-12-02-upstream-430-428-adoption-design.md`.

- **#430 (finding 42), adopted:** upstream's tree visual defaults are in `:where()` and the group underline moved into
  the `tree:group` key (#431 also changed the `tree:list` and `tree:toggle` defaults, which the theme replaces). The theme's tree keys now add `cv-tabler-tree*` classes and `crud_views_tabler.css` styles only
  those; the `nav` prefixes and the group counter-rule are gone. #430 also let Tabler's `.small` and `.list-unstyled`
  shrink the tree's small text and drop the nested indent; restored with two theme rules (new finding 50); the indent part filed upstream as #432. Browser check (headless Chromium through
  Playwright; alex and kim, light and dark, 1280 and 375 px; lot, cupping, flat and nested batch detail) against the
  pre-#430 look (upstream `navigation.css` at 56b2e802, theme at 48ce2f2, served by request interception): computed
  tree styles identical in all 32 cases, screenshots byte-identical, no horizontal scroll; toggles
  open and close by click and Enter with a visible focus ring; the 375 px tree card starts collapsed.
- **#428 (findings 47, 48), no code change:** upstream documents the declaration's `resolve()` with the real view and
  an explicit root as the supported entry point for a page outside the owner's URL nesting, and per-ViewSet identity.
  The flat batch pages already do this; the "first re-check after an upstream update" warning below is retired.
- **Decisions on the other findings:** 43 and 45 expected behaviour, 44 deferred, 46 declined, 49 a wrong report
  here (both lot branches start open), corrected in the findings document.

## Update 2026-12-01: link access (#407–#422) and experimental navigation (#423, #425)

Upstream `main` at 56b2e802 (PR #427, #425, merged). Design:
`superpowers/specs/2026-12-01-experimental-navigation-design.md`.

- **Link access (#407, #412, #413, #416, #419, #422):** `check_link_access` is public and breadcrumb links are
  access-checked. No stock template the theme overrides changed, and all four suites and `check --fail-level WARNING`
  passed against the checkout before any change here (theme 115, shell 36, crispy 36, example 282). Nothing to change.
- **Experimental navigation (#423, moved into the optional app `crud_views_experimental` by #425):** adopted, although
  experimental, because this theme exists to find where django-crud-views is hard to theme before 1.0 and has no
  downstream projects; upstream's breaking changes on this surface are simply followed.
  - Theme: Tabler values for the 18 `experimental-navigation-*` keys, registered only with the app installed
    (finding 43); tree CSS in `crud_views_tabler.css` that out-ranks upstream's later-loaded `navigation.css`
    (finding 42; superseded 2026-12-02, see above: the theme's classes, no out-ranking); two items-only menu templates, `crud_views_tabler/navigation/menu_horizontal.html` and
    `menu_vertical.html`, because the stock `navbar.html` brings its own `<nav><ul>` (finding 44). No upstream
    template is overridden. Documented in `docs/theme_internals.md#experimental-navigation`.
  - Demo: the main menu is `config/navigation.py` (`CRUD_VIEWS_NAVS`), replacing the `acme_nav` tag; alex, sam and
    kim see the same entries as before, a user with no permissions now sees Customers (finding 45). Green lots get a
    NavBar (Details, Cupping sessions, Roast batches) through a second, nested batch ViewSet `lotbatch` (finding 46)
    and a lot tree in a left card on every lot page and on the flat batch detail, edit and delete pages
    (findings 47, 48). The tree's initial open state is upstream's (finding 49, corrected 2026-12-02).
  - **First re-check after an upstream update** (retired 2026-12-02, #428 documents the recipe): the flat batch pages call `lot_tree.resolve()` directly to get an
    explicit owner plus a current view outside its URL nesting (finding 48); a tighter `resolve()` breaks them.
  - nox, CI and the Render demo install django-crud-views from GitHub `main`, which has #427 (`56b2e802`); the nox
    `examples` and `tests` sessions pass against it. Nothing is pinned to a branch.
  - **The spec's findings (a)–(g) (design §6) as written:** (a) the stock navbar's own `<nav><ul>` is finding 44;
    (b) the NavBar outside its owner's URL nesting is 46; (c) the tree's row size and section underline and (f)
    upstream's hard-coded group underline are both 42; (d) current-entry matching per ViewSet is 47; (e) an explicit
    owner plus an unrelated current view only through `resolve` is 48; (g) the tree's initial open state is 49. Two
    findings came up during the work and have no letter: 43 (the class keys exist only with the optional app) and
    45 (Guardian list links for every signed-in user).
- **Browser check 2026-12-01** (headless Chromium 159 through Playwright): lot detail, session detail, nested batch
  detail, flat batch detail and the dashboard, as alex and kim, light and dark, 1280 and 375px, each with the
  machine's `system-ui` font (a monospace on this box) and with Inter forced, 80 page loads. No sideways scroll on
  any of them (`scrollWidth === clientWidth`) after two demo fixes; no script errors; every tree branch toggle
  closes and reopens; the current item readable in dark mode (link colour on `bg-primary-lt`); at 375px the tree
  card starts collapsed with no animation and its "This lot" toggle opens it. The top bar dropdowns and sidebar
  headings match the pre-change menu (2e66992, same entries, same `active` entry and the same look; the only
  difference is the hidden "Current section" text). Demo fixes from the pass, no theme change:
  - session detail scrolled sideways at 1280 (1352px): its side "Session" card was a `col-lg-3` inside the split
    layout's `col-lg-9`, narrower than a Tabler datagrid's 15rem column. Both cards are now full width, session facts
    above the scores (`roastery/session_detail.html`);
  - a batch's profile and weight loss (`text-nowrap`) ran past the tree card's edge at 1280 and squeezed the label to
    "#28 · 1…"; the caption is now a second line (`roastery/lot_tree_node.html`, `.acme-tree-stack` in `acme.css`);
  - `acme/lot-tree.js` closed the card with `Collapse.hide()`, which animated on every narrow page load; it now runs
    right after the card and removes `show` (and sets the toggle's `aria-expanded="false"`) before the first paint.
    Without JavaScript the card stays expanded.

## Update 2026-11-23: upstream #399 and #400 (bulk toolbar)

Upstream 822f737c (#399, PR #404) and 71f59256 (#400, PR #402).

- **#399 (the toolbar offers only the actions the viewer may enter, C10):** adopted by PR #7, which makes the theme's
  card template follow `view.cv_bulk_buttons`. `example/sales/tests/test_bulk.py::test_roasters_are_not_offered_cancel`
  pins it in the demo.
- **#400 (semantic variants for bulk toolbar buttons, C11):** the toolbar buttons take their class from the
  destination's `cv_action_variant` through four keys, `bulk:primary` to `bulk:danger` (each stock value is
  `btn btn-primary`; an unset variant renders secondary). `TABLER_BUTTON_CLASSES` sets them and their `:icon` keys to
  the `context:*` values, since the bulk toolbar is a page-level button row like the context toolbar; the demo's
  "Cancel orders" sets `cv_action_variant = "danger"` (`btn btn-outline-danger`,
  `test_toolbar_buttons_follow_the_destination_variant`). Browser check 2026-11-23 (headless Chromium 159):
  `/orders/` and `/orders/card/`, alex and kim, light and dark, 1280 and 375px: red-outline "Cancel orders", plain
  "Mark roasted", Kim only "Mark roasted", no sideways scroll.

- **Theme guide (django-crud-views PR #406):** "Authorized data in overridden templates" now says the toolbar is filtered
  by destination access and that a copied card template guards its selection cell with `view.cv_bulk_buttons`, as the
  theme's card template does since PR #7. Nothing to change here.
- **Siblings:** the CoreUI and AdminLTE themes got the same GitHub workflows (Tests, Lint, Docs with Codecov) and Read
  the Docs projects as this repo; AdminLTE dropped its crud-views pin, so all three themes test against `main` until
  1.0.0rc1.

## Update 2026-11-21: upstream #391, #393, #394 and extensions 0.4.0

Upstream 95d40ddf, 4ec93cb9 and 49d5173a, plus django-crud-views-extensions 0.4.0.

- **#391 (theme-registered data-attribute prefix):** Tabler keeps Bootstrap's `data-bs-*` API, which is the default
  prefix. Nothing to register or change.
- **#393 (breadcrumb class keys, `aria-sort` in the stock header):** the theme has no breadcrumb workaround and keeps
  the defaults. Its `table/bootstrap5.html` override stays for the card table layout and already renders `aria-sort`
  and the sort classes from the bound column (`column.is_ordered`), as upstream now does.
- **#394 (`--cv-*` CSS tokens for manage and formsets) and extensions #6 (typeahead tokens):** one token mapping on
  `:root, [data-bs-theme]` replaces the theme's three scoped `--bs-*` blocks and its compact-row gutter rule; see
  findings 31 and 35 in [crud_views_upstream_findings_roastery.md](crud_views_upstream_findings_roastery.md).
  Side effect: the compact headings and field rows now carry `gx-3`, which broke three example assertions that
  matched the exact attribute `class="row cv-formset-compact-headings"`. They now match by class.

## Update 2026-11-21: bulk actions, upstream 75a42851

Bulk selection (#392) works under Tabler with upstream's seven `bulk:*` defaults and no CSS; the table view needs
nothing (the theme's table override already wraps the table in `.table-responsive`, which is C9 of the AdminLTE
tracker, `PythonProject/django-crud-views-adminlte/superpowers/notes/upstream-tracker.md`). Covered by
`tests/crud_views_tabler/test_bulk.py`.

- **Card grid has no bulk hooks.** Upstream's `view_card.content.html` renders the toolbar include and the card cell
  (checkbox plus `{% cv_card object %}` in a `bulk:card-cell` wrapper) inline, with no block and no include for either.
  A theme that restyles the grid, as this one does for `.row-deck`, has to copy that markup, and a copy drifts
  silently. The theme's override now carries both fragments; `test_card_bulk_markup_is_upstreams` compares them with
  the installed upstream template. Possible fix: a `card_cell` block, or an include for the checkbox, so the theme
  overrides only the grid. Logged as finding 40 in
  [crud_views_upstream_findings_roastery.md](crud_views_upstream_findings_roastery.md).
- **C10** (the toolbar shows every action to every viewer) is fixed upstream by #399: the toolbar offers only the
  actions the viewer may enter, and the card cell follows `view.cv_bulk_buttons` as upstream's template does. The
  theme's card template and `test_card_bulk_markup_is_upstreams` need an upstream checkout that contains #399.
  **C11** (no danger variant for bulk buttons) is the AdminLTE tracker's entry and applies here unchanged; not
  worked around. Both adopted since; see the update of 2026-11-23.
- **Card cell shrinks in `.row-deck` (found in the demo's browser pass).** Upstream's `bulk:card-cell` default is
  `position-relative`, a block wrapper; Tabler's `.row-deck > [class*=col-]` is a flex row, so the wrapper took its
  card's content width (cards of unequal width, 198 px on a 375 px screen). The theme sets `bulk:card-cell` to
  `position-relative d-flex flex-fill` (`buttons.py`, `test_bulk_card_cell_fills_its_grid_column`). Upstream could
  make the cell `w-100`-safe by default or document the key for flex grids. Logged as finding 41 in
  [crud_views_upstream_findings_roastery.md](crud_views_upstream_findings_roastery.md).
- **Demo test deviation.** `example/sales/tests/test_bulk.py` is AdminLTE's file with one change: the message selector
  `.adminlte-messages .alert` is `.alert`, since this shell has no host message wrapper.
- Otherwise toolbar, select column, review page and messages render in Tabler as they are; the demo needed no CSS
  (select-all's indeterminate state already takes the brand colour, light and dark).

### Browser pass, demo on :8012, 2026-11-21 (Chrome, `/orders/` table and `/orders/card/`)

No sideways scroll is `documentElement.scrollWidth === clientWidth`. A window of 1280 px has a scrollbar, so
clientWidth is 1265; 375 gives 360, except on pages that do not scroll (the review form: 375/375). The table scrolls
inside its `.table-responsive` (556 px wide in a 343 px box).

| Check | View | User | Width | Result |
|---|---|---|---|---|
| checkboxes + select-all visible; none / some (indeterminate, `rgb(160, 82, 45)`) / all (checked, brand) / cleared | table | alex | 1280 | pass |
| same | cards (12 checkboxes, 12 cards) | alex | 1280 | pass |
| same | table / cards | kim | 375 | pass |
| no sideways scroll | table | alex / kim | 1280: 1265/1265; 375: 360/360 | pass |
| no sideways scroll | cards | alex / kim | 1280: 1265/1265; 375: 360/360 | pass |
| no sideways scroll | cancel review page | alex | 375: 375/375 | pass |
| "Mark roasted" runs straight through, "2 orders marked roasted.", orders now Roasted | table | alex | 1280 | pass |
| same, 1 order | table | alex / kim | 375 / 1280 / 375 | pass |
| same, 2 orders | cards | alex | 375 | pass |
| "Cancel orders" asks for a reason, then "1 order cancelled.", state Cancelled | table | alex | 1280 and 375 | pass |
| same | cards | alex | 375 | pass |
| "Cancel orders" answers 403 (C10) | table / cards | kim | 1280 / 375 | pass |
| card widths equal (344 px at 375) | cards | alex | 375 | pass after fix (before: 198 px and unequal) |
| dark mode (`?theme=dark`): checked and indeterminate in the brand colour, unchecked box dark, no scroll | table | alex | 375 | pass |

Minor, not fixed: at 375 px the first column's card checkbox sits on the card's corner (upstream's `translate-middle`),
so 2 px of it lie left of the viewport.


## Update 2026-11-04: Acme Roasters demo, upstream main cf2bfc0f

The roastery demo (`example/`) put the theme in front of nearly every crud_views feature. The 32 candidates it
produced (theme CSS and override templates, workarounds in the demo, upstream bugs and awkward spots, each with
`path:line`, what the theme does today and a severity) are in
[crud_views_upstream_findings_roastery.md](crud_views_upstream_findings_roastery.md), not filed yet. The tooltip
recipe below is finding #2 there. One new override (`crud_views_workflow/badge.html`, finding #4) and three CSS rules
(#5, #21, #31) came with the demo; see [theme_internals.md](../docs/theme_internals.md#overridden-templates).

## Update 2026-11-04: pre-1.0 tidy-up against upstream eac0c21

Checked against `feature/examples-pre-1.0-restructure` @ eac0c21: `main` up to Phase 06.7 (#303) plus Phase 06.8
(#305, short action tooltips), which is not on `main` yet. The theme last synced at Phase 06.6 (#299, theme commit
3315eef). Before this tidy-up the Django suite ran 114 tests with three failures, the same three the 06.6 handoff
recorded; all three were stale expectations, the rendered pages were right.

- **Tooltip guard (06.8).** Upstream's `cv.adapters.tooltip.init` now guards Bootstrap 5.3 tooltip transitions that
  outlive `dispose()`. The theme *replaced* `init` (to put toolbar tooltips below the buttons) and so dropped the
  guard. It now wraps upstream's `init` and passes the placement as `data-bs-placement`. Upstream's own recipe in
  `docs/reference/javascript.md#tooltips` still tells themes to replace `init`, so other themes hit the same gap;
  worth an upstream issue.
- **Stale tests.** Form buttons are `<button type="submit">` since the form-button leaf (Phase 06), not `<input>`
  (`test_delete_form_is_the_stock_crispy_delete_form`, showcase `test_form_actions_and_group_labels`); the
  protected-objects alert needs `has_protected_objects` since Phase 06.3
  (`test_related_objects_alerts_get_the_tabler_layout`).
- **Table pagination parity (Phase 05).** The table override gained upstream's `<nav aria-label="pagination">`, the
  current page as a `span`, `aria-disabled` on the ellipsis and the `pagination:hidden-label` class key.
- **Heading levels (#251).** `tags/card.html`, `tags/list_filter.inner.html` and the page title hard-coded `<h3>` /
  `<h2>` and ignored `CRUD_VIEWS_HEADER_LEVEL`. All three use `{% cv_heading %}` now; `django_tabler`'s layout got a
  `page_heading` block for the page title.
- **06.7 (Cancel keeps the origin query).** Nothing to do: the theme overrides no form or button template.
- **Tests:** 117, OK; pytest 34, OK; `manage.py check --fail-level WARNING` clean. In Chromium: toolbar tooltips open
  below, row tooltips above, three delete-modal open/close cycles with no console errors.
- **Overrides:** still the eight listed in [theme_internals.md](../docs/theme_internals.md#overridden-templates). #240
  (modal shell classes) and #242 (filter card) were closed as not planned, so `modal/shell.html` and the two filter
  templates stay. Open upstream: #210 (jQuery-free `formset.js`) and #211 (stale-override detection).

## Update 2026-10-22: caught up with upstream e212dc3

Upstream moved 20 commits between 2026-10-21 and e212dc3 (branch `fix/form-enctype-multipart`, one ahead of `main`
at c79ec22). Against that checkout, before any theme change, three theme tests failed: the filter toggle now hides
its icon spans with `hidden` instead of `d-none` (#232), and five new `message-*` icon names had no Tabler mapping
(#222). What the theme does now:

- **Buttons:** `btn-icon` moved from the base action keys to `location:variant:icon` keys (#209, #216), so a labelled
  button in any location is no longer squared. The `card:tertiary` workaround is gone (ask 2 below is resolved);
  the demo's icon-only card action uses `label_mode="icon"` instead of `no_label=True`. Labelled card buttons show
  icon plus label again (upstream default `both`, #213).
- **Two bugs inherited by copying:** the theme's `view_create.content.html` lacked
  `enctype="multipart/form-data"` (#236) and both create and update rendered `{{ form.media }}` a second time
  (#191). Upstream had fixed both; the copies kept them. Fixed and pinned by tests. This is the drift #211 is
  about, in its quietest form: nothing failed, file uploads on create just arrived empty.
- **Messages:** `{% cv_messages %}` replaces the demo's `includes/messages.html`; the theme overrides
  `tags/messages.html` for Tabler's `.alert-icon` layout and maps the `message-*` icons.
- **Tests:** 75, OK; `manage.py check --fail-level WARNING` clean.
- **Overrides:** 11 (the 10 layout overrides plus `tags/messages.html`); 10 after #239 (below), and none of them
  copies a `<form>` any more. The upstream hooks that would remove most
  of them are filed as new issues; see "Upstream asks, round 2" below.

## What this was checked against (2026-10-21)

- **Upstream:** `../django-crud-views`, branch `main` at **5e36477** (#205, tooltip
  lifecycle). The last commit that touches `src/crud_views/templates` is **4b62ed6** (#204), so the template
  audit recorded in the questions document at 4b62ed6 still describes HEAD; `git show --stat 5e36477` touches
  JavaScript, tests and docs only.
- **Theme:** this repository at **7799490** on `main` (clean apart from untracked `.run/`).
- **Install:** editable — `crud_views.__file__` resolves to the upstream checkout, so the theme runs against main,
  not against a released wheel.
- **Tests:** `uv run python manage.py test crud_views_tabler` → 47 tests, OK (before the theme tests moved to tests/crud_views_tabler).
- **Upstream issue tracker:** six issues open: #191 (create view renders `form.media` twice), #89 (stability
  docs) and **#208**, **#209**, **#210**, **#211** — all four asks below, filed from this document on 2026-10-21.
  #202, raised by this theme, and #203, which came out of the #202 acceptance run upstream, are both closed.
- **Not run this session:** no browser verification. The demo has no formset page, so nothing here exercises
  `formset.js`.

## The five points

| # | Question | Resolved by | What the theme does now | Residual |
|---|---|---|---|---|
| 1 | [Icons hard-coded as Font Awesome classes](crud_views_upstream_questions.md#1-icons-font-awesome-class-names-hard-coded-in-several-places) | 0.30.0 (#198, #199): semantic icon registry | Registers a `tabler` library (inline SVG) and an icon per semantic name from `ready()` | none |
| 2 | [Button classes set in Python](crud_views_upstream_questions.md#2-button-classes-set-in-python) | #201 (e4bce00): `CrispyDeleteForm` hooks + layered class table | Registers `TABLER_BUTTON_CLASSES` with `form:delete`; uses stock `CrispyDeleteForm` | none |
| 3 | [jQuery and a global `bootstrap`](crud_views_upstream_questions.md#3-jquery-and-a-global-bootstrap) | #200 (440ac55): jQuery-free core + `cv.adapters`; #205 added the tooltip lifecycle | No script: `register_js_namespace("tabler")` and `register_tooltip_placements(...)` in `ready()` (#398); no jQuery, no shim | **open:** `formset.js` is still jQuery |
| 4 | [Marking a context action as primary](crud_views_upstream_questions.md#4-marking-a-context-action-as-the-pages-primary-action) | #201 (e4bce00): `cv_action_variant` + per-button `variant` | `context:primary` / `secondary` / `danger` in the class table; no key-based special case | none |
| 5 | [Overrides copy template logic, nothing detects drift](crud_views_upstream_questions.md#5-theme-overrides-have-to-copy-the-packages-template-logic) | #201 (leaves), #204 (tooltip markers) — **for buttons** | Overrides no button template; 10 layout overrides left | **open:** nothing detects a stale override |

Point by point, with the evidence behind "none":

- **1.** The second icon convention is gone too: `CRUD_VIEWS_OBJECT_DETAIL_ICONS_*` are listed as removed settings
  pointing at `CRUD_VIEWS_ICONS` / `BOOTSTRAP_ICONS` (`src/crud_views/lib/icons.py:226-229`), so core and object
  detail share one table.
- **2.** The unused `cv_submit_button` / `cv_cancel_button` / `cv_delete_button` tags the question asked about are
  removed, replaced by the class table (`docs/reference/buttons.md:248`).
- **3.** Resolved for every page without a formset. `formset.js` still needs jQuery and says so at runtime
  (`src/crud_views/static/crud_views/js/formset.js:633`); option C of the question (port it) was deferred and no
  upstream issue tracks it.
- **4.** `cv_action_variant` defaults to `secondary` (`lib/view/base.py:109`), `primary` on `CreateView`
  (`lib/views/create.py:27`) and on the polymorphic create-select view
  (`src/crud_views_polymorphic/lib/create_select.py:44`), `danger` on `DeleteView` (`lib/views/delete.py:49`);
  `ContextButton.variant` and `CardAction.variant` override per button. The part of the question that asked for a
  *visible label* on the primary action was settled the other way: the stock leaf keeps the label visually hidden
  and the maintainer accepted the icon-only blue button (recorded in
  [theme_internals.md](../docs/theme_internals.md#header-and-actions)).
- **5.** Option D landed for buttons and the leaf contract is documented (`docs/reference/buttons.md:178, 193`).
  Nothing was built for the drift problem itself: no template marker, no system check, and no contract
  documentation for the templates a theme still overrides.

## Still to do

### Upstream asks (#208-#211 filed on 2026-10-21; #217 added later the same day and already resolved)

1. **`cv-key=""` on the stock filter toggle.** `FilterContextButton.get_context()`
   (`src/crud_views/lib/view/buttons.py:295-328`) never puts `cv_key` in the context, while
   `templates/crud_views/tags/context_action_filter.html` renders `cv-key="{{ cv_key }}"`. Harmless today (no
   script reads that attribute on the toggle) but inconsistent with every other toolbar button, and a one-line fix.
   The theme no longer overrides that template, so it has to be fixed upstream. **Filed as
   [#208](https://github.com/jacob-consulting/django-crud-views/issues/208)** (2026-10-21), with the golden-file
   evidence, why the context is missing the key, `self.key` vs the list view's key, and acceptance criteria.
   **Fixed upstream in 5cc9240** (the toggle renders `cv-key="filter"`); #209-#211 not re-checked.
2. ~~**The class table cannot tell an icon-only card button from a labelled one.**~~ **Done (#209, #216);
   the theme uses `:icon` keys since 2026-10-22.** `card:tertiary` carries
   `btn-icon` because the demo's only tertiary card action is the icon-only delete; a project with a labelled
   tertiary card button has to override the key
   ([theme_internals.md](../docs/theme_internals.md#card-views), "limitation"). `cv_label_visible` is already part of
   the leaf contract (`lib/view/button_data.py:51`); it just never reaches `{% cv_button_class cv_location
   cv_variant %}`. This limitation appeared *with* #201 and is not in the questions document. **Filed as
   [#209](https://github.com/jacob-consulting/django-crud-views/issues/209)** (2026-10-21), weighing a label-mode
   segment in the key with a fallback (per mode: fine-tuning later, covers the non-additive ghost-vs-solid case)
   against one appended `icon-only` key (union: less code, one rule for all) — recommending the per-mode key,
   because the fallback makes it cost one table entry today while the additive rule cannot express a class swap.
3. **A jQuery-free `formset.js`** (option C of point 3). **Filed as
   [#210](https://github.com/jacob-consulting/django-crud-views/issues/210)**: 644 lines, one `$.ajax` plus jQuery
   selections as instance state, and — the part that lowers the risk — a documented surface that is *not*
   jQuery-shaped (the `cv:formset:row-added` event and "load jQuery"; the `X*` classes sit on `globalThis.cv` for
   the unit tests only). The original unknown stays: whether anything in the wild reaches into those classes. Low
   urgency here — the demo has no formset page.
4. **Something for drift** (point 5, options B/E), or at least option A for what is left. **Filed as
   [#211](https://github.com/jacob-consulting/django-crud-views/issues/211)**, with the three cases this theme hit
   in one upgrade (the `{% cv_filter_icon %}` `TemplateSyntaxError`, the silently dead `tags/icon.html` override,
   the `data-bs-dismiss` override that only worked by Bootstrap's accident) and two cheaper options than markers: a
   check for an override of a template the package no longer ships, and a `cv_template_overrides --diff` command for
   upgrade review. Recommends those two plus documenting the contract of the remaining templates.

5. ~~**An unreferenced template that hardcodes Bootstrap includes.**~~ **Done (#217).** `crud_views/detail/field.html`
   was a vendored copy of Bootstrap's `field.html` with four `bootstrap5/layout/...` includes, and nothing in the
   package rendered it. Filed as [#217](https://github.com/jacob-consulting/django-crud-views/issues/217) as a
   question (dead code or live?) with the exact greps; resolved as dead code in upstream commit 10d81ad, which
   removed the whole `crud_views/detail/` directory (`field.html` plus `widgets/{attrs,bool,display}.html`) and the
   `cv_is_true` / `cv_is_false` / `cv_is_list` filters that only those templates used. No template under
   `src/crud_views/templates/` contains `bootstrap5/` any more. The demo was unaffected either way; its guard test
   `test_form_and_detail_pages_use_no_bootstrap5_template` runs unskipped and green, and `crispy_bootstrap5` is out
   of the demo's `INSTALLED_APPS`.

### Upstream asks, round 2 (filed 2026-10-22): hooks that would remove layout overrides

| Issue | Hook | Tabler override it removes |
|---|---|---|
| [#239](https://github.com/jacob-consulting/django-crud-views/issues/239) **done (8fcb7f2)** | one frame template around the form; delete's protection alert as a snippet | `view_create`, `view_update`, `view_delete` `.content.html` → replaced by `snippets/form_frame.html` + `snippets/delete/protection_errors.html` |
| [#240](https://github.com/jacob-consulting/django-crud-views/issues/240) **closed, not planned** | `modal:root` / `modal:dialog` class keys | — `modal/shell.html` stays |
| [#241](https://github.com/jacob-consulting/django-crud-views/issues/241) **done (3d2ee82)** | accessible pagination, `page-previous` / `page-next` icons | `snippets/pagination.html` deleted; the theme maps the two icons, and its table footer pagination uses them too |
| [#242](https://github.com/jacob-consulting/django-crud-views/issues/242) **closed, not planned** | filter card class instead of `<br>`, heading with class key | — the two filter overrides stay |
| [#243](https://github.com/jacob-consulting/django-crud-views/issues/243) **done (73b5037)** | card blocks (title, content, actions) and class keys | `tags/card.html` stays (the footer is structure, as upstream decided), but now uses upstream's block names (`card_footer` → `card_actions`) and `card:root` / `card:body` / `card:title`; the theme registers `card:root` = `card` |
| [#244](https://github.com/jacob-consulting/django-crud-views/issues/244) **closed, not planned** | card row class, shared empty-state snippet | — `view_card.content.html` stays. Split out of it: [#246](https://github.com/jacob-consulting/django-crud-views/issues/246) **done (337b1f6)**, the stock empty text is translated; the theme's empty state uses the same msgid, so it shows German too (pinned by `test_empty_state_is_translated`) |

| [#250](https://github.com/jacob-consulting/django-crud-views/issues/250) **done (32a3533, PR #252)** | one data-driven alert template (`{% cv_alert %}`, `tags/alert.html`, text/list body snippets, `alert:*` class keys) for messages and the delete page | `tags/messages.html` and `snippets/delete/protection_errors.html` → one `tags/alert.html`; the related-objects alerts get the Tabler layout too |

Not filed: `table/bootstrap5.html` (the whole django-tables2 template in Tabler markup) stays a theme override.

### Theme follow-ups

- **Re-diff the 8 overrides whenever an upstream release touches `src/crud_views/templates`.** Two commits up to
  10d81ad do: 3fc4be6 (#213/#218) touched `tags/button/action.html` and 10d81ad (#217) deleted `crud_views/detail/`.
  Neither path is among the overrides, so they are still current. The drift surface is small but not empty: `tags/list_filter.html` and
  `tags/list_filter.inner.html` carry the pinned-filter contract, and `snippets/form_frame.html` must keep the
  `cv_form_body` block and leave the modal bare. (Until #239 the theme copied the create, update and delete
  `<form>`s here, and those copies missed #236 and #191; since 2026-10-22 the form is upstream's.) The others
  (`tags/card.html`, `view_card.content.html`, `modal/shell.html`,
  `table/bootstrap5.html`, `tags/alert.html`) are layout and markup.
- **The "no jQuery" claim is verified for pages without formsets only** (`tests.py:159`). If the demo ever gets a
  formset page, it needs jQuery loaded, and the theme's documentation already says a project must load it itself.

### Questions from the document that are now moot, or still unanswered

| Question (from "Not known / not tested") | State |
|---|---|
| 1. Were the object-detail icon settings meant to grow into a package-wide mechanism? | Moot — 0.30.0 unified them into one table |
| 2. Are the unused `cv_*_button` tags used in the wild? | Moot — removed in #201 |
| 3. Does external code rely on the core scripts' jQuery usage? | Still unknown; now only `formset.js` is affected |
| 4. Is the stock look (every toolbar button equal) deliberate? | Answered in practice: the maintainer accepted the icon-only primary action |
| 5. Was "point 5 matters most" the right call? | Borne out: #201 plus #204 took the theme from 19 overrides to 10 and removed every logic-copying one |
