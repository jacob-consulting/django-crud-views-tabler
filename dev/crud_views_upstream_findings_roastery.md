# Upstream findings from the Acme Roasters demo

Building the Acme Roasters back-office (apps `sales`, `catalog`, `roastery`, `shipping`, `showcase` under
`example/`) put the Tabler theme in front of nearly every django-crud-views feature: nested ViewSets, formsets,
conditional groups, workflow, polymorphic models, object detail packs, Guardian, resources, card views, custom
forms and the two django-crud-views-extensions widgets. This file collects every place where that needed a theme
CSS rule, a theme template override, or a workaround in the demo instead of an upstream hook, and every upstream bug
or awkwardness found on the way. Findings 4–5 are tracked in
[django-crud-views #319](https://github.com/jacob-consulting/django-crud-views/issues/319), finding 6 in
[#320](https://github.com/jacob-consulting/django-crud-views/issues/320), finding 7 in
[#322](https://github.com/jacob-consulting/django-crud-views/issues/322), findings 8–9 in
[#325](https://github.com/jacob-consulting/django-crud-views/issues/325), findings 10–11 in
[#326](https://github.com/jacob-consulting/django-crud-views/issues/326), and findings 12–14 and 16 in
[#327](https://github.com/jacob-consulting/django-crud-views/issues/327), findings 15 and 17 in
[#328](https://github.com/jacob-consulting/django-crud-views/issues/328), finding 18 in [#329](https://github.com/jacob-consulting/django-crud-views/issues/329)
(closed; adopted from [PR #345](https://github.com/jacob-consulting/django-crud-views/pull/345)), finding 22 in [#347](https://github.com/jacob-consulting/django-crud-views/issues/347)
(closed; implemented in [PR #348](https://github.com/jacob-consulting/django-crud-views/pull/348)), the first half of finding 23 in
[PR #336](https://github.com/jacob-consulting/django-crud-views/pull/336) (merged, no issue), finding 26 in
[#337](https://github.com/jacob-consulting/django-crud-views/issues/337) (closed), finding 27 in
[#314](https://github.com/jacob-consulting/django-crud-views/issues/314) (open, backlog; supersedes #311), finding 28 in
[#338](https://github.com/jacob-consulting/django-crud-views/issues/338) (closed; implemented in PR #342) and finding 29 in
[#339](https://github.com/jacob-consulting/django-crud-views/issues/339) (open). The remaining findings are candidates to
triage into issues for django-crud-views (and, where marked, django-crud-views-extensions). Finding 34 is tracked in
[#349](https://github.com/jacob-consulting/django-crud-views/issues/349) (closed by PR #350). Finding 21 is tracked in
[#346](https://github.com/jacob-consulting/django-crud-views/issues/346) (closed by PR #352; adopted here).
Findings 2, 3 and 19 are **DONE upstream** as of 2026-11-12: [#355](https://github.com/jacob-consulting/django-crud-views/issues/355)
(PR #358), [#356](https://github.com/jacob-consulting/django-crud-views/issues/356) (PR #359), and
[#354](https://github.com/jacob-consulting/django-crud-views/issues/354) (PR #357), respectively. Adopted here on
2026-11-13 against the editable sibling checkout at `52ae423e`: the customer form now uses `ValueToggle` directly
on `kind`, the tooltip wrapper already matches upstream, and numbered columns keep the matching Bootstrap defaults.
Findings 33 and 25 (its access half) are **DONE upstream** as of 2026-11-13:
[#362](https://github.com/jacob-consulting/django-crud-views/issues/362) (PR #364) and
[#361](https://github.com/jacob-consulting/django-crud-views/issues/361) (PR #365). Adopted here against the sibling
checkout at `4510cee9`: workflow transition buttons show their variant and icon, and the manage pages are on for the
manage group, whose only member is alex; the manage tables' overflow was then still open upstream and handled by theme CSS (fixed by #366, see below).
Findings 20 and 35 are **DONE upstream** as of 2026-11-14: [#360](https://github.com/jacob-consulting/django-crud-views/issues/360)
(PR #367) and [#366](https://github.com/jacob-consulting/django-crud-views/issues/366) (PR #373), followed on the
manage page by [#370](https://github.com/jacob-consulting/django-crud-views/issues/370) (PR #374, access trace),
[#372](https://github.com/jacob-consulting/django-crud-views/issues/372) (PR #376, Resource manage pages),
[#371](https://github.com/jacob-consulting/django-crud-views/issues/371) (PR #377) and
[#375](https://github.com/jacob-consulting/django-crud-views/issues/375) (PR #379). Adopted here on 2026-11-17 against
the sibling checkout at `8cc4c05a`: order lines use `QuerysetConditions` (the per-row script is gone), the theme
registers Tabler classes for the `manage:*` keys and drops the finding-25 overflow rule, and the shipment Resource has
a manage page. The child-tabs half of finding 23 was evaluated in
[#363](https://github.com/jacob-consulting/django-crud-views/issues/363) (phase 06.33) and concluded "keep downstream" (the issue is still open).

Upstream references (`path:line`) are against the sibling checkouts as of 2026-11-04: `../django-crud-views` `main`
@ `cf2bfc0f` ("Delete confirm checkbox spans the full row (#308) (#310)"; the demo was built from `b73337ce`, #309,
and nothing cited changed in between), `../django-crud-views-extensions` `main` @ `0d84859`. Paths without a repo
prefix are in django-crud-views; `ext:` marks the extensions repo; paths starting `src/crud_views_tabler/` or
`example/` are in this repo.

Severity: **blocker** (the feature cannot be shown without it), **annoyance** (works, but needs code a project
should not have to write, or breaks visibly without a theme fix), **cosmetic** (looks or reads wrong; harmless).
No finding is a blocker: everything the spec calls a must-have is in the demo.

The rule for this file: every theme CSS fix or override template, and every upstream bug or awkwardness, is logged
here in the same commit that introduces it. The older, theme-level asks (#208-#211 and round 2) and their status are
in [crud_views_upstream_status.md](crud_views_upstream_status.md).

## Summary

| # | Finding | Severity | What the theme / example does today |
|---|---|---|---|
| 1 | ["Show code" panel is example-only](#1-the-show-code-panel-is-example-only-upstream) | annoyance | own collector and lazy-loading panel in `example/config/` |
| 2 | [Tooltip recipe says to replace `init`](#2-the-tooltip-recipe-still-says-to-replace-init) | annoyance | **DONE** upstream #355 / PR #358; corrected recipe matches the theme's existing wrapper |
| 3 | [`Column1..12` hard-code `col-md-N`](#3-column1column12-hard-code-col-md-n) | cosmetic | **DONE** upstream #356 / PR #359; `form:column-N` registry keys; Tabler keeps the matching Bootstrap defaults |
| 4 | [Workflow badge is a solid Bootstrap pill](#4-workflow-badgeenum-values-are-bootstrap-colour-names-the-badge-is-a-solid-pill) | annoyance | resolved #319: theme registers `workflow:badge-<colour>` as `badge bg-<colour>-lt`; override removed |
| 5 | [Workflow page has no card frame, history table not responsive](#5-the-workflow-page-is-not-framed-and-its-history-table-is-not-responsive) | cosmetic | resolved #319: upstream frame and `.table-responsive`; theme CSS removed, `workflow:history-table` set |
| 6 | [One permission gates every workflow transition](#6-workflowviewpermissionrequired-has-one-permission-for-every-transition) | annoyance | resolved #320: the order workflow follows upstream's documented per-transition recipe |
| 7 | [No refusal message, `WorkflowForm.clean()` returns None, no transition helper](#7-workflow-no-refusal-with-message-hook-workflowformclean-returns-none-no-helper-outside-the-view) | annoyance | resolved #322: model hook, transition buttons and upstream `run_transition`; form subclass and helper deleted |
| 8 | [Card template has no block above the title](#8-the-card-template-has-no-block-above-the-title) | annoyance | resolved #325: the theme card gains `card_root`/`card_header`; the product card extends it |
| 9 | [Card list as landing page needs `cv_key = "list"`](#9-a-card-list-as-the-landing-page-needs-cv_key--list) | cosmetic | resolved #325: upstream documents the recipe; the demo keeps its `cv_key`/`cv_path`/`cv_home_key` overrides (no new API) |
| 10 | [Polymorphic create-select shows lower-case type names](#10-polymorphic-create-select-shows-lower-case-type-names) | cosmetic | resolved #326: upstream labels; Continue/layout retained |
| 11 | [Polymorphic detail cannot vary property groups per kind](#11-a-polymorphic-detail-view-cannot-give-each-kind-its-own-property-groups) | annoyance | resolved #326: direct model mapping; catalog/check verified |
| 12 | [Object detail prints stored value of a `choices` field](#12-object-detail-prints-the-stored-value-of-a-field-with-choices) | annoyance | resolved #327: plain field names show the choice label |
| 13 | [Object detail shows model `help_text` under values](#13-object-detail-shows-model-help_text-in-the-value-column) | cosmetic | resolved #327: help text back on the model, hidden on detail pages |
| 14 | [Object detail renders a blank text field as an empty row](#14-object-detail-renders-a-blank-text-field-as-an-empty-row) | cosmetic | resolved #327: blank fields keep their row and show a dash |
| 15 | [Accordion pack opens every panel closed](#15-the-accordion-detail-pack-opens-every-panel-closed) | annoyance | resolved #328: the green lot detail uses the accordion, first group open |
| 16 | [`ObjectDetailMixin` + `ObjectDetailViewPermissionRequired` is an MRO error](#16-objectdetailmixin-plus-objectdetailviewpermissionrequired-is-an-mro-error) | cosmetic | documented upstream #327; permission-required class alone |
| 17 | [`tabs.js` reads `globalThis.bootstrap`](#17-tabsjs-looks-up-globalthisbootstrap-directly) | annoyance | resolved #328: tabs init through `cv.adapters.tab`; no theme code needed |
| 18 | [Header icon is drawn beside a custom header template](#18-the-header-icon-is-drawn-beside-a-custom-header-template) | cosmetic | resolved in #329 / PR #345; customer detail uses `cv_icon_header = Icon.NONE` |
| 19 | [Conditional groups toggle only on a checkbox](#19-conditional-groups-only-toggle-on-a-boolean-checkbox) | annoyance | **DONE** upstream #354 / PR #357; adopted: `ValueToggle` on `Customer.kind`, native choice clearing; checkbox workaround removed |
| 20 | [No per-row conditional fields in formsets](#20-formsets-have-no-per-row-conditional-fields) | annoyance | **DONE** upstream #360 / PR #367; order lines use `QuerysetConditions` on the product's kind; `ProductSelect`, `clean()` and the row script removed |
| 21 | [Bare `<legend>` in toggle groups and formsets](#21-toggle-groups-and-formsets-render-a-bare-legend) | cosmetic | **DONE** #346 / PR #352; both legend hooks use the theme's `cv-tabler-section-legend` class |
| 22 | [Compact formset repeats labels on every row](#22-a-compact-table-like-formset-repeats-its-labels-on-every-row) | cosmetic | **DONE** #347 / PR #348; cupping scores use shared headings and labelled mobile rows |
| 23 | [Guardian child views need their own gate; no child tabs](#23-child-viewsets-under-a-guardian-parent-need-their-own-gate-no-page-tabs-for-children) | annoyance | parent gate implemented upstream (#336) and adopted (`CustomerGrantMixin` removed); child sections: upstream ViewSet Navigation (#381, PR #383, merged 2026-11-19) adopted for the customer as an owner header with tabs, the three child buttons removed |
| 24 | [Custom no-object permission needs an undocumented recipe](#24-a-no-object-custom-form-needs-an-undocumented-recipe-for-its-own-permission) | annoyance | **DONE** upstream #341 (PR #343); existing demo permission recipe documented and verified; startup check clean |
| 25 | [Manage pages were open to every user under DEBUG](#25-manage-pages-were-open-to-every-signed-in-user-while-debug-was-on) | annoyance | **DONE** upstream #361 / PR #365 (access); alex is the only manage-group member; table overflow fixed by #366 (`.table-responsive`), theme overflow rule removed |
| 26 | [`Table` forces `sequence` and always adds the actions column](#26-table-forces-sequence-and-always-adds-the-actions-column) | annoyance | resolved #337: tables declare `Meta.sequence` (the `__init__` workaround is gone); `Meta.exclude = ("actions",)` drops the column |
| 27 | [Second top-level ViewSet on a child model needs hand-made links](#27-a-second-top-level-viewset-on-a-child-model-needs-hand-made-links) | cosmetic | tracked in #314 (open, backlog); `render_number` and `get_success_url` reverse the nested URLs |
| 28 | [Two ViewSets on one model share every default label](#28-two-viewsets-on-one-model-share-every-default-label) | cosmetic | **DONE** — [PR #342](https://github.com/jacob-consulting/django-crud-views/pull/342) (#338); adopted in both subscription ViewSets; list-header overrides removed |
| 29 | [Snippet templates see the object, not the view](#29-snippet-templates-only-see-the-object-not-the-view) | cosmetic | **DONE** upstream #339 (closed 2026-11-10); adopted: duplicate message names the new draft; nested create heading names the customer |
| 30 | ext: [Datetimepicker assets on every page, need jQuery](#30-ext-the-datetimepicker-assets-load-on-every-page-and-need-jquery) | annoyance | project head include loads jQuery 3.7.1 |
| 31 | ext: [Typeahead skins read Bootstrap's `--bs-*` properties](#31-ext-the-typeahead-skins-read-bootstraps---bs--custom-properties) | annoyance | **DONE** ext #6 / 0.4.0; theme maps the `--cv-*` tokens on `:root, [data-bs-theme]`; `--bs-*` block removed |
| 32 | ext: [Datetimepicker keeps its own look](#32-ext-the-datetimepicker-keeps-its-own-look) | cosmetic | nothing |
| 33 | [Workflow transition buttons ignore `variant` and `icon`](#33-workflow-transition-buttons-ignore-the-transitions-variant-and-icon) | cosmetic | **DONE** upstream #362 / PR #364; order transitions show their variant and icon; theme registers `workflow:transition-<variant>` |
| 34 | [Compact formsets reject custom `Select` subclasses](#34-compact-formsets-reject-custom-select-subclasses) | cosmetic | **DONE** upstream #349 / PR #350; order lines use compact mode with the marked `ProductSelect` |
| 35 | [Manage page is one flat column of tables](#35-the-manage-page-is-one-flat-column-of-tables) | cosmetic | **DONE** upstream #366 / PR #373 (+ #370, #372); theme registers Tabler classes for `manage:*` and maps upstream's `--cv-*` tokens (#394) on the theme roots; users and the Access check card shown; shipment Resource manage page |
| 36 | [Object navbar has no class keys](#36-the-object-navbar-has-no-class-keys) | cosmetic | **DONE** upstream #384: six `navbar:*` keys; theme registers `navbar:nav` = `nav nav-bordered flex-wrap column-gap-4 row-gap-1`, `navbar:item` with `ms-0` and `navbar:link` with `gap-2`; the pill-to-tab CSS is gone, only the active colour and the view title size remain |
| 37 | [Object navbar checks each item with a fresh Guardian checker](#37-the-object-navbar-checks-each-item-with-a-fresh-guardian-checker) | cosmetic | **descoped**: tracked upstream as #385 (open); nothing here, eight extra queries per nested page for a grant-only user |
| 38 | [ViewSet Navigation's contract forbids the identity as the page heading](#38-viewset-navigations-contract-forbids-the-identity-as-the-page-heading) | cosmetic | **DONE** upstream #384: contract reworded, owner-as-page-heading recipe published; the theme's owner header (avatar, name as h1, tabs, view title as h2) already matches it, no change |

---

## Example project and documentation

### 1. The "show code" panel is example-only upstream

- **What happened:** the `{% snippet_panels %}` tag that renders "the code behind this page" lives in the upstream
  example project, not in the library. Every theme or demo that wants the panel copies it (the extensions repo
  already did). Hooking it in needed no new block: with `CRUD_VIEWS_EXTENDS` pointing at the project's own template,
  the panel goes below the theme page's `content` block and the "Show code" toggle into its `actions` block
  (`{{ block.super }}` keeps `cv_context_actions`). Modal partials render `cv_content_template` without the extends
  chain, so the panel never shows inside a modal. The view is in the context as `view`, which is all a collector
  needs (`type(view).__module__` names the app).
- **Where:** `examples/bootstrap5/project/templatetags/example_tags.py:52` (`snippet_panels`), used at
  `examples/bootstrap5/project/templates/project/crud_views.html:41`; copied in
  `ext:examples/bootstrap5/project/templatetags/example_tags.py`.
- **What we did:** our own collector in the example project, `example/config/showcode.py` (a fixed file set per app,
  the app must live in `example/`, settings.py only as a whitelist of assignments), and the `showcode` tag library in
  `example/config/templatetags/`. The crud page carries only a collapsed shell; `example/static/acme/code-panel.js`
  fetches the highlighted sources from `/_code/<app_label>/` (login required, label checked against the app registry)
  the first time the panel opens. Inlining them, as upstream's tag does, put every label the app can render into the
  page: `assertContains`/`assertNotContains` tests then pass or fail on the source rather than the rendered page, and
  a `sales` page grew by about 390 KB. Pygments uses CSS classes; `/_code/pygments.css` scopes a light and a dark
  style by `data-bs-theme`.
- **Suggested upstream change:** ship the tag (or a documented recipe) in the library, loading the sources on demand.
- **Severity:** annoyance.

### 2. The tooltip recipe still says to replace `init`

- **Status: DONE upstream** — [issue #355](https://github.com/jacob-consulting/django-crud-views/issues/355)
  closed by [PR #358](https://github.com/jacob-consulting/django-crud-views/pull/358), merged as `2c84307e`
  on 2026-11-12. The corrected recipe sets a context-toolbar placement default and delegates to the original
  initializer, preserving explicit placement and lifecycle safeguards. A regression test executes the documented
  snippet; production JavaScript is unchanged.
- **Local status:** the wrapper is gone. Since upstream #398 (2026-11-22) the theme registers the placement
  (`register_tooltip_placements({"context": "bottom"})`) and `tabler-adapters.js` is deleted.

- **What happened:** the documented way to add per-location tooltip configuration is to assign
  `cv.adapters.tooltip.init = ...`. That drops upstream's Bootstrap transition guard in the original `init`; the
  tooltip object also carries `hide`/`dispose`, so replacing the whole object (the other example) is worse.
- **Where:** `docs/reference/javascript.md:142` (assigns `init`) and `:123` (`cv.adapters.tooltip = {init() {}}`).
- **What we did:** the theme wraps `init` and calls the original
  (`src/crud_views_tabler/static/crud_views_tabler/tabler-adapters.js`).
- **Suggested upstream change:** change the recipe to wrap the original `init`, or expose a supported per-location
  hook so nobody needs to touch `init`.
- **Severity:** annoyance.

### 3. `Column1..Column12` hard-code `col-md-N`

- **Status: DONE upstream** — [issue #356](https://github.com/jacob-consulting/django-crud-views/issues/356)
  closed by [PR #359](https://github.com/jacob-consulting/django-crud-views/pull/359), merged as `52ae423e`
  on 2026-11-12. The helpers resolve `form:column-1` through `form:column-12` from the existing class registry
  at render time, preserving `col-md-N` defaults and additive caller classes. Theme and project overrides can
  supply complete class strings or suppress them with an empty string or `None`.
- **Local status:** no override is needed for Tabler, which uses the same grid.

- **What happened:** the crispy layout helpers `Column1` ... `Column12` set `css_class = "col-md-N"`. Right for
  Tabler (same grid as Bootstrap 5), but a theme on another grid cannot change the breakpoint or the class prefix
  without subclassing every helper.
- **Where:** `src/crud_views/lib/crispy/table.py:4` (`Column1`, and the eleven after it).
- **What we did:** nothing.
- **Suggested upstream change:** a documentation note, or a setting for the breakpoint.
- **Severity:** cosmetic.

## Workflow

### 4. Workflow `BadgeEnum` values are Bootstrap colour names; the badge is a solid pill

- **Implemented upstream:** [issue #319](https://github.com/jacob-consulting/django-crud-views/issues/319)
  (closed 2026-11-05), [PR #323](https://github.com/jacob-consulting/django-crud-views/pull/323) (phase 06.12, merge
  `cb35b1aa`); not a claim about a published release. Themeable workflow state badges, shared with finding 5.
- **Adopted here:** in `c3a4e83`. The theme registers `workflow:badge-<colour>` → `badge bg-<colour>-lt` for every
  `BadgeEnum` value in `src/crud_views_tabler/buttons.py` (only when `crud_views_workflow` is installed, see
  `apps.py`); the `crud_views_workflow/badge.html` override is deleted. Tested in
  `tests/crud_views_tabler/test_theme.py` (`test_all_state_colours_are_light_badges`).

- **What happened:** `BadgeEnum` is documented as "Bootstrap contextual colours for state badges" (`primary`,
  `success`, `danger`, `light`, `dark`, ...), and `crud_views_workflow/badge.html` pastes the value into
  `badge rounded-pill text-bg-<colour>`, a solid pill. Tabler's status badges are the light variants
  (`bg-green-lt`, ...). There is no hook for the class, and CSS could only restyle `text-bg-*` colour by colour, on
  every such badge of a project.
- **Where:** `src/crud_views_workflow/lib/enums.py:10` (`BadgeEnum`),
  `src/crud_views_workflow/templates/crud_views_workflow/badge.html:1`, rendered by `WorkflowModelMixin.get_state_badge`
  (`src/crud_views_workflow/lib/mixins.py:37`).
- **What we did before #319:** a one-line theme override, `src/crud_views_tabler/templates/crud_views_workflow/badge.html`
  (`badge bg-<colour>-lt`; every `BadgeEnum` value has a `-lt` class in Tabler 1.6.1), tested in
  `tests/crud_views_tabler/test_theme.py`. It is deleted now (see "Adopted here").
- **Suggested upstream change:** a class key for the badge (`workflow:badge` → `badge rounded-pill text-bg-{colour}`),
  or let `STATE_BADGES` values be class strings.
- **Severity:** annoyance.

### 5. The workflow page is not framed, and its history table is not responsive

- **Implemented upstream:** [issue #319](https://github.com/jacob-consulting/django-crud-views/issues/319)
  (closed 2026-11-05), [PR #323](https://github.com/jacob-consulting/django-crud-views/pull/323) (phase 06.12, merge
  `cb35b1aa`); not a claim about a published release. The action form uses the shared form frame and the history table is responsive, shared with finding 4.
- **Adopted here:** in `c3a4e83` the sideways-scroll CSS was removed from `crud_views_tabler.css`; upstream's
  `.table-responsive` wrapper (`workflow:history-wrapper`) and the form frame (a card around the action form) now
  apply, asserted in `test_theme.py` (`test_action_frame_history_order_and_error_ownership`). The rendered order
  workflow page's history table was a bare `table` while the theme's list tables are `table table-vcenter card-table`,
  so the theme now sets `workflow:history-table` to `table table-vcenter` (`buttons.py`; `card-table` left out
  because the history is not inside a card), tested by `test_history_table_matches_the_theme_list_table`.

- **What happened:** `view_workflow.content.html` renders the history and the form straight into the page, not
  through `crud_views/snippets/form_frame.html`, so under the theme the workflow page has no card while every
  create/update/delete/custom-form page does. The history is a bare `<table class="table">` with no
  `.table-responsive` wrapper and no class of its own; at 390 px it was 549 px wide and the whole page scrolled
  sideways.
- **Where:** `src/crud_views_workflow/templates/crud_views_workflow/view_workflow.content.html:3-5`,
  `view_workflow.history.html:6` (the table), `view_workflow.action.html:7` (the form).
- **What we did before #319:** theme CSS (`crud_views_tabler.css`): below 768 px the content container that held such
  a table (`.page-body > .container-xl:has(> table.table)`) got `overflow-x: auto`, so it scrolled instead of the
  page; the table stayed a table, so a narrow one still spanned the full width (`display: block` on the table would
  have shrunk it). The scrollbar sat at the bottom of the content, not under the table. There was no frame: the order
  page has its own history and transition buttons; the workflow page was the fallback for steps that need a comment.
  The CSS is removed now (see "Adopted here").
- **Suggested upstream change:** use the form frame for the action form, wrap the history in `.table-responsive`
  (or a `workflow:history` class key).
- **Severity:** cosmetic.

### 6. `WorkflowViewPermissionRequired` has one permission for every transition

- **Implemented upstream:** [issue #320](https://github.com/jacob-consulting/django-crud-views/issues/320)
  (closed 2026-11-06), [PR #324](https://github.com/jacob-consulting/django-crud-views/pull/324) (phase 06.13, merge
  `d7c8e170`); not a claim about a published release. The opt-in per-transition permission recipe is documented and tested; the default `"change"` gate stays.
- **Adopted here:** the code was already upstream's documented opt-in recipe (`docs/reference/workflow_view.md`:
  `cv_permission = "view"`, django-fsm `permission=` per transition, `cv_action_enabled` returning
  `obj is None or obj.workflow_has_any_possible_transition(user)`), so it is unchanged; the `OrderWorkflowView` module
  docstring (`example/sales/views/order_actions.py`) now points at that recipe.

- **What happened:** the workflow view checks one `cv_permission` (`"change"`) before any transition is offered. The
  roastery's Roasters may take one step (confirmed → roasted) and otherwise only view orders. django-fsm's own
  `permission=` on `@transition` supports per-step rules, and upstream filters the offered steps through
  `get_available_user_state_transitions(user)`, so that part works; but the view-level gate has to be lowered to
  `"view"` for it to matter, which nothing documents.
- **Where:** `src/crud_views_workflow/lib/views.py:147` (`cv_permission = "change"`),
  `src/crud_views_workflow/lib/mixins.py:84` (`workflow_get_possible_transitions`).
- **What we did:** `OrderWorkflowView.cv_permission = "view"`; each transition carries `permission=may_change_order`
  or `may_roast_order` (`example/sales/models.py`); `cv_action_enabled` disables the workflow action when the user has
  no step left (`example/sales/views/order_actions.py`). A disallowed step posted anyway is not a choice of the form,
  so it fails validation.
- **Suggested upstream change:** document the `permission=` + `cv_permission = "view"` recipe, or make the default
  gate "any possible transition".
- **Severity:** annoyance.

### 7. Workflow: no refusal-with-message hook, `WorkflowForm.clean()` returns None, no helper outside the view

- **Implemented upstream:** [issue #322](https://github.com/jacob-consulting/django-crud-views/issues/322)
  (closed 2026-11-06), [PR #332](https://github.com/jacob-consulting/django-crud-views/pull/332) (phase 06.13.1, merge
  `fa7cc2d9`); not a claim about a published release. Model business-validation hook, opt-in transition buttons, `clean()` return fix and a reusable execution helper.
- **Adopted here:** `Order.workflow_check_transition` raises `ValidationError(confirm_problem())` for `wf_confirm`
  (`example/sales/models.py`; the guard inside `wf_confirm` stays for direct calls); `OrderWorkflowView` uses
  upstream's `WorkflowForm` with `cv_transition_presentation = "buttons"`, so Confirm shows disabled with its reason;
  `get_initial` and the order page's `?transition=` query string are gone (a step needing a comment links to the
  plain workflow page, where the user types the comment and clicks that step's button). The seed calls upstream's
  `crud_views_workflow.lib.run_transition` and backdates the `WorkflowInfo` row (`example/sales/seed.py`).
  `OrderWorkflowForm` and `example/sales/workflow.py` are deleted. Tested in `example/sales/tests/test_orders.py`
  (`OrderWorkflowTests`, `SeedHistoryTests`).

- **What happened:** (1) "Confirm only with at least one line" can be a django-fsm `conditions=[...]`, but then the
  step silently disappears and a posted confirm fails as "Select a valid choice". To show a reason the project has to
  subclass `WorkflowForm`. (2) `WorkflowForm.clean()` returns `None` instead of `cleaned_data`, so a subclass that
  writes `cleaned = super().clean()` crashes with `'NoneType' object has no attribute 'get'`. (3) Running a
  transition from code (seed data, a scheduled job) with its `WorkflowInfo` row means copying
  `WorkflowView.cv_form_valid`.
- **Where:** `src/crud_views_workflow/lib/forms.py:62` (`clean`), `src/crud_views_workflow/lib/views.py:85`
  (`cv_form_valid`).
- **What we did before #322:** `OrderWorkflowForm.clean()` added the reason to the `transition` field
  (`example/sales/forms.py`), and `example/sales/workflow.py:run_transition` mirrored the view for the seed data. Both
  are deleted now (see "Adopted here").
- **Suggested upstream change:** `clean()` returns `cleaned_data`; a `custom={"refuse": callable}` (or a model hook
  `workflow_check_transition(name) -> str | None`) shown as a form error; a public `run_transition(obj, name, user,
  comment)` used by the view itself.
- **Severity:** annoyance.

## Card views

### 8. The card template has no block above the title

- **Implemented upstream:** [issue #325](https://github.com/jacob-consulting/django-crud-views/issues/325)
  (closed 2026-11-06), [PR #330](https://github.com/jacob-consulting/django-crud-views/pull/330) (phase 06.14, merge
  `f693a38a`); not a claim about a published release. Empty `card_root` and `card_header` insertion blocks, shared with finding 9.
- **Adopted here:** the theme card (`src/crud_views_tabler/templates/crud_views/tags/card.html`) has the two new
  blocks in upstream's positions (`card_root` first in the root `.card`, `card_header` first in `.card-body`), and
  `example/catalog/templates/catalog/product_card.html` extends it: stripe in `card_root`, badge row in
  `card_header`, link in `card_title`, price footer ahead of `{{ block.super }}` in `card_actions`. One visible
  difference: the heading now takes the theme's `card:title` class (`card-title`, which Tabler gives a 1rem bottom
  margin), so the old `mb-1` is restored by an example CSS rule, `[data-product-card] ~ .card-body .card-title` in
  `example/static/acme/acme.css` (tested in `catalog.tests.ProductCardCssTests`). Theme tests: `CardThemeTests` (blocks empty by default, filled in place).

- **What happened:** the product card (type badge row above the title, a `card-status-top` stripe as a direct child of
  `.card`) cannot be built by extending `crud_views/tags/card.html`: `card_content` renders below the title, and
  nothing sits at the card root. The `card:root` / `card:body` class keys exist, but they are global, and putting the
  badge row into `card_title` would nest block elements in the heading.
- **Where:** `src/crud_views/templates/crud_views/tags/card.html:4-8` (class keys `card:root`, `card:body`, blocks
  `card_title`, `card_content`, `card_actions`); `docs/reference/card-list-view.md:158` ("Custom Card Template").
- **What we did before #325:** `example/catalog/templates/catalog/product_card.html` replaced the card and rendered the actions
  itself with `{% cv_card_action_group %}` and the `button/container.html` include, as the theme's card does.
- **Suggested upstream change:** a `card_header` block before the title and a `card_root` block (first child of the
  root element), so projects extend the card instead of copying its action plumbing.
- **Severity:** annoyance.

### 9. A card list as the landing page needs `cv_key = "list"`

- **Implemented upstream:** [issue #325](https://github.com/jacob-consulting/django-crud-views/issues/325)
  (closed 2026-11-06), [PR #330](https://github.com/jacob-consulting/django-crud-views/pull/330) (phase 06.14, merge
  `f693a38a`); not a claim about a published release. The existing cards-first, table-secondary configuration is documented and tested, with no `cv_default_list` API; shared with finding 8.
- **Adopted here:** the recipe is upstream's documented one (`docs/reference/card-list-view.md`), so the overrides
  stay as they are; `ProductCardListView` and `ProductTableListView` in `example/catalog/views.py` now point to it
  in comments.

- **What happened:** `CardListView` is `cv_key = "card"`, `cv_path = "card"`; "home", the cancel/success keys and the
  breadcrumbs all point at `list`. A ViewSet whose default list is the cards (with a table beside it) has to set
  `cv_key = "list"`, `cv_path = ""` on the card view, give the table view another key, and set
  `cv_home_key = "list"` on it. There is no semantic icon for a second list view either, so the table view uses
  `cv_icon_action = "tabler:table"`.
- **Where:** `src/crud_views/lib/views/card.py:22-23`, `src/crud_views/lib/view/base.py:104` (`cv_home_key`).
- **What we did before #325:** the overrides above (`example/catalog/views.py`); they work, and they are still what
  upstream's recipe prescribes.
- **Suggested upstream change:** a documented recipe for "two list views on one ViewSet" (or a `cv_default_list`).
- **Severity:** cosmetic.

## Polymorphic

### 10. Polymorphic create-select shows lower-case type names

- **Resolved:** [upstream issue #326](https://github.com/jacob-consulting/django-crud-views/issues/326),
  verified against phase 06.15 source on 2026-11-06; not a claim about a published release.
- **What happened:** the Type choices used lower-case `ContentType.name`; the consumer rewrote every label.
- **Upstream change:** `capfirst(ct.name)` changes only the first character and preserves the content-type IDs.
- **Adopted here:** removed `ProductContentTypeForm.__init__`; the subclass, `Continue` submit label and
  `Row(Column4("polymorphic_ctype_id"))` remain. The real selector test checks exact IDs/labels and presentation.
- **Verification:** the source-bound catalog suite passed all 18 tests in 5.742s on Python 3.14.7 / Django 6.1.2;
  `check --fail-level WARNING` reported no issues (0 silenced). See finding 11 for source provenance.
- **Severity:** cosmetic (resolved in the verified source).

### 11. A polymorphic detail view cannot give each kind its own property groups

- **Resolved:** [upstream issue #326](https://github.com/jacob-consulting/django-crud-views/issues/326),
  verified against phase 06.15 source on 2026-11-06; not a claim about a published release.
- **What happened:** a dummy Beans list satisfied the static check while `property_display` chose by runtime type.
- **Adopted here:** `ProductDetailView.cv_property_display = PROPERTY_DISPLAY`; removed the override and dummy list.
  Existing Coffee/Equipment/Subscription, Commerce/About groups, stock rules, breadcrumbs and view composition remain.
- **Verification:** 18 catalog tests passed in 5.742s, including sequential Beans/Equipment/Subscription/Beans
  details with actual values and sibling-field absence, stock visibility, all typed forms, permission denials,
  and checks of the real mapping plus invalid non-first Equipment/Subscription values/properties and restoration.
  `check --fail-level WARNING` passed with no issues (0 silenced). The tracer passed twice (1.037s and 0.932s).
- **Provenance:** the execution-only temporary `run_catalog.py` validates explicit roots,
  all five package import paths and required test IDs in the same process as each Django command. Core,
  object-detail and polymorphic imports came from a django-crud-views worktree's `src`
  at upstream `1d7a0c90e7b1f3c5f8ede748b41464bca05e4290`. Both configured widgets came from a clean detached
  checkout of `https://github.com/jacob-consulting/django-crud-views-extensions.git` at
  `0d84859a08b8bc706a877ce25c89da81d1321bfa`, project version 0.3.2. This is the historical report revision,
  not a Git revision from the editable-path lockfile. No dependency/settings/demo-data edits or installations.
  Commands: launcher modes `catalog` (`test catalog`) and `check` (`check --fail-level WARNING`), with explicit
  phase, extension and consumer roots; logs are retained beside the launcher. Upstream plan 03 separately passed
  10,175 tests on Django 5.2 (one Django-6-only skip), 471 focused tests each on Django 4.2/6.0, and strict docs build.
- **Severity:** annoyance (resolved in the verified source).

## Object detail

### 12. Object detail prints the stored value of a field with `choices`

- **Implemented upstream:** [issue #327](https://github.com/jacob-consulting/django-crud-views/issues/327)
  (closed 2026-11-07), [PR #333](https://github.com/jacob-consulting/django-crud-views/pull/333) (phase 06.16, merge
  `8df4917e`); not a claim about a published release. `PropertyConfig.choices_display` (default `True`)
  renders the choice label for scalar and single-object FK/O2O paths, keeps the automatic title, and passes the
  stored code to badge colour/label maps; `x("process", choices_display=False)` restores the raw value.
- **Adopted here:** `process`, `roast_level`, `interval`, `bag_size` (`example/catalog/views.py`), the green lot's
  `process` (`example/roastery/views.py`) and the customer's `payment_terms` are plain field names; the
  hand-written titles are gone (the field names give the same titles). `test_detail_shows_choice_labels_and_no_model_help_text`
  checks "Net 60" (not `net_60`) under "Payment terms"; the catalog tests still find the process label.
- **What happened:** `"process"` renders `washed`, not `Washed`; the resolver does not use `get_FOO_display`. Showing
  the label needs `x("get_process_display", title=...)` per choice field, plus a hand-written title.
- **Where:** `src/crud_views_object_detail/lib/resolvers.py:171` (`resolve_property`).
- **What we did before #327:** every such property points at `get_<field>_display` with an explicit title.
- **Suggested upstream change:** when the model field has `choices`, resolve to the display value by default.
- **Verification:** against the `../django-crud-views` checkout at `33bcaf44` (phase 06.17 branch, which contains
  the #333 merge): 197 example tests, 79 theme tests, 34 crispy_tabler tests and `check --fail-level WARNING` pass.
- **Severity:** annoyance (resolved in the upstream source).

### 13. Object detail shows model `help_text` in the value column

- **Implemented upstream:** [issue #327](https://github.com/jacob-consulting/django-crud-views/issues/327)
  (closed 2026-11-07), [PR #333](https://github.com/jacob-consulting/django-crud-views/pull/333) (phase 06.16, merge
  `8df4917e`); not a claim about a published release. Model help text is hidden by default; precedence is
  property `detail` → view `cv_object_detail_show_help_text` → setting `CRUD_VIEWS_OBJECT_DETAIL_SHOW_HELP_TEXT`
  → `False`.
- **Adopted here:** "ISO country code, e.g. DE." is back on `Customer.country` and `Address.country`
  (migration `sales/0005_country_help_text`); the two form `__init__` overrides that set it are gone. The demo keeps
  the default (no `CRUD_VIEWS_OBJECT_DETAIL_SHOW_HELP_TEXT`); the customer test checks the text is on the edit form
  and not on the detail page.
- **What happened:** a field's `help_text` (e.g. "ISO country code, e.g. DE.") is printed under its value on the
  detail page, where it reads as noise.
- **Where:** `src/crud_views_object_detail/lib/resolvers.py:155-157`.
- **What we did before #327:** moved the help text from the model to the form field (`example/sales/forms.py`).
- **Suggested upstream change:** an option to omit help text on detail pages (or omit it by default).
- **Severity:** cosmetic (resolved in the upstream source).

### 14. Object detail renders a blank text field as an empty row

- **Implemented upstream:** [issue #327](https://github.com/jacob-consulting/django-crud-views/issues/327)
  (closed 2026-11-07), [PR #333](https://github.com/jacob-consulting/django-crud-views/pull/333) (phase 06.16, merge
  `8df4917e`); not a claim about a published release. The stock `char`, `text` and `default` value
  templates show the muted em dash for `""` as for `None` (rows are kept; `0`/`False` stay values). No hide-empty
  option was added.
- **Adopted here:** `CustomerDetailView.property_display` no longer drops blank `phone`, `notes`, `company` and
  `vat_id`; it only picks the wholesale or consumer groups, and a blank field shows the dash.
  `test_detail_shows_a_dash_for_blank_optional_rows` checks the dash sits in the Phone and Notes value cells.
- **What happened:** the text type shows a dash only for `None`. A blank `CharField`/`TextField` (`""`, Django's
  convention for an empty string field) renders as a label with nothing beside it; a customer without phone or
  notes showed two empty rows.
- **Where:** `src/crud_views_object_detail/templates/crud_views_object_detail/types/default/text.html:1`
  (`{% if value is None %}`).
- **What we did before #327:** `CustomerDetailView.property_display` leaves `phone`, `notes`, `company` and `vat_id` out when
  they are blank (`example/sales/views/customers.py`).
- **Suggested upstream change:** treat `""` like `None` in the text type, or a per-property / setting "hide empty".
- **Severity:** cosmetic (resolved in the upstream source).

### 15. The accordion detail pack opens every panel closed

- **Implemented upstream:** [issue #328](https://github.com/jacob-consulting/django-crud-views/issues/328)
  (closed 2026-11-07), [PR #335](https://github.com/jacob-consulting/django-crud-views/pull/335) (phase 06.17, merge
  `be449c57`); not a claim about a published release. The accordion pack opens the first group initially; users can still close it. Shared with finding 17.
- **Adopted here:** `LotDetailView` (`example/roastery/views.py`) uses `cv_object_detail_layout = "accordion"`; its
  first group, "Origin and producer", opens initially. `test_detail_is_an_accordion_with_the_first_group_open` pins it.
- **Note:** upstream's count badge on each accordion header is the solid `text-bg-secondary`, not the theme's light
  badges. Left as is; no theme CSS added.

- **What happened:** with `cv_object_detail_layout = "accordion"` a detail page shows only the group titles and an
  "N properties" badge until each panel is clicked; the docs say "Accordions remain initially collapsed; the tab
  `selected` flag does not open them". For a page whose point is its facts that reads as an empty page.
- **Where:** `src/crud_views_object_detail/templates/crud_views_object_detail/layouts/accordion/group.html:5`
  (`accordion-button collapsed`), `docs/reference/object_detail_layout_packs.md:130`.
- **What we did before #328:** the green lot detail used `card-rows` instead (products use the project default `tabs-vertical`,
  customers `split-card`).
- **Suggested upstream change:** open the group flagged `selected` (or the first one), like the tab packs.
- **Severity:** annoyance.

### 16. `ObjectDetailMixin` plus `ObjectDetailViewPermissionRequired` is an MRO error

- **Implemented upstream:** [issue #327](https://github.com/jacob-consulting/django-crud-views/issues/327)
  (closed 2026-11-07), [PR #333](https://github.com/jacob-consulting/django-crud-views/pull/333) (phase 06.16, merge
  `8df4917e`); not a claim about a published release. Documentation only, as suggested: the object detail
  docs warn that `ObjectDetailView`/`ObjectDetailViewPermissionRequired` already include `ObjectDetailMixin`. No
  class hierarchy change; nothing to adopt here.

- **What happened:** a detail view declared `(BreadcrumbMixin, ObjectDetailMixin, ObjectDetailViewPermissionRequired)`
  raises "Cannot create a consistent method resolution order": the permission-required class already includes the
  mixin, while the plain `DetailViewPermissionRequired` needs it added (the catalog's product detail does).
- **Where:** `src/crud_views_object_detail/lib/views.py:10` (`ObjectDetailViewPermissionRequired` bases).
- **What we did:** use the permission-required class alone.
- **Suggested upstream change:** state this in the object detail docs next to the mixin recipe.
- **Severity:** cosmetic.

### 17. `tabs.js` looks up `globalThis.bootstrap` directly

- **Implemented upstream:** [issue #328](https://github.com/jacob-consulting/django-crud-views/issues/328)
  (closed 2026-11-07), [PR #335](https://github.com/jacob-consulting/django-crud-views/pull/335) (phase 06.17, merge
  `be449c57`); not a claim about a published release. Object-detail tabs initialise through the theme adapters (`cv.adapters`) instead of `globalThis.bootstrap`. Shared with finding 15.
- **Adopted here:** no theme code needed: upstream's `cv.bootstrapAdapters` now includes `tab`. Since upstream #398
  (2026-11-22) the theme assigns no adapter at all and registers its namespace instead, so the stock set, `tab`
  included, resolves `window.tabler`. `test_upstream_stock_adapters_cover_what_the_theme_script_did` pins the
  upstream half. Not checked in a browser.

- **What happened:** the object-detail tab initialiser calls `globalThis.bootstrap?.Tab`, bypassing `cv.adapters`.
  Tabler exposes Bootstrap only as `window.tabler`, so the init silently does nothing. The tabs still switch
  (Bootstrap's data API in Tabler's bundle handles `data-bs-toggle="pill"`), but the keyboard handling the init is
  for is lost.
- **Where:** `src/crud_views_object_detail/static/crud_views_object_detail/js/tabs.js:29`, `:41`.
- **What we did before #328:** nothing; not worth a theme shim.
- **Suggested upstream change:** resolve `Tab` through an adapter like modal/tooltip/collapse.
- **Severity:** annoyance.

### 18. The header icon is drawn beside a custom header template

- **Upstream tracking:** [django-crud-views #329](https://github.com/jacob-consulting/django-crud-views/issues/329) —
  resolved by [PR #345](https://github.com/jacob-consulting/django-crud-views/pull/345), squash-merged as
  `fe21953e` on 2026-11-10; adopted here.
- **What happened:** `cv_header_template` replaces only the heading text; the ViewSet's header icon was still drawn
  before it, so the customer page showed the shop icon and then the customer's avatar. Previously an empty string
  fell back to the ViewSet icon, requiring a `cv_get_header_icon()` override returning `None`.
- **Where:** upstream `CrudView.cv_get_header_icon()` in `src/crud_views/lib/view/base.py`; the theme renders it in
  the `page_title` block of `src/crud_views_tabler/templates/crud_views_tabler/page.html`.
- **What we did:** import `Icon` from `crud_views.lib.icons` and set `CustomerDetailView.cv_icon_header = Icon.NONE`
  in `example/sales/views/customers.py`; remove the getter workaround. The existing customer-header regression
  verifies that the avatar remains and the inherited SVG is absent. No theme template override is needed.
- **Upstream contract:** `Icon.NONE` (empty string) suppresses; omitted values, `None` and `Icon.VIEWSET_DEFAULT`
  inherit. Custom header content and dynamic getter overrides remain independent. Other empty-string declarations
  that need inheritance must migrate to `None` or `Icon.VIEWSET_DEFAULT`.
- **Validation:** all 26 customer tests pass with four workers; `manage.py check --fail-level WARNING` is clean.
- **Severity:** cosmetic (resolved).

## Conditional groups and formsets

### 19. Conditional groups only toggle on a boolean checkbox

- **Status: DONE upstream** — [issue #354](https://github.com/jacob-consulting/django-crud-views/issues/354)
  closed by [PR #357](https://github.com/jacob-consulting/django-crud-views/pull/357), merged as `6c106ccd`
  on 2026-11-12. `ValueToggle(name, values)` supports native single-select and radio controllers, including
  several groups sharing a controller and groups matching multiple values. Bounded choice-field clearing
  inference preserves explicit `empty_values` overrides and trusted server-disabled values.
- **Adopted here:** `CustomerForm` exposes the model's `kind` select and shares one
  `ValueToggle("kind", values=[Customer.Kind.WHOLESALE])` between `ConditionalGroup` and `ToggleGroup`.
  The transient `is_wholesale` field, initial-value seeding, `clean()` mapping and explicit `empty_values` are
  removed. Upstream clears inactive text fields to `""` and nullable choice fields to `None`. Tests in
  `example/sales/tests/test_customers.py` cover create/edit selection, required wholesale terms, switching kinds,
  stale or invalid inactive choices, and refusal of missing/invalid kinds without changing the stored customer.
  Per-row formset conditions (finding 20) remain a separate request.

- **What happened:** `ConditionalGroup` takes a `ToggleSource` that reads a boolean (`ModelFieldToggle` /
  `UIFieldToggle`), and `toggle.js` binds to a *checkbox*. The roastery's `Customer.kind` is a two-value choice
  (wholesale / consumer), so it cannot drive the group. The group also refuses fields whose form field is not a plain
  text/number pair (a `TypedChoiceField` such as `price_tier`) until `empty_values` is given explicitly.
- **Where:** `src/crud_views/lib/conditional/toggle.py:24` (`ToggleSource.is_on`),
  `src/crud_views/lib/conditional/group.py:13` (`resolve_conditional_empty_value`),
  `src/crud_views/static/crud_views/js/toggle.js:23` (`findCheckboxes`).
- **What we did before #354:** the customer form declared a transient `is_wholesale` checkbox (`UIFieldToggle`), derived
  `Customer.kind` from it in `clean()`, seeded it from the stored kind when editing, and passed `empty_values` for the
  choice fields (`example/sales/forms.py`).
- **Suggested upstream change:** a toggle source that compares a field to a value (`ValueToggle("kind", "wholesale")`),
  with the JS reading a select/radio, and choice fields supported by the empty-value resolver.
- **Severity:** annoyance.

### 20. Formsets have no per-row conditional fields

- **Status: DONE upstream** — [issue #360](https://github.com/jacob-consulting/django-crud-views/issues/360) closed by
  [PR #367](https://github.com/jacob-consulting/django-crud-views/pull/367) (phase 06.30, merge `9e421a06`, 2026-11-13).
  `QuerysetConditions(controller, *, conditional_key, keys, allow_unmatched=False)` declares the categories of a native
  `ModelChoiceField`; `.when(*keys)` is the toggle of a `ConditionalGroup`. The conditional key is a direct attribute
  or a queryset annotation of the offered objects, never the label or a fixed PK list. Strict by default: an offered
  object whose key is not declared raises `QuerysetConditionCoverageError` on render and is a form error on POST.
  Compact rows keep the controlled cells visible and disable them (`cv-data-toggle-disable-only`); ordinary rows hide
  them. Every row (also rows added later) follows its own prefixed controller; a successful save clears inactive
  fields on the server, with or without JavaScript.
- **Adopted here (2026-11-17, sibling checkout `8cc4c05a`):** each polymorphic `Product` kind carries a class
  attribute `order_line_kind` (`"beans"`, `"equipment"`, `"subscription"`, base `"product"`;
  `example/catalog/models.py`), which is the conditional key: polymorphic querysets yield the real subclass, so the
  attribute needs no annotation and no query. `example/sales/forms.py` declares
  `LINE_PRODUCT = QuerysetConditions("product", conditional_key="order_line_kind", keys=(...all four...))` and
  `OrderLineForm(ConditionalGroupModelForm)` has one group, `BEANS_ONLY` → `grind`, `bag_size`. All four kinds are
  declared, so a subscription line from "Run subscriptions" (offered as the line's current product) renders without a
  coverage error. Removed: `ProductSelect` (and with it the `CompactWidgetCompatible` marker of finding 34: the
  controller must be a stock `Select`), the `data-beans` option attribute, `OrderLineForm.clean()` and the row script
  in `sales.js` (it keeps only the packing slip's print button). Inactive values are inferred as `""` (non-null text
  fields with `blank=True`). `OrderLine.save()` still blanks the two fields for non-coffee products, as a model
  invariant for lines written without a form. The empty extra row now starts with grind and bag size disabled (the
  script used to leave them enabled until a product was picked).
- **Checked:** `sales.tests.test_orders.OrderFormTests` asserts the queryset toggle on the grind and bag-size cells of
  create and update pages (coffee PK in `cv-data-toggle-values`, equipment PK not, no coverage error, no `data-beans`)
  and that `OrderLineForm` clears both fields for equipment and keeps them for coffee; both fail with an empty
  `cv_conditional_groups`. In a browser (order update as alex): switching a row to equipment disables both selects,
  switching back enables them, and a row added with the add control follows its own product.
- **Original report:**

- **What happened:** an order line's grind and bag size only apply when the row's product is coffee. Conditional
  groups follow a controller on the main form (now including selects/radios after #354), and `ConditionalFormSet`
  switches a whole first-level formset; neither can follow a select inside each formset row.
- **Where:** `src/crud_views/lib/conditional/group.py:80` (`ConditionalGroup`),
  `src/crud_views/lib/conditional/formset.py:10` (`ConditionalFormSet`).
- **What we did:** `OrderLineForm.clean()` and `OrderLine.save()` clear the two fields for non-coffee products;
  `ProductSelect` marks coffee options `data-beans` and `example/sales/static/sales/sales.js` disables the two
  selects in that row (progressive enhancement, registered with `register_assets`).
- **Suggested upstream change:** a row-scoped toggle (a `ValueToggle` on a field of the same form, see #19) that
  `formset.js` re-binds for added rows.
- **Severity:** annoyance.

### 21. Toggle groups and formsets render a bare `<legend>`

- **Status: DONE upstream** — [issue #346](https://github.com/jacob-consulting/django-crud-views/issues/346)
  closed by [PR #352](https://github.com/jacob-consulting/django-crud-views/pull/352), merged as `7df2c569`
  on 2026-11-12. Independent `conditional:legend` and `formset:legend` class keys have empty core defaults;
  full nested formsets use the formset hook too. Row-only fragments omit their outer legend as before.
- **Adopted here (2026-11-12):** the theme registers both keys as `cv-tabler-section-legend` in `buttons.py`.
  The existing float, width, spacing, size and weight rules now target that class in `crud_views_tabler.css`,
  replacing the structural selectors. Projects can replace or clear either key through
  `CRUD_VIEWS_BUTTON_CLASSES`. Rendered customer toggle-group and order create/update formset tests verify
  that the class reaches the legends. No template override is needed.
- **What happened:** `ToggleGroup(legend=...)` and the formset title render a bare `<fieldset><legend>`, which
  browsers and Bootstrap size like a heading (about 1.5rem, floated), larger than the page's card titles.
- **Where:** `src/crud_views/templates/crud_views/conditional/toggle_group.html:6`,
  `src/crud_views/templates/crud_views/formsets/formset.html:18`.
- **Previous workaround:** theme CSS (`crud_views_tabler.css`): `.cv-toggle-group > legend, .cv-formset-fieldset > legend` are
  not floated, 1rem, bold.
- **Suggested upstream change:** a class key on each legend (`conditional:legend`, `formset:legend`).
- **Severity:** cosmetic.

### 22. A compact, table-like formset repeats its labels on every row

- **Status: DONE upstream** — [#347](https://github.com/jacob-consulting/django-crud-views/issues/347)
  closed by [PR #348](https://github.com/jacob-consulting/django-crud-views/pull/348), squash merge
  `99fd01e5` on 2026-11-11 (phase 06.24). Public `CompactLayout` / `CompactColumn` declarations opt each
  `FormSet` into shared desktop headings and labelled mobile cards, with independent nested layouts and
  classic/compact mixtures. The formset reference documents adoption and supported widget boundaries;
  automated checks and human grouping/focus UAT passed.

- **What happened:** the cupping scores are one row per taster with seven narrow number columns.
  `FormSet(form_show_labels=...)` is all or nothing, so either every row carries its labels (what the demo does,
  about twice the height of a table) or none does and the columns have no header.
- **Where:** `src/crud_views/lib/formsets/formsets.py:64` (`form_show_labels`),
  `src/crud_views/lib/formsets/inline_formset.py:56` (`get_helper`, one helper for every form).
- **Previous workaround:** `form_show_labels=True` repeated labels; `CuppingScoreForm` gave the inputs
  `form-control-sm`, which remains useful with compact rows.
- **Suggested upstream change:** labels on the first row only (or a header row above the formset) as an option.
- **Adopted here (2026-11-11):** `CUPPING_FORMSETS["scores"]` uses `CompactLayout` with the same 3/1×7/2 grid
  spans. The classic row helper and repeated-label setting are removed. Upstream renders one desktop heading strip
  plus associated row labels that show on mobile. The Tabler theme maps the compact fieldset's Bootstrap surface
  variables to Tabler tokens so its row cards follow dark mode, and gives heading/field grids the same 1rem Tabler
  gutter that upstream requests via Bootstrap's variable. *Superseded 2026-11-21 by upstream #394: the `--cv-*` token
  mapping and upstream's `gx-3` replace both; see finding 35.* Create/update, invalid score and persistence tests
  pass; source inspection confirms upstream's 768 px heading/label switch. A browser screenshot check was not run.
- **Related follow-up:** order lines now use compact mode with the upstream custom-widget compatibility marker;
  see [finding 34](#34-compact-formsets-reject-custom-select-subclasses).
- **Severity:** cosmetic.

## Permissions (Guardian, custom forms, manage)

### 23. Child viewsets under a Guardian parent need their own gate; no page tabs for children

- **Partly implemented upstream:** [PR #336](https://github.com/jacob-consulting/django-crud-views/pull/336) (phase 06.18, merge
  `fe9d5d2e`, merged 2026-11-09; no linked issue). Ancestor authorization: every nested request
  resolves the ancestors in its URL and checks their permissions before the endpoint's own work, so "a plain child
  view without a permission of its own is still protected by its ancestors" (`docs/reference/nested.md`). A child
  view under a Guardian parent needs the parent's `view` (read) or `change` (write) object grant, which is the
  suggested "inherit the parent's grants" mode. `GuardianParentPermissionMixin` still exists, but the
  `cv_guardian_parent_*` fields and `_guardian_child_composition_error` are gone (breaking change, see
  `docs/migrating-1.0.md`). The tab/nav rendering of child viewsets was not part of #336; it is implemented as the
  opt-in object navbar for [issue #381](https://github.com/jacob-consulting/django-crud-views/issues/381) on the
  upstream branch `gsd/phase-06.40-object-navbar-opt-in-section-navigation-381` (phase 06.40), renamed "ViewSet
  Navigation" in its docs. On 2026-11-19 the branch became PR #383, merged the same day (not released yet).
- **Adopted here:** the parent gate is upstream's ancestor guard; `CustomerGrantMixin` is removed from every
  nested sales view. The customer viewset declares `AncestorPolicy(accept_global_perms=True)`
  (`example/sales/views/customers.py`), so Owner and Roasters pass the gate with their model permissions. The
  default Read and Write pairs cover the built-in views; three custom endpoints fell outside those families and
  made `manage.py check` fail with `viewset.E268`, so each has an action pair: `address` `make_default`
  (`nearest="change"`, `higher="view"`), `order` `duplicate` (`change`/`view`) and `order` `workflow`
  (`view`/`view`). `sales/tests/test_access.py` (`AccessMatrixTests`) pins the nested access per role and passed
  unchanged after the removal. Orders, Subscriptions and Addresses stayed context buttons on the customer page until
  2026-11-19 (see "Child sections adopted here" below).
- **Child tabs evaluated, keep downstream:** [issue #363](https://github.com/jacob-consulting/django-crud-views/issues/363)
  (phase 06.33, label `P06.33`, still open as the tracking issue) ran the tabs half as a bounded experiment in this repo
  only: a persistent customer section bar (Details, Orders, Addresses, Subscriptions) across thirteen existing
  full-page routes, with header and card placements, on the branch `experiment/customer-section-navigation-06-33`
  (not merged into `main`, on purpose: baseline and experiment stay side by side). The maintainer's outcome,
  recorded in the issue's last comment: comparison "pass", decision **"keep downstream"**: no upstream navigation API
  for now, and `main` keeps the context buttons. Superseded by #381 (next entry); the experiment branch stays
  unmerged and none of its code is used.
- **Child sections adopted here (2026-11-19):** `customer_navbar` (`NavBar`, items Details, Orders, Subscriptions,
  Addresses) and `CustomerNavbarMixin` in `example/sales/views/customers.py`. The mixin is on the customer's
  detail, update and delete views and on every nested order, address and subscription view (twenty views; the
  delete modals omit the bar by themselves). It is not on `AddressMakeDefaultView`, which renders no page, nor on
  the top-level `orders` and `subscriptions` ViewSets, which are not children of the customer. The three
  `ChildContextButton`s are removed; the customer page keeps Edit and Delete. The bar first sat above the page
  header (`{% cv_navbar %}` in the layout's `page_header_before` block). Later on 2026-11-19 it became an owner
  header at the top of the page header: `crud_views_tabler/page.html` fills the layout's `page_header_top` block
  with the breadcrumb, an avatar with the customer ViewSet's icon, the customer's name as the page's `h1` and the
  sections as underline tabs (`{% cv_navbar_items %}`, PR #383's component tag, stock template). The view's own
  title row follows the tabs as a section heading (findings 36, 38). The customer detail view is titled "Details"
  with the tab's eye icon (its avatar header snippet is gone), so the name shows once, as the page's `h1`.
  `sales/tests/test_navbar.py` pins the items, the active section per page, the pages without a bar, escaping, and
  that each of alex, sam and kim sees exactly the sections they can open. In this demo every role opens either all
  four sections of a customer or none of its pages, so a partly filtered bar is not exercised.

- **What happened:** `GuardianParentPermissionMixin` requires the child views to carry per-object Guardian grants on
  the child rows too, so a child with a plain `ViewSet` (addresses) is not covered by the parent's grants. Also, the
  mockup's tabs (Orders / Addresses / Subscriptions) on the parent detail have no equivalent: `ChildContextButton`
  gives buttons linking to the nested lists.
- **Where:** `src/crud_views_guardian/lib/mixins.py:280` (`_guardian_child_composition_error`),
  `docs/reference/context_buttons.md:156` (`ChildContextButton`).
- **What we did before #336:** a 10-line `CustomerGrantMixin` that checks the URL's customer (view to read, change to write;
  `example/sales/views/addresses.py`); Orders, Subscriptions and Addresses are context buttons on the customer page.
- **Suggested upstream change:** a parent-only mode for Guardian child views (inherit the parent's grants), and a
  tab/nav rendering of child viewsets on the parent detail page.
- **Severity:** annoyance.

### 24. A no-object custom form needs an undocumented recipe for its own permission

- **DONE** upstream: [#341](https://github.com/jacob-consulting/django-crud-views/issues/341) closed on
  2026-11-10 after [PR #343](https://github.com/jacob-consulting/django-crud-views/pull/343) was squash-merged
  (`7466b3d5`, Phase 06.22). The custom form reference now documents and tests the `Meta.permissions` plus
  `cv_permission` recipe. Database-free `viewset.E269` checks undeclared core view keys and effective ancestor
  permission pairs after URL registration completes. It uses concrete-model metadata; migrations and user grants
  remain application responsibilities. Guardian/Resource ViewSets are excluded, and request-time backstops remain.

- **Original finding:** "Run subscriptions" is not a CRUD action, and only the Owner may run it.
  `permission_required` looks `cv_permission` up in `ViewSet.permissions`, which is built from the model's
  `Permission` rows by stripping `_<model>` from each codename. The working recipe is a `Meta.permissions` entry
  `run_customersubscription` on the model plus `cv_permission = "run"` on the view; at the time, nothing in the docs or
  the `custom_form` example explained it (the examples reused `view`). An undeclared `cv_permission` failed at request
  time with an assert rather than being reported by a startup check.
- **Where:** `src/crud_views/lib/view/base.py:1062` (`permission_required`),
  `src/crud_views/lib/viewset/__init__.py:437` (`default_permissions`),
  `src/crud_views/lib/views/form.py:72` (`CustomFormNoObjectViewPermissionRequired`).
- **What we did:** the model permission above; the button shows disabled (`cv_inaccessible_actions = "disable"`) and
  the URL answers 403 for everyone else.
- **Upstream change:** complete; the recipe is at
  [A permission of its own](https://github.com/jacob-consulting/django-crud-views/blob/main/docs/reference/custom_form_view.md#a-permission-of-its-own),
  with executable documentation coverage and startup diagnostics for core model permission declarations.
- **Adopted here (2026-11-10):** the subscription module now references the upstream recipe alongside its existing
  model permission and view key. The demo passes `check --fail-level WARNING`; existing request-level tests verify
  Owner access and denial for Sam and Kim. The startup check validates declarations rather than database permission
  rows or grants, so those access tests remain necessary. No permission behavior changed.
- **Severity:** annoyance.

### 25. Manage pages were open to every signed-in user while DEBUG was on

- **Status: DONE upstream (access)** — [issue #361](https://github.com/jacob-consulting/django-crud-views/issues/361)
  closed by [PR #365](https://github.com/jacob-consulting/django-crud-views/pull/365), merged as `4510cee9`
  on 2026-11-13. Every core and Guardian manage page now requires an active, authenticated member of
  `CRUD_VIEWS_MANAGE_GROUP` (default `CRUD_VIEWS_MANAGE`); staff and superusers need membership too, and DEBUG grants
  nothing. Modes: `"yes"` (new default) = members; `"debug_only"` = members and `DEBUG`; `"no"` = nobody. Denied
  users see no manage action, even where denied actions are otherwise disabled. `python manage.py cv_manage_group`
  creates the group (idempotent, no memberships or grants).
- **Adopted here (2026-11-13):** `example/config/settings.py` falls back to `'yes'` (the environment variable still
  closes them with `no`); `dashboard/seed.py` creates the group and makes `alex` its only member (`MANAGE_MEMBERS`),
  so `seed_demo --reset` restores it; the Taskfile's `migrate` task runs `cv_manage_group`. Tests
  (`dashboard.tests.ManageViewsTests`): alex opens `/customer/manage/` and a nested address manage page and sees the
  manage action; sam and kim get 403 and no action; a superuser outside the group gets 403; `no` refuses alex;
  `--reset` keeps alex in the group.
- **Tables (fixed by #366, 2026-11-17):** the structured manage page wraps every table in `.table-responsive`, and
  upstream's `#cv-ancestor-policy` table now sits inside a card, so the theme rule below no longer matched anything.
  It is removed (with its test); at the narrowest window width `/customer/manage/` has no horizontal page scroll.
  The history of the rule: #361 left `.table-responsive` out on purpose. With the pages on, the problem
  showed again: at 390 px `/customer/manage/` was 612 px wide. The manage templates render bare tables with no class
  key or wrapper, so the theme adds CSS (`crud_views_tabler.css`): below 768 px the content container of a page that
  holds upstream's `#cv-ancestor-policy` table (every core and Guardian manage page) gets `overflow-x: auto`. The page
  is 390 px wide again and the content scrolls on its own; as with the retired workflow rule of finding 5, the
  scrollbar sits at the bottom of the content, not under each table. Test:
  `tests/crud_views_tabler/test_theme.py::BareTableTests::test_manage_page_content_scrolls_below_768px`. The
  suggested upstream change below (wrap the manage tables in `.table-responsive`) would let this rule go.
- **Checked against #336 (before #361), not addressed then:** `CRUD_VIEWS_MANAGE_VIEWS_ENABLED` still defaulted to
  `"debug_only"`, and `ManageView._cv_manage_public()` still admitted everybody while `DEBUG` was on. That PR only
  added the ancestor guard for nested manage pages and showed the ancestor policy on them. #361 removed
  `_cv_manage_public()`.
- **Existing databases:** `seed_demo` refuses when the demo accounts exist, so a database seeded before this change
  gets the (empty) group from `cv_manage_group` but not alex's membership: nobody sees the manage pages until
  `task seed:reset` (or alex is added to `CRUD_VIEWS_MANAGE` in the admin). This fails closed.

The original report, against `cf2bfc0f` (line numbers below are from then):

- **What happened:** `CRUD_VIEWS_MANAGE_VIEWS_ENABLED` defaults to `"debug_only"`, which opens every manage page to
  any signed-in user while `DEBUG` is on, whatever their permissions. On a Guardian ViewSet that page lists every
  view's permissions and the groups holding them, so the account manager Sam could read the demo's whole permission
  set. The demo's `DEBUG` defaults to on and the demo is served publicly. The manage tables also have no
  `.table-responsive` wrapper; at 390 px they push the page to about 610 px.
- **Where:** `src/crud_views/lib/settings.py:27` (default), `src/crud_views/lib/views/manage.py:35`
  (`has_permission`); `src/crud_views/lib/viewset/__init__.py:323` adds the "manage" context action.
- **What we did before #361:** `CRUD_VIEWS_MANAGE_VIEWS_ENABLED = os.environ.get('CRUD_VIEWS_MANAGE_VIEWS_ENABLED', 'no')` in
  `example/config/settings.py` (tested in `example/dashboard/tests.py`). The manage URLs stay registered and answer
  403 (`ManageView.has_permission`), even for a superuser, and the toolbar has no manage button unless the
  environment opts in. No CSS for the tables, since the pages are off.
- **Suggested upstream change:** keep `debug_only` but also require staff (or the manage group) in it, or document
  the exposure next to the setting; wrap the manage tables in `.table-responsive`.
- **Severity:** annoyance.

## Tables and ViewSets

### 26. `Table` forces `sequence` and always adds the actions column

- **Implemented upstream:** [issue #337](https://github.com/jacob-consulting/django-crud-views/issues/337)
  (closed 2026-11-09), [PR #340](https://github.com/jacob-consulting/django-crud-views/pull/340) (phase 06.19, merge
  `910d8bb9`); not a claim about a published release. `Table.__init__` applies its default `("...", "actions")` only
  when the table declares no `Meta.sequence`; a declared one is used as written. Upstream re-scoped the second half of
  the ask: the column is not dropped automatically when the view has no list actions. The documented way to drop it is
  the table's own `Meta.exclude = ("actions",)` (`docs/reference/list_view.md`, `docs/faq.md`), which is what the demo
  already did; `actions = None` on a subclass is unsupported and raises `KeyError`. A `Meta.sequence` that leaves out
  `actions` places it at the `"..."` position, so list it explicitly where it must come last.
- **Adopted here:** `OrderTable`, `AllOrdersTable`, `SubscriptionTable` and `AllSubscriptionsTable` declare
  `Meta.sequence`; the `column_sequence` attribute and the `__init__` overrides in `OrderTableBase` and
  `SubscriptionTableBase` are removed (`example/sales/views/orders.py`, `example/sales/views/subscriptions.py`). The
  column order of all four tables is unchanged.
- **Verification:** against the `../django-crud-views` checkout at `910d8bb9` (`main`, the #340 merge): 209 example
  tests and `check --fail-level WARNING` pass.
- **What happened:** `crud_views.lib.table.Table.__init__` passes `sequence=("...", "actions")` unless the caller
  does, which beats a subclass's `Meta.sequence`, so inherited columns come first. A list with `cv_list_actions = []`
  still renders an empty "Actions" column.
- **Where:** `src/crud_views/lib/table/table.py:31-33`.
- **What we did before #337:** `OrderTableBase.__init__` passed the wanted sequence; the top-level table set
  `Meta.exclude = ("actions",)` (`example/sales/views/orders.py`).
- **Suggested upstream change:** honour `Meta.sequence` (append `actions` to it), and drop the column when the view has
  no list actions.
- **Severity:** annoyance (resolved in the upstream source).

### 27. A second, top-level ViewSet on a child model needs hand-made links

- **What happened:** orders live under the customer (`order`, the full editor) and in a top-level list (`orders`,
  list + create). The top-level ViewSet has no detail view, so `LinkDetailColumn` and row actions cannot point at the
  nested pages; the create view cannot redirect into the other ViewSet with a success key either.
- **Where:** `src/crud_views/lib/table/columns.py:53` (`LinkDetailColumn` uses the table's own ViewSet),
  `src/crud_views/lib/view/base.py:244` (`get_success_url`).
- **What we did:** `AllOrdersTable.render_number` reverses `order-detail`; `AllOrdersCreateView.get_success_url`
  reverses `order-update` (`example/sales/views/orders.py`).
- **Tracked upstream:** filed as [#311](https://github.com/jacob-consulting/django-crud-views/issues/311) (derive a
  missing parent pk from the object inside the existing URL builders). The maintainer closed it on 2026-11-04 in favour
  of [#314](https://github.com/jacob-consulting/django-crud-views/issues/314), an opt-in, request-free helper that
  builds a URL from a target ViewSet, a key and an object. #314 is open backlog work, not part of 1.0, and leaves the
  existing URL builders, columns, row actions and success redirects unchanged.
- **Suggested upstream change:** the #314 helper, nothing more. A `LinkColumn(viewset=..., key=...)` or a success
  target in another ViewSet is not asked for upstream: #314 rules out that kind of core integration. If wanted, such a
  column is a thin wrapper over the helper in the theme or the demo.
- **When #314 lands:** both call sites are its plain case (one level, ForeignKey `Order.customer`) and switch to the
  helper; they can serve as the downstream example its acceptance criteria ask for. The helper builds a route, not an
  access check; here they agree because `AllOrdersListView.get_queryset` already limits the rows to
  `customers_for(user)`.
- **Severity:** cosmetic.

### 28. Two ViewSets on one model share every default label

- **What happened:** the nested and top-level subscription lists both default to the header "Customer subscriptions"
  (from `CustomerSubscription._meta.verbose_name`), also in the breadcrumb; only the page header can be changed per
  view (`cv_header_template_code`), the breadcrumb and create/update headers keep the model name.
- **Where:** `src/crud_views/lib/viewset/__init__.py:478-487` (`get_meta`: `verbose_name` from the model's `_meta`).
- **Previous workaround:** `cv_header_template_code = "Subscriptions"` on the two lists; the breadcrumb kept the model name.
- **DONE** upstream: [#338](https://github.com/jacob-consulting/django-crud-views/issues/338) closed on
  2026-11-10 after [PR #342](https://github.com/jacob-consulting/django-crud-views/pull/342) was squash-merged
  (`59f85769`, Phase 06.20). Implemented `ViewSet(verbose_name=..., verbose_name_plural=...)` as two optional
  `LazyStr` fields that `get_meta()`
  resolves independently (singular and plural each fall back to the model), so every default snippet, the breadcrumb
  container item, `LinkChildColumn` and `ChildContextButton` follow; per-view template codes still win. Model-centric
  texts (delete summaries, 404s) stay on the model. The issue carries the decisions and acceptance criteria for the
  upstream phase.
- **Upstream change:** complete; the #338 fields, with default-label propagation and regression coverage.
- **Adopted here (2026-11-10):** `cv_subscription` and `cv_all_subscriptions` declare
  `verbose_name=_("subscription")`, `verbose_name_plural=_("subscriptions")`; the two list
  `cv_header_template_code` overrides are removed. Rendered-page tests cover "Subscriptions" in both list headings
  and breadcrumbs, "Subscription" in create/update/delete headings (including the delete modal), and preservation of
  the custom "Run subscriptions" heading. Model-centric delete text and custom success messages retain their wording.
- **Severity:** cosmetic.

### 29. Snippet templates only see the object, not the view

- **Status:** **DONE** upstream; [#339](https://github.com/jacob-consulting/django-crud-views/issues/339) closed on
  2026-11-10 at 10:36 UTC. Adopted in the demo on 2026-11-10 (below).
- **Original finding:** header, paragraph and message template codes rendered with a context that had `object` but not
  `view`, so "Created {{ view.duplicate }} from {{ object }}" or "a draft for {{ view.cv_get_parent_object }}" rendered
  empty.
- **Where:** `src/crud_views/lib/view/base.py:436` (`render_snippet` builds its context from the caller's dict at
  `:442`).
- **Previous workaround:** plainer texts omitted the new draft's identity and the nested create page's customer.
- **Tracked upstream:** filed as [#339](https://github.com/jacob-consulting/django-crud-views/issues/339) on
  2026-11-09: `cv_get_meta()` adds `view` (the instance) and, on child ViewSets, a lazy `parent_object` (absent on
  top-level ViewSets, reusing the parent the ancestor guard resolved, so no extra query) for the snippets a view renders
  for its own page: header, paragraph, filter header, success and error message. Class-level labels (action, short
  action, breadcrumb current-page label, buttons) intentionally omit `view` and `parent_object`: the hosting page's
  view is not the labelled view. The issue carries the decisions and acceptance criteria for the upstream phase.
- **Upstream change:** #339 is closed; the requested scope is the snippet context keys described above.
- **Adopted here (2026-11-10):** the duplicate action's message is "Created {{ view.duplicate }} from {{ object }}"
  and the nested order create heading is "New order for {{ parent_object }}" (`example/sales/views/order_actions.py`,
  `orders.py`). Rendered-output tests cover both order identities in the success message, its display after redirect,
  and the safely escaped customer heading on GET and invalid form redisplay. The top-level create heading stays
  "New order"; action and breadcrumb labels are unchanged.
- **Severity:** cosmetic.

## django-crud-views-extensions

### 30. ext: The datetimepicker assets load on every page and need jQuery

- **What happened:** with `crud_views_widget_datetimepicker` installed, `jquery.datetimepicker.full.min.js` and
  `init.js` load at the end of `<body>` on every crud_views page, including pages with no date field. The package
  expects the project to load jQuery first, but only a docstring says so. With no jQuery, every page logged
  `jQuery is not defined` and `$ is not defined`.
- **Where:** `ext:src/crud_views_widget_datetimepicker/assets.py:25` (the `source_files` docstring is the only
  mention of the requirement).
- **What we did:** `example/templates/django_tabler/includes/head.html` loads jQuery 3.7.1 (pinned, SRI,
  `crossorigin`) from code.jquery.com before the plugin. The sweep found no console errors on any page.
- **Suggested upstream change:** emit the picker assets only through the widget's `Media` on pages whose form uses a
  picker, and/or a system check or a docs section stating the jQuery requirement.
- **Severity:** annoyance.

### 31. ext: The typeahead skins read Bootstrap's `--bs-*` custom properties

- **Status: DONE upstream** — django-crud-views-extensions
  [issue #6](https://github.com/jacob-consulting/django-crud-views-extensions/issues/6), released in 0.4.0
  (2026-11-21): the skins read `--cv-*` tokens with hard fallbacks. Adopted: the theme's root token mapping (finding
  35) feeds them; the `--bs-*` block on `.cv-typeahead, .cv-typeahead-select` is gone. The dropdown shadow and
  `display: block` on the items stay (theme look, not a token gap).
- **What happened:** the select popup of `crud_views_widget_typeahead` uses `var(--bs-body-bg)`,
  `--bs-border-color-translucent`, `--bs-border-radius`, `--bs-secondary-color`, `--bs-highlight-bg`. Tabler names its
  properties `--tblr-*`, so the popup had no background or border and the form's buttons showed through the result
  list. Tabler's `.dropdown-item` is also a flex row with a gap, which split the `<mark>` highlight off the word.
- **Where:** `ext:src/crud_views_widget_typeahead/static/crud_views_widget_typeahead/typeahead-select.css:42`,
  `typeahead.css:26`, `:37`.
- **What we did:** theme CSS (`crud_views_tabler.css`): `.cv-typeahead, .cv-typeahead-select` define the `--bs-*`
  properties from Tabler's, plus a dropdown shadow and `display: block` for the items. No template override, and no
  import of the extensions package.
- **Suggested upstream change:** fall back in the CSS (`var(--bs-body-bg, var(--tblr-bg-surface, #fff))`) or expose
  `--cv-typeahead-*` properties a theme sets.
- **Severity:** annoyance (the popup is broken without the fix).

### 32. ext: The datetimepicker keeps its own look

- **What happened:** the xdsoft jQuery picker brings its own stylesheet (blue selection, its own font and shadow), so
  it does not follow Tabler's primary colour, radius or dark mode.
- **Where:** `ext:src/crud_views_widget_datetimepicker/assets.py` (the plugin's CDN stylesheet).
- **What we did:** nothing; theming a third-party widget's CSS is out of scope for the theme.
- **Suggested upstream change:** a documented set of CSS variables (or a small Bootstrap-variable bridge stylesheet)
  that themes can feed.
- **Severity:** cosmetic.

### 33. Workflow transition buttons ignore the transition's `variant` and `icon`

- **Status: DONE upstream** — [issue #362](https://github.com/jacob-consulting/django-crud-views/issues/362)
  closed by [PR #364](https://github.com/jacob-consulting/django-crud-views/pull/364), merged as `b21370e3`
  on 2026-11-13. In button presentation each transition's `custom["variant"]` (one of the eight Bootstrap colours)
  resolves through the class key `workflow:transition-<variant>` (default `btn btn-<variant>`), and `custom["icon"]`
  is drawn before the label; missing or unknown variants keep `form:submit:label`.
- **Adopted here (2026-11-13):** nothing to change in the demo: the order transitions already declared both, so the
  workflow page now shows Confirm green with a check and Cancel order red with a circle-x (comment marker kept).
  The upstream defaults are valid Tabler classes and look right in light and dark mode; the theme still registers
  the eight `workflow:transition-<variant>` keys explicitly as `btn btn-<variant>` (`buttons.TABLER_BUTTON_CLASSES`),
  so the Tabler choice is visible and does not depend on upstream's defaults. No CSS. Test: `sales.tests.test_orders.OrderWorkflowTests.test_transition_buttons_use_variant_and_icon`.
- **What happened:** with `cv_transition_presentation = "buttons"` every transition is rendered as the same
  `form:submit:label` button (`btn btn-primary` in the theme) with only its label. A transition's
  `custom["variant"]` (the order's Cancel is `danger`) and `custom["icon"]` are not read, so Cancel is a primary
  button without an icon next to Confirm.
- **Where:** `src/crud_views_workflow/templates/crud_views_workflow/widgets/transitions.html:8`
  (`{% cv_button_class 'form' 'submit' 'label' %}` for every action).
- **What we did before #362:** nothing; the demo keeps `variant`/`icon` in the transition's `custom` for the order page's own
  buttons, and the workflow page shows uniform primary buttons.
- **Suggested upstream change:** honour `custom["variant"]` and `custom["icon"]` in the widget, or offer a
  per-transition class key (`workflow:transition-<name>`).
- **Severity:** cosmetic.

### 34. Compact formsets reject custom `Select` subclasses

- **Status: DONE upstream** — [issue #349](https://github.com/jacob-consulting/django-crud-views/issues/349)
  closed by [PR #350](https://github.com/jacob-consulting/django-crud-views/pull/350), merged as `215ccb8e`
  on 2026-11-11. `CompactWidgetCompatible` is an explicit marker for application-owned widget compatibility;
  it does not certify arbitrary widget subclasses.
- **What happened:** order lines use `ProductSelect(forms.Select)` to add `data-beans="1"` to coffee options. The
  per-row `sales.js` handler reads that attribute to enable grind and bag-size fields only for coffee. Compact mode
  rejects the `product` field before crispy rendering because its widget class is a subclass, even though this
  subclass calls `super().create_option()` and keeps the stock select and option templates.
- **Where:** `src/crud_views/lib/formsets/compact.py` (`_compact_schema` requires exact stock widget classes);
  `example/sales/forms.py` (`ProductSelect` and `ORDER_FORMSETS`), `example/sales/static/sales/sales.js`.
- **Adopted here (2026-11-11):** `ProductSelect` inherits `CompactWidgetCompatible` and `ORDER_FORMSETS["lines"]`
  declares 4/2/2/2 field spans with 2 for controls. Its classic helper and repeated-label setting are removed.
  Create/update and invalid-quantity rendered-page tests pass, as do the existing save and equipment-cleaning tests.
  In a browser, desktop headings align, mobile cards show labels, and a dynamically added row retains `data-beans`;
  coffee enables grind and bag size while equipment disables them. No additional theme CSS was needed.
- **Superseded (2026-11-17):** finding 20's adoption removed `ProductSelect`; the product cell is a stock `Select`
  again, so the order lines no longer need the marker.
- **Severity:** cosmetic.

### 35. The manage page is one flat column of tables

- **Status: DONE upstream** — [issue #366](https://github.com/jacob-consulting/django-crud-views/issues/366) closed by
  [PR #373](https://github.com/jacob-consulting/django-crud-views/pull/373) (phase 06.33 "Structured manage page",
  merge `105eabc4`, 2026-11-14). Built on it: #370 (PR #374, the `cv_access` command and the opt-in **Access check**
  card, `CRUD_VIEWS_MANAGE_ACCESS_TRACE`), #372 (PR #376, manage pages for Resource ViewSets), #371 (PR #377,
  configuration CLI and JSON contract) and #375 (PR #379, Pydantic validation of the `cv_access` JSON). The page is
  cards with a permission matrix, a collapsible views list with a "Show defaults" switch, and side cards; badge
  colours go through new `manage:*` class keys (`src/crud_views/lib/button_classes.py`), and the page ships its own
  `css/manage.css` and `js/manage.js`.
- **Adopted here (2026-11-17, sibling checkout `8cc4c05a`):**
  - `src/crud_views_tabler/buttons.py` registers Tabler classes for every `manage:*` badge key: light badges
    (`bg-*-lt`) as for the workflow state, `badge badge-outline text-secondary` for object grants, `btn btn-sm` for
    the help buttons. `manage:row-default` keeps upstream's `cv-manage-default`. The group badge uses `bg-pink-lt`
    instead of upstream's `cv-manage-badge-group` (a fixed `#a61e6a`), so it follows dark mode.
  - **Awkwardness:** the page's legend names colours ("Blue: required permission · Magenta: required group · Green:
    Guardian policy"), while the colours are themeable class keys and upstream's permission default is
    `bg-primary`. With Acme's sienna primary a `bg-primary-lt` permission badge contradicted the legend, so the theme
    uses named colours (`bg-blue-lt`, `bg-pink-lt`, `bg-green-lt`). Suggested upstream: describe the badges by meaning,
    not colour, or default the permission key to a named blue.
  - **Theme CSS:** `manage.css` colours row headers and the dimmed default rows with `--bs-secondary-text-emphasis` and
    `--bs-secondary-color`, with light-mode fallbacks (`#495057`, `#6c757d`). Tabler defines only `--tblr-*`, so
    the fallbacks applied in dark mode too. `crud_views_tabler.css` maps both on `[data-cv-manage]` to Tabler's
    values (same approach as finding 31); in dark mode a default row is now Tabler's secondary text, not `#6c757d`.
  - **Since #394 (PR #397, 2026-11-21):** `manage.css` and `formset.css` read six `--cv-*` tokens first
    (`--cv-secondary-color`, `--cv-secondary-text-emphasis`, `--cv-body-bg`, `--cv-border-color`,
    `--cv-border-radius`, `--cv-tertiary-bg`), and the compact rows carry `gx-3`. The theme maps the tokens once on
    `:root, [data-bs-theme]` (with finding 31's typeahead tokens) and drops the `--bs-*` blocks on `[data-cv-manage]`
    and `.cv-formset-compact`, and its `--tblr-gutter-x: 1rem` rule (Tabler's `gx-3` is the same 1rem). The mapping
    is no longer scoped to compact formsets, so non-compact row cards (`formset.css`: border `--cv-secondary-color`,
    background `--cv-body-bg`) and nested compact child formsets (`--cv-tertiary-bg`) now follow dark mode too; they
    had kept light-mode literals. The example uses neither, so they were not checked in the browser. Tests:
    `BareTableTests::test_tokens_map_tabler_properties_on_theme_roots`,
    `test_no_bootstrap_property_redefinitions_remain`.
  - The finding-25 overflow rule is gone (finding 25, "Tables").
  - `example/config/settings.py` sets `CRUD_VIEWS_MANAGE_SHOW_USERS = True`: the matrix lists users, so sam's own
    Guardian grants on his customers (the gap reported below) are visible to alex.
  - `CRUD_VIEWS_MANAGE_ACCESS_TRACE = True` turns on the Access check card (#370) under Permissions. It deliberately
    discloses object existence and other users' access, but only to manage-group members (alex), and the data is
    demo data. Example: on `/customer/manage/`, "For any URL" with user `sam` and `/customer/<pk>/detail/` gives
    **Allowed** for one of sam's customers and **Denied** for another; the outcome badges use the theme's
    `manage:trace-*` classes. Test: `test_access_check_traces_sam_on_customers` (fails with the setting off).
  - The shipment Resource ViewSet gets `/shipment/manage/` automatically (#372); it opens without calling the courier
    API.
  - Tests: `dashboard.tests.ManageViewsTests` (`test_shipment_resource_has_a_manage_page`: alex 200 with the
    `bg-azure-lt` resource badge and `fetch_shipments` patched to fail, sam and kim 403;
    `test_manage_matrix_lists_sams_object_grants`, which fails with the setting off) and the exact class-table test in
    `tests/crud_views_tabler/test_theme.py`. Checked in a browser as alex: `/customer/manage/` and `/shipment/manage/`
    in light and dark mode.
  - **Not changed:** `manage.css` sets `font-size: 16px` on the page, so it reads larger than Tabler's 14 px body. Left
    as upstream intends.
- **History:** filed 2026-11-13 from a design session. On 2026-11-14 the design was reviewed against upstream `4510cee9` and the
  issue body was overwritten with the complete result: its `gsd-handover` section records D-01–D-30, the earlier
  addendum comment is marked superseded, and the first comment carries the approved full-page mockup
  (`page-v13.html`). The same text and the mockup live upstream in `superpowers/specs/2026-11-14-manage-page-design.md` and
  `2026-11-14-manage-page-mockup.html` (moved there from this repo on 2026-11-14). The user form
  and access trace (D-29) were handed to [#370](https://github.com/jacob-consulting/django-crud-views/issues/370).
- **What happened:** `/customer/manage/` (as alex, after #361) is about 10,800 px tall with 216 table rows: one
  `<h3>`, twelve `<h4>`, every section a striped table, separated by `<br><hr><br>`. Most of it is the per-view
  key/value dump, where most rows are `None` or the library's stock value. Values print as raw Python. Who holds which
  permission is split over three tables, and a view's `cv_permission` is not shown. Two defects: the `class` row
  shows `CrudViewMetaClass` for every view (`get_view_data()` stringifies `view.__class__` of a view *class*), and
  user-level Guardian grants are invisible (sam's `view_customer`/`change_customer` on 4 customers), because
  `GuardianManageView.get_permission_holders()` only counts group object grants.
- **Where:** `src/crud_views/lib/views/manage.py` (`get_view_data`, `get_permission_holders`),
  `src/crud_views/templates/crud_views/view_manage.html`, `src/crud_views_guardian/lib/views.py`,
  `src/crud_views_guardian/templates/crud_views/view_guardian_manage.html`.
- **Asked upstream:** one page of Bootstrap 5 cards: a holder × permission matrix (groups, plus users behind
  `CRUD_VIEWS_MANAGE_SHOW_USERS`, incl. user object grants), a collapsible views list with a summary line (URL,
  class, required permission, Guardian policy) and one key/value table per view whose default rows (anything not set
  on a project class) are dimmed and hidden by one switch; small ViewSet facts in a side column. The view prepares
  the data; badge colours go through class-registry keys. The review added: the signed-in user's own row in the
  matrix, superuser and group-size counts, an **Other** section with every remaining `cv_*` attribute, a precise
  set/default rule (the library's `manage` append to `cv_context_actions` and the validators' `pk`/`prefix` don't
  count as set), a public method by which a view describes its requirement, system checks beyond
  `viewset.checks()`, and no inline JavaScript or styles (CSP).
- **What we did before #366:** nothing; the theme's finding-25 rule scrolled the manage content below 768 px.
- **Severity:** cosmetic.

### 36. The object navbar has no class keys

- **Status: DONE upstream** — [issue #384](https://github.com/jacob-consulting/django-crud-views/issues/384) closed by
  [PR #386](https://github.com/jacob-consulting/django-crud-views/pull/386) (phase 06.40.1, merge `985265cd`,
  2026-11-19; not released yet). The editable dependency is upstream `main` at `1e773d22`.
  The three navbar templates take their classes from six ordinary keys (`navbar:wrapper`, `navbar:identity`,
  `navbar:nav`, `navbar:item`, `navbar:link`, `navbar:link-active`, defaults = the old classes), documented in
  `docs/reference/buttons.md` ("ViewSet Navigation classes") and `docs/reference/theme.md` ("Navbar class
  registration").
- **Adopted here:** `TABLER_BUTTON_CLASSES` sets `navbar:nav` to `nav nav-bordered flex-wrap column-gap-4 row-gap-1`
  (Tabler's underline tabs, as in the dashboard's `tasks.html`), `navbar:item` to `nav-item mw-100 ms-0` and
  `navbar:link` to `nav-link mw-100 text-break gap-2` (`gap-2` replaces the old `gap: .375rem` rule: Tabler's
  `.nav-link` is a flex row). `nav-bordered` spaces its tabs with `margin-inline-start` on every item after the
  first, so a row wrapped on a narrow screen started indented (browser check on 2026-11-19 at 375px); the column
  gap on the list with `ms-0` on the items spaces them evenly and lets a wrapped row start flush. `row-gap-1`
  keeps a wrapped row off the active underline of the row above. The active key
  keeps upstream's default; wrapper and identity are not registered because the theme's page renders neither leaf. The four rules
  that restyled the pills are deleted. Remaining CSS in `crud_views_tabler.css`:
  - `.cv-tabler-navbar .nav-link.active`: colour and underline in `--tblr-link-color`. Tabler's `nav-bordered`
    uses the plain primary, too dim on a dark page (sienna, about 2.9:1); Tabler lightens the link colour there.
  - `.cv-tabler-owner ~ .row .page-title { font-size: 1rem }` (unchanged, see below).

  The rest of this entry is the state before #384.
- **What happened:** the object navbar (#381, phase 06.40 branch) writes its classes into its three templates:
  `cv-navbar mb-3` on the wrapper, `cv-navbar-identity mb-2 fw-medium mw-100 text-break` on the identity and
  `nav nav-pills flex-wrap gap-1`, `nav-item mw-100`, `nav-link mw-100 text-break` on the items. The reference says
  "No new button-class keys are introduced". Every other themed surface (buttons, cards, workflow, manage page)
  takes its classes from `register_button_classes()`; here a theme that wants, say, Tabler's underline tabs has
  only CSS or a template override.
- **Where:** `src/crud_views/templates/crud_views/tags/navbar.html`, `navbar_identity.html`, `navbar_items.html`;
  `docs/reference/navbar.md` ("Placement and overrides").
- **What we do:** keep the stock items template and its Bootstrap classes, no override. The theme's page template
  places `{% cv_navbar_items %}` (since PR #383) in its own wrapper `.cv-tabler-navbar d-print-none` inside the
  owner header (finding 38), and CSS scoped to that wrapper in `crud_views_tabler.css` turns the pills into Tabler
  underline tabs:
  - `.cv-tabler-navbar .nav-link { gap: .375rem }`: Tabler's `.nav-link` is a flex row, so the space the template
    writes between icon and label collapses and the two touch (browser check on 2026-11-19).
  - `.cv-tabler-navbar .nav-pills` gets a bottom border and a horizontal gap; its links lose the pill background
    and radius and get a transparent 2px bottom border, secondary text colour and body colour on hover; the active
    link takes the link colour (lightened by Tabler in dark mode, where the plain primary sienna is too dim, about
    2.9:1) and its border in that colour. This replaces the two pill rules of the first adoption (the icon gap and
    `--tblr-nav-pills-link-active-color`), since the bar moved from above the page header into it.
  - `.cv-tabler-owner ~ .row .page-title { font-size: 1rem }`: the view's own title row follows the owner header
    and reads as a section heading below the tabs.

  Without class keys the tabs are CSS imitating `nav-tabs`; a class key would let the theme write `nav nav-tabs`.
- **Suggested upstream change:** class keys such as `navbar:wrapper`, `navbar:identity`, `navbar:nav`,
  `navbar:item` and `navbar:link` (with `navbar:link-active`), defaulting to today's classes.
- **Severity:** cosmetic.

### 37. The object navbar checks each item with a fresh Guardian checker

- **Status: descoped** (2026-11-19): not pursued in this project; tracked upstream as
  [issue #385](https://github.com/jacob-consulting/django-crud-views/issues/385) "Reuse Guardian object grants across
  navigation checks" (open, enhancement).
- **What happened:** for a user who reaches a customer through Guardian object grants (sam), the bar adds eight
  queries to a nested page: on the customer's order list 26 instead of 18 with the bar switched off (second
  request, caches warm; measured on 2026-11-19). The branch review identified them as four pairs of user and group
  object-permission lookups, one pair per item, all for the same owner object, and found the bar is built once per
  request (the theme's `{% if cv_navbar %}` plus the tag do not build it twice). Upstream documents the cause: "Guardian admission creates fresh checkers", two
  permission SELECTs per Guardian item in its cost table.
- **Where:** `src/crud_views/lib/navbar.py` (`_build`, the per-item access and admission calls);
  `docs/reference/navbar.md` ("Measured costs").
- **What we do:** nothing; four items on a demo page are cheap.
- **Suggested upstream change:** share one Guardian `ObjectPermissionChecker` for the owner across the items of a
  bar, so the cost stays at one pair of lookups however many items it has.
- **Severity:** cosmetic.

### 38. ViewSet Navigation's contract forbids the identity as the page heading

- **Status: DONE upstream** — [issue #384](https://github.com/jacob-consulting/django-crud-views/issues/384) closed by
  [PR #386](https://github.com/jacob-consulting/django-crud-views/pull/386) (phase 06.40.1, merge `985265cd`,
  2026-11-19; not released yet). The editable dependency is upstream `main` at `1e773d22`.
  `docs/reference/theme.md` now lets a theme compose an owner-as-page-heading layout from `cv_navbar.label`, the icon
  renderer and `cv_navbar_items`, keeping the view title, actions, blocks and an ordinary header without a bar;
  `docs/reference/navbar.md` ("Owner as page heading") publishes the recipe: breadcrumb once, owner `h1`, items,
  view `h2` (view `h1` without a bar). The theme owns the hierarchy; upstream supplies no duplicate-title suppression
  and keeps equal owner and view titles in its recipe.
- **Adopted here:** no change to the layout: `page.html` already matches the recipe (breadcrumb once, owner `h1`,
  tabs, view title `h2`, ordinary header without a bar; only its comments are updated). Two theme choices stay:
  the view title is `h2` without a bar too (an earlier choice, Tabler's `page-title`), and
  `cv_tabler_heading_repeats_tab` leaves out a view heading equal to the active tab's label.

  The rest of this entry is the state before #384.
- **What happened:** the template contract says "The identity must not become another page heading or replace the
  existing view header/actions." The demo wants the owner object as the page: avatar and customer name as the
  page title, the sections as tabs under it, the view's own title row (title, subtitle, buttons) as a section
  heading below the tabs, as CRMs and GitHub do. The contract reads that layout as out of bounds, and the identity
  leaf (`navbar_identity.html`, a `div`) cannot be a heading without an override. Related: the component tags
  ignore `NavBar(template=...)` by design, so a per-bar wrapper has no effect in a layout that places
  `{% cv_navbar_items %}` instead of `{% cv_navbar %}`.
- **Where:** `docs/reference/theme.md` ("ViewSet Navigation templates"), `docs/reference/navbar.md` ("Per-bar
  wrapper"); PR #383.
- **What we do:** the theme's `page.html` fills the layout's new `page_header_top` block when `cv_navbar` is set:
  breadcrumb, an `avatar` with `cv_navbar.icon`, `<h1 class="page-title">` with `cv_navbar.label` (documented context
  fields, no leaf used), then the tabs (`cv_navbar_items`, finding 36). The view's title row stays where it is, so
  project overrides of `page_title`, `cv_context` and `actions` keep working; the view keeps its header and buttons,
  only below the tabs. A view heading that says the same as the active tab (customer "Details", the nested lists) is
  left out, since the tab says it; its subline and buttons stay (theme tag `cv_tabler_heading_repeats_tab`, exact
  text match). The browser `<title>` reads "Orders · Bean & Bloom Café · …". Per-bar wrappers are not used.
- **Suggested upstream change:** allow a theme to show the identity as the page heading when the view header
  stays (reword the contract), or ship an identity variant that is a heading.
- **Severity:** cosmetic.

---

### 39. App code should name icons by meaning, not by library

Nothing to fix upstream: `crud_views.lib.icons` merges `DEFAULT_ICONS`, theme icons and `CRUD_VIEWS_ICONS` under any
key, so a project can use `"customer"` and map it to `tabler:building-store`. The demo used to hard-code 47
`tabler:<name>` strings, which made the "app never knows the theme" claim untrue. It now keeps one table,
`example/config/icons.py` (`ACME_ICONS`, semantic name to Tabler name), feeding `CRUD_VIEWS_ICONS` and
`TABLER_ICON_ALIASES`; `IconVocabularyTests` fails on any `"tabler:` string outside settings and that file. Pitfall
worth documenting upstream: a semantic name missing from the table renders as a raw CSS class, silently.
Cross-reference: CoreUI tracker U7 (`jacob-consulting/django-crud-views-coreui`).

---

### 40. The card view has no hook for the bulk toolbar or the card cell

- **What happened:** upstream's `view_card.content.html` (bulk selection, #392) renders the bulk toolbar include and
  the card cell (checkbox plus `{% cv_card object %}` in a `bulk:card-cell` wrapper) inline, with no block and no
  include for either. A theme that restyles the card grid, as this one does for `.row-deck`, has to copy both
  fragments, and a copy drifts silently.
- **Worked around here:** `view_card.content.html` carries both fragments (comment "finding 40");
  `test_card_bulk_markup_is_upstreams` compares them with the installed upstream template.
- **Suggested upstream change:** a `card_cell` block, or an include for the checkbox, so a theme overrides only the grid.
- **Severity:** cosmetic (a copy to maintain).

---

### 41. The bulk card cell shrinks inside a flex `.row-deck` column

- **What happened:** upstream's `bulk:card-cell` default is `position-relative`, a block wrapper. Tabler's
  `.row-deck > [class*=col-]` is a flex row, so the wrapper took its card's content width: cards of unequal width
  (198 px on a 375 px screen), found in the demo's browser pass.
- **Worked around here:** `bulk:card-cell` is `position-relative d-flex flex-fill` in `buttons.py` (comment "finding
  41"); `test_bulk_card_cell_fills_its_grid_column`.
- **Suggested upstream change:** make the default cell safe in flex grids (`w-100`), or document the key for them.
- **Severity:** cosmetic.

---

### 42. The experimental navigation tree is styled for Bootstrap, and its CSS loads after the theme's

- **What happened:** `crud_views_experimental`'s tree defaults (`bg-primary text-white` active row, an outline-secondary
  toggle, `text-decoration-underline` on sections) and `navigation.css` (2.5rem disclosure column and rows,
  `.5rem 1rem` link padding, 1rem text, an underlined weight-500 group label via `li > span`) are too large and heavy
  for Tabler's sidebar. The CSS is registered after the theme's, so an equal-specificity theme rule loses.
- **Resolved upstream:** #430 (`6a0fe2ab`, 2026-12-02) moved `navigation.css`'s visual defaults (sizes, padding,
  gutter, gap, type) into `:where(...)` and the group underline into the `tree:group` key (default now
  `fw-medium text-decoration-underline`); structural rules (grid placement, wrapping, focus, disclosure) stay. The
  same change (#431) set `tree:list` to `list-unstyled mb-0` and `tree:toggle` to `btn btn-outline-secondary p-2`;
  the theme replaces both keys, so neither reaches the demo.
- **Now:** the `experimental-navigation-*` keys in `buttons.py` keep Tabler's values (light-primary active row, ghost
  icon toggle, uppercase group labels; no `text-reset`, whose `!important` would compete with `text-primary`) and add
  the theme's classes: `cv-tabler-tree` (wrapper), `cv-tabler-tree-list`, `cv-tabler-tree-item`, `cv-tabler-tree-row`
  (links and group headings) and `cv-tabler-tree-toggle`. `crud_views_tabler.css` (comment "finding 42") styles only
  those classes, no `nav` prefix, no upstream DOM path and no group counter-rule: 1.75rem toggle column
  (`.cv-tabler-tree .cv-tabler-tree-toggle`, two classes so Tabler's one-class `.btn`/`.btn-icon`/`.btn-sm` never win
  by load order), 2rem rows, `.25rem .5rem` padding, `.875rem` text, body-coloured links with a hover tint, and the
  link colour (lightened in dark mode) for the current item, selected by `a.cv-tabler-tree-row[aria-current]`
  (upstream sets it exactly when it applies `link-active`; `!important` because the key's `text-primary` has it). A
  project that replaces a tree key must keep its `cv-tabler-tree*` class. Small text and the nested indent are
  restored against Tabler (finding 50). Checked in the browser against the pre-#430 look (upstream `navigation.css` at
  56b2e802 with the theme at 48ce2f2): computed tree styles and screenshots identical.
  `test_tree_css_does_not_repeat_upstream_dom_path`, `test_tree_keys_carry_theme_classes`,
  `test_tree_css_styles_theme_classes`, `test_tree_toggle_rule_outranks_tabler_buttons`,
  `test_tree_renders_with_tabler_classes`.
- **Suggested upstream change:** none left.
- **Severity:** cosmetic.

---

### 43. The experimental class keys exist only with the app installed

- **What happened:** `crud_views_experimental` registers its `experimental-navigation-*` defaults from its own
  `ready()`. A theme registering overrides for them when the app is absent would have no upstream key to extend
  (`test_every_theme_key_is_an_upstream_key`), as for the `workflow:*` keys.
- **Worked around here:** `theme_button_classes(is_installed)` in `buttons.py` drops the `workflow:*` and
  `experimental-navigation-*` keys unless their app is installed; `apps.py` registers its result.
  `test_experimental_keys_only_with_the_app`; the theme test settings list `crud_views_experimental`.
- **Suggested upstream change:** none needed; recorded as the pattern for optional apps. Upstream (2026-12-02):
  expected behaviour, keep the pattern; core will not own an optional app's class keys.
- **Severity:** cosmetic.

---

### 44. The stock navbar template brings its own `<nav><ul>`, so a shell that owns the list cannot place it

`crud_views_experimental/navigation/navbar.html` renders a complete `<nav><ul class="navbar-nav">`. Tabler's shell
(django_tabler) already owns the navbar list (and renders it twice, top bar and sidebar), so the theme ships its own
`crud_views_tabler/navigation/menu_horizontal.html` and `menu_vertical.html`, which emit only `<li>` items (groups as
dropdowns in the top bar, as section headings in the sidebar). Suggestion for upstream: an items-only block or template
that `navbar.html` wraps, so themes can reuse the item markup without the wrapper.

Upstream (2026-12-02): deferred until a consumer can replace copied stock item markup by selecting an items-only
template; a group with its own destination and a menu deeper than one dropdown are the cases to check then. The
theme's two templates stay.

Limitations of the theme's menus: a group node's own `url` is not rendered (upstream's top projection keeps it as a link
next to the heading; the roastery menus have no group destinations), and only one level of children is rendered.

---

### 45. `check_link_access` lets every signed-in user see Guardian top-level list links

- **What happened:** the old `acme_nav` menu hid Customers behind `sales.view_customer` or `sales.add_customer`. On the
  experimental navigation the Customers node is checked with `check_link_access`, which keeps the Guardian top-level
  list reachable for every signed-in user (the list scopes its rows to their grants). A user with no permissions at all
  now sees a Sales section holding Customers; before, the section was absent. Users with `add_customer` and no
  grants still see Customers, so the workaround comment that justified `add_customer` in the old menu is gone.
- **Worked around here:** not at all. alex, sam and kim see exactly the old entries (`test_menu_entries_per_demo_user`);
  `test_sections_follow_the_permissions` asserts the new behaviour (Sales with Customers alone).
- **Suggested upstream change:** none required; worth stating in the checker docs that a Guardian list link is not a
  permission signal. Upstream (2026-12-02): expected behaviour; a menu provider that wants to hide the section for
  some audience chooses its entries itself.
- **Severity:** cosmetic.

---

### 46. The stable NavBar cannot attach to pages outside its owner's URL nesting, hence a second batch ViewSet

- **What happened:** the lot's bar should show Roast batches and stay on the batch pages, but `RoastBatch` has a flat
  `batch` ViewSet (its own top-level list, no lot in the URL). The NavBar resolves its owner from the URL nesting and
  has no explicit-owner form, so those pages cannot carry the lot's bar.
- **Worked around here:** a second ViewSet over the same model, `cv_lot_batch` (`lotbatch`, parent `lot`,
  `/lot/<lot>/lotbatch/<batch>/`), is the bar's child; the flat `batch` ViewSet stays and shows no bar
  (`test_flat_batch_pages_have_no_bar`). The child item sets `label=` because the default is the ViewSet's plural.
- **Suggested upstream change:** let `CrudViewNavBarMixin` take an explicit owner object (and current view) for pages
  outside the owner's URL nesting. Upstream (2026-12-02): declined; the stable NavBar stays scoped to its owner and
  its descendants, so the second ViewSet stays.
- **Severity:** awkwardness.

---

### 47. The tree matches the current entry per ViewSet, so two ViewSets on one model need the provider to pick a side

- **What happened:** experimental navigation identifies an object node by ViewSet, model, pk and database
  (`_identity.py:_object_identity`), and a section by the current ViewSet's position in the declared ancestry. A
  roast batch is reachable through two ViewSets (flat `batch` and nested `lotbatch`, finding 46): a `lotbatch` node is
  never the current entry on the flat batch page and vice versa, so one fixed set of batch links would mark nothing
  on half the pages, and the user would cross from one side to the other by clicking.
- **Worked around here:** the lot tree's provider (`roastery/navigation.py:lot_nodes`) picks the side from
  `context.view.cv_viewset`: on a flat `batch` page the batches are flat `batch` detail links under a plain group
  (no flat per-lot list exists), everywhere else nested `lotbatch` detail links under the lot's batch list.
  `test_flat_side_keeps_flat_links`, `test_nested_side_keeps_nested_links`.
- **Suggested upstream change:** none left. #428 (closed 2026-12-02) documents per-ViewSet identity and demonstrates
  the provider's route choice in upstream's questionnaire demo (nested and flat question detail).
- **Severity:** awkwardness.

---

### 48. An explicit owner plus a current view outside its URL nesting works only through `Navigation.resolve`

- **What happened:** the flat batch pages should show the lot tree with the batch's lot as root and the batch as the
  current entry. `CrudViewNavigationMixin` and the `{% resolve_navigation %}` tag both run the attachment check
  (`_integration.py:_validate_attachment`), which rejects a current view outside the owner's ancestry ("View is
  outside navigation owner 'lot' ancestry"), even with an explicit `root`; dropping the view (`view=None`) passes
  but loses the current-entry flags and the provider's side choice (finding 47). Calling the declaration's own
  `resolve()` skips the check. Upstream's docs neither promise nor forbid this.
- **Worked around here:** `FlatLotTreeMixin` in `roastery/views.py` (on flat batch detail, update and delete) puts
  `lot_tree.resolve(NavigationContext(request=..., view=self, root=self.object.lot), name="lot")` into the context;
  the lot-scoped views use the mixin. `test_flat_side_keeps_flat_links`, `test_tree_without_lot_permission`.
- **Resolved upstream:** #428 (closed 2026-12-02) documents `Navigation.resolve(NavigationContext(request=...,
  view=..., root=...))` as the supported experimental entry point for this combination; the mixin, named and
  template attachments keep their ancestry check. Supplying a root grants no permissions: the application decides
  whether the reader may see the owner's data (here `_shows_tree`), the resolver checks each link.
- **Suggested upstream change:** none left.
- **Severity:** awkwardness.

---

### 49. ~~A tree's initial open state cannot be chosen~~ (report corrected)

- **What happened:** reported on 2026-12-01 that "Cupping sessions" and "Roast batches" start closed on the lot's
  detail page. That was wrong: the provider puts both beside the lot as top-level entries, and the stock tree opens
  the root level and the path to the current page (`_render.py:_display_nodes`), so both start open. Rendered
  2026-12-02 (lot 7 detail): `data-cv-experimental-initial-open="true"` on both panels. Upstream pointed this out
  (decision notes 2026-12-02, "downstream correction"). What does start closed at 375 px is the theme's whole "This
  lot" card, a separate collapse.
- **Worked around here:** nothing needed.
- **Suggested upstream change:** none. An open-state option would only matter for a deeper branch that should open
  while the current page is elsewhere; the demo has none.
- **Severity:** none (incorrect report).

### 50. Since #430, Tabler's own `.small` and `.list-unstyled` beat upstream's tree defaults

- **What happened:** #430 moved all of `navigation.css`'s visual defaults into `:where()`, including the small-text
  size (`:is(small, .small) { font-size: .875rem }`) and the nested panel indent (`margin-inline-start: 1rem`). At
  specificity 0 they now lose to any framework rule: Tabler's `.small, small { font-size: .875em }` (relative, so
  12.25px inside the `.875rem` tree, group headings and row subtitles shrank from 14px) and Tabler's `.list-unstyled
  { margin-inline-start: 0 }` (the stock `tree:list` value, so nested branches lost their indent). Found by comparing
  against the pre-#430 look in the browser; a baseline taken after the upstream update hid it.
- **Worked around here:** `crud_views_tabler.css` restores both with the theme's classes:
  `.cv-tabler-tree :is(small, .small) { font-size: .875rem }` and
  `.cv-tabler-tree-list .cv-tabler-tree-list { margin-inline-start: 1rem }` (`tree:list` gains `cv-tabler-tree-list`).
  `test_tree_css_restores_what_tabler_overrides_since_430`.
- **Upstream:** filed as #432 (2026-12-02) for the indent only: move upstream's indent from the panel `<ul>` onto its
  items (`[data-cv-experimental-panel] > li`), still in `:where()`, so list utilities in the `tree:list` slot cannot
  remove it; the narrow-screen limit moves with it; the theme and button references lose their "`mb-0` leaves nested
  indentation intact" claims. Verified in the browser with upstream's CSS patched by request interception: without
  the theme rule the patched tree keeps the 16px indent, root items stay at 0, and an item-class override changes only
  nested items. When #432 reaches upstream `main`, drop `.cv-tabler-tree-list .cv-tabler-tree-list` and the
  `cv-tabler-tree-list` class in the same change that adopts it: until then the two margins add up to a 32px nested
  indent (nox, CI and the demo install upstream from `main`). The small text is not upstream's problem: the stock tree is 1rem, so Bootstrap's `.small { font-size:
  .875em }` equals upstream's `.875rem` and the stock tree still shows 14px; only Tabler's `.875rem` tree shrinks it,
  and the theme's small-text rule stays (Tabler's choice of the approved look). Bootstrap's `.list-unstyled` does not
  touch margins, so the lost indent is Tabler's too.
- **Severity:** cosmetic (two restoring rules).

## Not shown in the demo

Features from the spec's feature map that were dropped or reduced, with the reason.

- **Object-detail packs:** the demo shows `split-card` (customers), `accordion` (green lots, first group open, #15)
  and the project default `tabs-vertical` (products and the rest). `card-rows` is not used.
- **`ConditionalFormSet`:** not used. The spec's "grind/bag size only for beans" is a per-row toggle, done with
  `QuerysetConditions` since #360 (#20). No formset in the domain switches as a whole.
- **Tabs for a customer's orders, addresses and subscriptions** (mockup): shown since 2026-11-19 as upstream's ViewSet
  Navigation: full-page links as tabs under the customer's name at the top of the page header (#23). Customers have
  only that NavBar; green lots have a NavBar too (Details, Cupping sessions, Roast batches, finding 46) plus the
  experimental lot tree in a side card on every lot page (findings 47 to 49), so the demo shows the stable bar alone
  and next to the experimental tree.
- **Typeahead product picker in order lines:** a plain select (upstream's queryset conditions need a stock `Select`); the typeahead is the
  customer picker on the top-level order create. Per-row typeahead plus the per-row disable script was not worth it
  for ~30 products.
- **"Restock" action view:** only "Mark default address" shows an `ActionView`; a restock button would duplicate it.
- **Category-driven sidebar:** categories (ordered, up/down) drive the product filter, not the sidebar.
- **Guardian manage page:** shown since #361 (finding 25), but only to `alex`, the seeded manage-group member;
  `CRUD_VIEWS_MANAGE_VIEWS_ENABLED=no` hides it again. The opt-in Access check card (#370) is on.
- **Upstream's tooltip-per-location recipe:** shown only as the theme's own wrapper (#2).

## Known rough edges

Left as they are, each more than a quick fix or outside this repo:

- The workflow page has no card frame, and the datetimepicker keeps its blue look (#5, #32).
- *django_tabler gap, not crud_views:* Tabler's primary-colour themes (`data-bs-theme-primary`,
  `?theme-primary=green`) need Tabler's separate `tabler-themes.min.css`, which `django_tabler` does not load. With such a choice stored the brand's sienna steps
  aside (`acme.css` applies only to `:root:not([data-bs-theme-primary])`) and Tabler's base blue shows. Picking
  "blue" is Tabler's default and is not stored, so sienna stays. The layout switch offers no colour choice, so this
  only shows when the URL parameter is used.
- Sam (roastery view permission) sees the order numbers of customers he has no grant for on a roast batch's detail;
  the order links answer 403 for him. Accepted: the roastery is shared production data.
