# Experimental navigation (Tabler theme + Acme demo) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Adopt django-crud-views' experimental navigation: Tabler support in the theme, the demo's main menu on the
API, and a green-lot tree plus lot NavBar, with roast batches reachable both flat and nested under their lot.

**Architecture:** The theme registers Tabler values for the 18 `experimental-navigation-*` class keys (only with
`crud_views_experimental` installed), adds scoped tree CSS and two new menu templates that render a resolved
navigation as `<li>` items inside Tabler's existing navbar lists. The demo declares `main` in `config/navigation.py`
(via `CRUD_VIEWS_NAVS`) and a lot tree in `roastery/navigation.py`, adds a nested `lotbatch` ViewSet, a lot NavBar,
and a split-layout template for lot-scoped pages.

**Tech Stack:** Django 6.1, django-crud-views (sibling checkout, `crud_views_experimental`), Tabler 1.6.1, pytest +
pytest-django + xdist.

**Spec:** `superpowers/specs/2026-12-01-experimental-navigation-design.md` (read it first; section numbers below
refer to it).

## Global Constraints

- Upstream `../django-crud-views` and `../django-crud-views-extensions` are read-only. Import path is
  `crud_views_experimental.navigation`; template tags `{% load crud_views_experimental_navigation %}`.
- `django_tabler` must not import crud_views; example app code never imports `django_tabler` or `crud_views_tabler`.
- No copies/overrides of upstream's `crud_views_experimental/navigation/*.html`.
- Every theme CSS rule/template and every upstream awkwardness gets an entry in
  `dev/crud_views_upstream_findings_roastery.md` **in the same commit** (next free number: 42).
- Icons are named by meaning: semantic names from `example/config/icons.py`, otherwise `tabler:<name>`.
- Test commands: always `-n auto` for whole suites (single-core only for one test / `-k`). Suites:
  `uv run pytest -n auto tests/crud_views_tabler --ds tests.crud_views_tabler.settings`,
  `uv run pytest -n auto tests/django_tabler --ds tests.django_tabler.settings`, `uv run pytest -n auto`,
  `cd example && uv run pytest -n auto`, `uv run python example/manage.py check --fail-level WARNING`.
- Lint before each commit: `uv run ruff format . && uv run ruff check .`.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Branch:
  `feature/experimental-navigation`. No push.
- nox/CI install crud_views from GitHub `main` and fail until upstream PR #427 merges; do not pin to the branch.

## Review Focus

1. A user who may view roast batches but not green lots opens a flat batch page: page renders (200), tree shows no
   lot link and no 500 (denied leaves vanish). → Task 6 `test_tree_without_lot_permission`.
2. A lot with no sessions and no batches (`RoasteryTestCase.lot`, `XX-24-001`): lot detail and its nested batch list
   render; empty flat-side group disappears. → Task 6 `test_tree_for_an_empty_lot`.
3. Nested batch create with `green_kg` above the lot's stock: form error on `green_kg`, not a 500 (the model's
   `clean()` skips the stock check without `lot_id`; `save()` raises). → Task 4 `test_nested_create_beyond_stock`.
4. Session delete and flat batch delete opened as modals still return the modal (no split layout, no tree markup).
   → Task 6 `test_delete_modals_have_no_tree`.
5. A user with no permissions at all sees Dashboard and "How this is themed" only; no section headings, no 500 from
   denied CRUD targets. → Task 3 (existing `test_sections_follow_the_permissions` kept green).

---

### Task 1: Theme class keys and tree CSS

**Files:**
- Modify: `src/crud_views_tabler/buttons.py` (add 18 keys to `TABLER_BUTTON_CLASSES`; add `theme_button_classes`)
- Modify: `src/crud_views_tabler/apps.py:30-36` (use `theme_button_classes`)
- Modify: `src/crud_views_tabler/static/crud_views_tabler/crud_views_tabler.css` (tree rules)
- Modify: `tests/crud_views_tabler/settings.py` (`"crud_views_experimental"` after `crud_views_workflow`)
- Test: `tests/crud_views_tabler/test_navigation.py` (new)
- Modify: `dev/crud_views_upstream_findings_roastery.md` (findings 42 = spec (c) incl. CSS rules, 43 = spec (f))

**Interfaces:**
- Produces: `theme_button_classes(is_installed: Callable[[str], bool]) -> dict[str, str | None]` in `buttons.py`:
  `TABLER_BUTTON_CLASSES` minus `workflow:*` keys unless `is_installed("crud_views_workflow")` and minus
  `experimental-navigation-*` keys unless `is_installed("crud_views_experimental")`. `apps.py` calls it with
  `self.apps.is_installed`.
- Produces: the tree wrapper selector `[data-cv-experimental-navigation="tree"]` styled by the theme.

- [ ] **Step 1: Write failing tests** in `tests/crud_views_tabler/test_navigation.py`:
  - `test_experimental_keys_only_with_the_app`: `theme_button_classes(lambda app: False)` has no key starting with
    `experimental-navigation-` and no `workflow:` key; with `lambda app: True` it has all 18 (`len([...]) == 18`).
  - `test_experimental_keys_are_registered`: for each of the 18 keys, `get_button_classes()[key] ==
    TABLER_BUTTON_CLASSES[key]`; `tree:wrapper` value contains `cv-experimental-navigation-tree`;
    `tree:link-section` value does not contain `text-decoration-underline`.
  - `test_tree_renders_with_tabler_classes`: build `Navigation(template="crud_views_experimental/navigation/tree.html",
    items=[NavNode(id="here", label="Here", url="/here/"), NavNode(id="grp", label="Group",
    children=[NavNode(id="leaf", label="Leaf", url="/leaf/")])])`, resolve with `NavigationContext(request=r)` where
    `r = RequestFactory().get("/here/")`, `r.user = AnonymousUser()`, `r.resolver_match = None`; `html =
    result.render()`; assert the `tree:link-active` classes appear on the `/here/` link and `aria-current="page"`,
    the toggle carries `tree:toggle` classes, and the group span carries `tree:group` classes.
  - `test_tree_css_overrides_upstream_group_underline`: the theme CSS file contains a rule for
    `[data-cv-experimental-navigation="tree"] li > span` setting `text-decoration: none`.
  - `ButtonClassTests.test_every_theme_key_is_an_upstream_key` (existing, `test_theme.py`) must stay green with the
    app installed.
- [ ] **Step 2: Run** `uv run pytest tests/crud_views_tabler/test_navigation.py` → FAIL (`ImportError:
  theme_button_classes`).
- [ ] **Step 3: Implement.** Key values (exact strings; the builder may adjust only after the browser pass in Task 7,
  updating the test): `top:wrapper` `cv-experimental-navigation-top`, `top:list` `navbar-nav`, `top:item`
  `nav-item dropdown`, `top:link` `nav-link`, `top:dropdown-link` `dropdown-item`, `top:link-active` `active`,
  `top:link-section` `active`, `top:toggle` `nav-link dropdown-toggle`, `top:group` `dropdown-header`,
  `top:dropdown` `dropdown-menu`; `tree:wrapper` `cv-experimental-navigation-tree`, `tree:list` `list-unstyled
  mb-0`, `tree:item` `position-relative`, `tree:link` `d-flex align-items-center gap-2 rounded px-2 py-1
  text-reset text-decoration-none`, `tree:link-active` `bg-primary-lt text-primary fw-semibold`,
  `tree:link-section` `fw-semibold`, `tree:toggle` `btn btn-ghost-secondary btn-icon btn-sm`, `tree:group`
  `text-uppercase text-secondary small fw-medium`. CSS (scoped to the tree wrapper, specific enough to beat
  upstream's `navigation.css`, which loads later): grid toggle column ~1.75rem instead of 2.5rem, link padding from
  the class keys (zero upstream's `.5rem 1rem`), `min-block-size` ~2rem, `li > span { text-decoration: none;
  font-weight: inherit }`, font size `.875rem`, active link colour that keeps contrast in dark mode (as
  `.cv-tabler-navbar .nav-link.active` does). Comment each rule with its finding number.
- [ ] **Step 4: Run** the new file, then the whole theme suite (`-n auto`) → PASS; `check --fail-level WARNING` on the
  theme test settings via `test_system_checks_pass` → PASS.
- [ ] **Step 5: Write findings 42 and 43** (format as finding 41: What happened / Worked around here / Suggested
  upstream change / Severity).
- [ ] **Step 6: Commit** `feat(theme): Tabler classes and CSS for experimental navigation`.

### Task 2: Theme menu templates

**Files:**
- Create: `src/crud_views_tabler/templates/crud_views_tabler/navigation/menu_horizontal.html`
- Create: `src/crud_views_tabler/templates/crud_views_tabler/navigation/menu_vertical.html`
- Test: `tests/crud_views_tabler/test_navigation.py`
- Modify: `dev/crud_views_upstream_findings_roastery.md` (finding 44 = spec (a))

**Interfaces:**
- Consumes: a `ResolvedNavigation` rendered via `{% render_navigation result template="…" %}`; context `nodes`
  (presentation dicts with `label`, `icon`, `url`, `active`, `active_ancestor`, `current_page`, `children`).
- Produces: the two template paths above. Output is a sequence of `<li>` (no `<nav>`, no `<ul>` around the top
  level). Supports top-level links and one level of groups; deeper children are not rendered.

Markup (reproduce today's `example/templates/django_tabler/includes/nav_menu.html`; "on" = `active or
active_ancestor or current_page`):
- top-level link: `<li class="nav-item[ active]"><a class="nav-link" href="…"[ aria-current="page"]><span
  class="nav-link-icon">{% cv_icon node.icon %}</span><span class="nav-link-title">{{ node.label }}</span></a></li>`
  (`aria-current="page"` only for `current_page`; icon span only when `node.icon`).
- group, horizontal, ≥2 children: `<li class="nav-item dropdown[ active]">` + `<a class="nav-link dropdown-toggle"
  href="#" data-bs-toggle="dropdown" data-bs-auto-close="true" role="button" aria-haspopup="true"
  aria-expanded="false">` icon + title, then `<div class="dropdown-menu">` with `<a class="dropdown-item[ active]"
  href="…"[ aria-current="page"]>{{ label }}</a>` per child.
- group, horizontal, 1 child: that child as a top-level link.
- group, vertical: `<li class="nav-item nav-section mt-2"><div class="nav-link text-uppercase small
  text-secondary">{{ label }}</div></li>` then each child as a top-level link.
- Hidden screen-reader text "Current section" on an "on" group toggle that is not the current page, using
  `{% cv_button_class 'context' 'hidden-label' %}` like upstream, placed after the title span.

- [ ] **Step 1: Write failing tests** (`MenuTemplateTests`, RequestFactory as in Task 1, request path `/b/`):
  navigation `[NavNode(id="home", label="Home", url="/", icon="tabler:home"), NavNode(id="s", label="Sales",
  icon="tabler:building-store", children=[NavNode(id="a", label="A", url="/a/"), NavNode(id="b", label="B",
  url="/b/")]), NavNode(id="one", label="Dev", children=[NavNode(id="t", label="Theming", url="/t/")])]`.
  - `test_horizontal_folds_groups_into_dropdowns`: regex `<li class="nav-item dropdown active">\s*<a
    class="nav-link dropdown-toggle"` before `Sales`; `<a class="dropdown-item active" href="/b/"
    aria-current="page">`; `<a class="dropdown-item" href="/a/">\s*A\s*</a>`; `/t/` rendered as `<a
    class="nav-link" href="/t/">`; no `nav-section`; output starts (stripped) with `<li` (no `<nav`/`<ul`).
  - `test_vertical_renders_section_headings`: `class="nav-item nav-section mt-2"` before `Sales` and before `Dev`;
    no `dropdown-toggle`; `<li class="nav-item active">\s*<a class="nav-link" href="/b/" aria-current="page">`.
  - `test_icons_render_as_tabler_svg`: the `Home` link contains `<span class="nav-link-icon"><svg`.
- [ ] **Step 2: Run** → FAIL (`TemplateDoesNotExist`).
- [ ] **Step 3: Implement both templates** (`{% load crud_views %}`, `{% autoescape on %}`), comment at the top
  naming finding 44.
- [ ] **Step 4: Run** theme suite → PASS.
- [ ] **Step 5: Write finding 44** (stock `navbar.html` brings its own `<nav><ul class="navbar-nav">`; a shell that
  owns the navbar list can't place it; suggestion: an items-only block/template in upstream).
- [ ] **Step 6: Commit** `feat(theme): Tabler menu templates for experimental navigation`.

### Task 3: Demo main menu on the experimental API

**Files:**
- Create: `example/config/navigation.py`
- Modify: `example/config/settings.py` (`"crud_views_experimental"` in `INSTALLED_APPS` after `crud_views`;
  `CRUD_VIEWS_NAVS = {"main": "config.navigation.main"}`; drop `"acme_nav"` from `TEMPLATES[0]["OPTIONS"]["libraries"]`
  and fix the comment at line 97)
- Modify: `example/templates/django_tabler/includes/nav_menu.html`
- Delete: `example/config/templatetags/acme_nav.py`
- Test: `example/dashboard/tests.py` (`NavigationTests`)

**Interfaces:**
- Produces: `config.navigation.main: Navigation` (name `main`).
- Consumes: Task 2 template paths.

`main` items, in order (labels and icons as today's `acme_nav.MENU`):
`NavNode(id="dashboard", label="Dashboard", url_name="dashboard:index", icon="tabler:dashboard")`; groups `sales`
("Sales", icon `sales`: `customer`, `orders`, `subscriptions`), `catalog` ("Catalog", `catalog`: `product`,
`category`), `roastery` ("Roastery", `roastery`: `lot`, `batch`, `shipment`), `developer` ("Developer",
`tabler:code`: `showcaseitem` with label "Form showcase" and icon `tabler:layout-grid`, then
`NavNode(id="theming", label="How this is themed", url_name="theming", icon="tabler:palette")`), `users` ("Users",
`tabler:users`: `NavNode(id="users", label="Users", url_name="dashboard:users", permission="auth.view_user",
icon="tabler:users")`). ViewSet entries are `NavNode(id=…, viewset="<name>", key="list", label=<today's label>)`
(labels: Customers, Orders, Subscriptions, Products, Categories, Green lots, Roast batches, Shipments).
`nav_menu.html` becomes: `{% load crud_views_experimental_navigation %}{% resolve_navigation "main" as main %}` and
`{% render_navigation main template=… %}` choosing `menu_horizontal.html` when `nav_layout == "horizontal"`, else
`menu_vertical.html`; keep a short comment (defined once in `config/navigation.py`, resolved per include).

- [ ] **Step 1: Write/adjust tests** in `NavigationTests`:
  - keep `test_top_bar_folds_sections_into_dropdowns`, `test_a_section_with_one_entry_is_a_plain_link_in_the_top_bar`,
    `test_sections_follow_the_permissions`, `test_customers_open_for_account_managers_without_a_global_view` unchanged;
  - keep `test_active_entry_marks_its_section_in_the_top_bar` unchanged;
  - new `test_menu_entries_per_demo_user` (seed via `seed_demo`'s per-app `seed(rng, world)` as
    `RoasteryTestCase.setUpTestData` does): sidebar link hrefs for alex = `/`, `/customer/`, `/orders/`,
    `/subscriptions/`, `/product/`, `/category/`, `/lot/`, `/batch/`, `/shipment/`, `/showcaseitem/`, `/theming/`,
    `/users/` (reverse the names rather than hard-coding); sam and kim = the same minus showcase and users;
  - new `test_nested_order_page_marks_customers`: on `order-detail` of a seeded order as alex, the sidebar `<li
    class="nav-item active">` link is `/customer/`, and `/orders/` is not active;
  - new `test_users_create_page_does_not_mark_users`: on `dashboard:user_create` as alex, no active `/users/` item.
- [ ] **Step 2: Run** `cd example && uv run pytest dashboard/tests.py -k Navigation` → the new tests FAIL.
- [ ] **Step 3: Implement** `config/navigation.py`, settings, `nav_menu.html`; delete `acme_nav.py`.
- [ ] **Step 4: Run** the full example suite (`-n auto`) and `check --fail-level WARNING` → PASS (also
  `sales/tests/test_orders.py::…test_nav_has_orders_for_every_role` and the subscriptions nav test).
- [ ] **Step 5: Commit** `feat(example): main menu on experimental navigation`.

### Task 4: Nested roast batches under the lot

**Files:**
- Modify: `example/roastery/views.py` (new ViewSet `cv_lot_batch`, five views; docstring at top)
- Modify: `example/roastery/forms.py` (`LotBatchForm`; guard `lot` field in `RoastBatchForm.__init__`)
- Modify: `example/roastery/urls.py` (add `cv_lot_batch.urlpatterns`)
- Test: `example/roastery/tests.py` (`NestedBatchTests`)

**Interfaces:**
- Produces: `cv_lot_batch = ViewSet(model=RoastBatch, name="lotbatch", icon_header="batch",
  parent=ParentViewSet(name="lot"))`; router names `lotbatch-list|create|detail|update|delete`, kwargs `lot_pk`
  (+ `pk`), e.g. `/lot/7/lotbatch/21/detail/`. Views `LotBatchListView`, `LotBatchCreateView`
  (`CreateViewParentMixin`), `LotBatchDetailView`, `LotBatchUpdateView`, `LotBatchDeleteView` (`cv_modal = True`),
  mirroring the flat ones (same table minus the `lot` column and filter, same property display minus `lot`).
- Produces: `LotBatchForm(RoastBatchForm)` with `Meta.fields` without `"lot"` and a layout without it.
- `LotBatchCreateView.get_form_kwargs()` returns kwargs whose `instance` is `RoastBatch(lot=self.cv_get_parent_object())`,
  so the model's stock check runs during validation. `LotBatchUpdateView` uses `LotBatchForm` (lot can't change).

- [ ] **Step 1: Write failing tests** (`NestedBatchTests(RoasteryTestCase)`, as alex unless noted):
  - `test_nested_list_shows_only_this_lots_batches`: `lotbatch-list` for the seeded lot with batches lists exactly
    its batch pks.
  - `test_nested_create_takes_the_lot_from_the_url`: POST valid data (no `lot`) to `lotbatch-create` for
    `self.lot` → redirect; new batch has `lot == self.lot`; `self.lot.kg_on_hand` decreased by `green_kg`.
  - `test_nested_create_beyond_stock`: `green_kg` = `self.lot.kg_on_hand + 1` → 200, form error on `green_kg`
    containing "has only".
  - `test_nested_and_flat_detail_show_the_same_batch`: both `batch-detail` and `lotbatch-detail` return 200 for the
    same batch.
  - `test_wrong_lot_is_404`: `lotbatch-detail` with another lot's `lot_pk` → 404.
  - `test_sam_cannot_create_nested`: as sam → 403 on `lotbatch-create`.
- [ ] **Step 2: Run** `cd example && uv run pytest roastery/tests.py -k NestedBatch` → FAIL (`NoReverseMatch`).
- [ ] **Step 3: Implement.**
- [ ] **Step 4: Run** example suite and check → PASS.
- [ ] **Step 5: Commit** `feat(example): roast batches nested under their lot`.

### Task 5: Lot NavBar, no Sessions button

**Files:**
- Modify: `example/roastery/views.py` (`lot_navbar`, `LotNavbarMixin`; mixin on lot detail/update/delete, all session
  views, all `lotbatch` views; `LotDetailView.cv_context_actions = ["home", "update", "delete"]`,
  `cv_context_actions_inline = ["update"]`; remove the `ChildContextButton` "sessions" from `cv_lot` if nothing else
  uses it)
- Test: `example/roastery/tests.py` (`LotNavbarTests`, reusing `navbar()`/`active()` imported from
  `sales.tests.test_navbar`)
- Modify: `dev/crud_views_upstream_findings_roastery.md` (finding 45 = spec (b))

**Interfaces:**
- Produces: `lot_navbar = NavBar(viewset="lot", items=[NavItem(key="detail", label=_("Details")),
  NavItem(child="cupping"), NavItem(child="lotbatch")])`; `class LotNavbarMixin(CrudViewNavBarMixin): cv_navbar =
  lot_navbar`.

- [ ] **Step 1: Write failing tests:**
  - `test_lot_pages_have_the_bar`: on `lot-detail`, `lot-update` for a seeded lot: labels `["Details", "Cupping
    sessions", "Roast batches"]`, active `["Details"]` on detail.
  - `test_nested_pages_mark_their_section`: `cupping-list`, `cupping-detail` → active `["Cupping sessions"]`;
    `lotbatch-list`, `lotbatch-detail`, `lotbatch-update` → active `["Roast batches"]`.
  - `test_flat_batch_pages_have_no_bar`: `batch-list`, `batch-detail` → `navbar(response) is None`.
  - `test_sessions_button_is_gone`: lot detail has no `cv-key="sessions"`.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement**; check whether `test_breadcrumb_two_levels` and other existing roastery tests still match
  (the owner header replaces the breadcrumb block on bar pages; update their selectors only, not their intent).
- [ ] **Step 4: Run** example suite + check → PASS.
- [ ] **Step 5: Write finding 45**, **Commit** `feat(example): lot NavBar with sessions and nested batches`.

### Task 6: The lot tree

**Files:**
- Create: `example/roastery/navigation.py` (`lot_tree`, provider)
- Create: `example/roastery/templates/roastery/lot_page.html` (split layout; extends `project/crud_views.html`)
- Create: `example/roastery/templates/roastery/lot_tree_node.html` (node content)
- Create: `example/static/acme/lot-tree.js` (collapse the tree card below `lg` on load)
- Modify: `example/roastery/views.py` (`LotTreeMixin`, `FlatLotTreeMixin`; attach to views)
- Test: `example/roastery/tests.py` (`LotTreeTests`)
- Modify: `dev/crud_views_upstream_findings_roastery.md` (findings 46 = spec (d), 47 = spec (e), 48 = spec (g))

**Interfaces:**
- Consumes: `cv_lot`, `cv_session`, `cv_lot_batch`, `cv_batch`; theme tree classes (Task 1).
- Produces: `lot_tree = Navigation(viewset="lot", label=_("This lot"),
  template="crud_views_experimental/navigation/tree.html", node_content_template="roastery/lot_tree_node.html",
  items=lot_nodes)`; `lot_nodes(context: NavigationContext) -> list[NavNode]`.
- Produces: `LotTreeMixin(CrudViewNavigationMixin)` with `cv_navigations = {"lot": lot_tree}`,
  `cv_extends_template = "roastery/lot_page.html"`, `get_context_data` adds `lot_tree =
  self.cv_resolve_navigation("lot")`. `FlatLotTreeMixin` (not the navigation mixin) with the same
  `cv_extends_template`, adding `lot_tree = lot_tree.resolve(NavigationContext(request=self.request, view=self,
  root=self.object.lot), name="lot")`.

Provider (`lot_nodes`): `lot = context.root`; side is flat when `context.view.cv_viewset is cv_batch`. Nodes:
1. `NavNode(id=f"lot:{lot.pk}", viewset="lot", key="detail", obj=lot, average=<lot.average_score as str or None>)`
2. `NavNode(id="sessions", viewset="cupping", key="list", known_ancestors=(lot,), label=_("Cupping sessions"),
   count=<n>, children=[NavNode(id=f"session:{s.pk}", viewset="cupping", key="detail", obj=s,
   known_ancestors=(lot,), label=f"{s.held_on:%d %b %Y}", average=<str or None>) …])`, sessions
   `lot.sessions.prefetch_related("scores").order_by("-held_on", "-pk")`.
3. nested side: `NavNode(id="batches", viewset="lotbatch", key="list", known_ancestors=(lot,), label=_("Roast
   batches"), count=<n>, children=[NavNode(id=f"batch:{b.pk}", viewset="lotbatch", key="detail", obj=b,
   known_ancestors=(lot,), label=f"#{b.pk} · {b.roasted_on:%d %b}", profile=b.get_profile_display(),
   loss=<str or None>) …])`; flat side: `NavNode(id="batches", label=_("Roast batches"), icon="batch",
   children=[… viewset="batch", key="detail", obj=b, no known_ancestors …])`. Batches `lot.batches.order_by(
   "-roasted_on", "-pk")`. Metadata values must be JSON types (str/int/None; decimals as `str`).
Node content: icon + label, then right-aligned (`ms-auto`) badge: `average` → `badge bg-green-lt` (lot: `⌀ …`,
`bg-secondary-lt`), `count` → secondary number, `profile`/`loss` → small secondary "light · −11.7 %".
`lot_page.html`: overrides `{% block content %}` to `<div class="row g-3"><div class="col-lg-3">` card ("This lot"
header, `d-lg-none` toggle button `data-bs-toggle="collapse"` for `#lot-tree`, body `id="lot-tree" class="collapse
show d-lg-block"` containing `{% render_navigation lot_tree %}`) `</div><div class="col-lg-9">{{ block.super
}}</div></div>`; `extra_head`/`extra_js` add upstream's `crud_views_experimental/navigation/navigation.css` (before
nothing else of the theme) and `tree.js`, plus `acme/lot-tree.js` (if `matchMedia("(max-width: 991.98px)")`
matches, hide `#lot-tree` via `window.tabler.Collapse.getOrCreateInstance(el, {toggle: false}).hide()`).
Attach `LotTreeMixin` to lot detail/update/delete, all session views, all `lotbatch` views; `FlatLotTreeMixin` to
`BatchDetailView`, `BatchUpdateView`, `BatchDeleteView`. Flat list/create get nothing.

- [ ] **Step 1: Write failing tests** (`LotTreeTests(RoasteryTestCase)`; helper `tree(html)` returns the `<nav …
  data-cv-experimental-navigation="tree">` element's HTML or None; seeded lot `L` with sessions and batches; `b` one
  of its batches):
  - `test_tree_on_lot_scoped_pages`: present on `lot-detail`, `lot-update`, `cupping-list`, `cupping-detail`,
    `lotbatch-list`, `lotbatch-detail`, `batch-detail`, `batch-update`; absent on `batch-list`, `batch-create`,
    `lot-list`.
  - `test_lot_detail_marks_the_lot`: on `lot-detail`, the lot's link has `aria-current="page"`; tree contains every
    session's `cupping-detail` URL and every batch's `lotbatch-detail` URL; no `batch-detail` URL.
  - `test_flat_side_keeps_flat_links`: on `batch-detail` of `b`: every batch link is a `batch-detail` URL, none is
    `lotbatch-`; `b`'s link has `aria-current="page"`; the lot link is the `lot-detail` URL.
  - `test_nested_side_keeps_nested_links`: on `lotbatch-detail` of `b`: batch links are `lotbatch-detail` URLs;
    `b`'s link is current.
  - `test_session_page_marks_its_section`: on `cupping-detail`, the session link is current, and the "Cupping
    sessions" link carries the theme's `tree:link-section` classes.
  - `test_tree_without_lot_permission` (Review Focus 1): a new user with only `roastery.view_roastbatch` opens
    `batch-detail` → 200, no `lot-detail` URL in the tree.
  - `test_tree_for_an_empty_lot` (Review Focus 2): `lot-detail` and `lotbatch-list` for `self.lot` → 200, tree has
    the lot link and "Cupping sessions"; `batch-…` flat side not applicable.
  - `test_delete_modals_have_no_tree` (Review Focus 4): GET `cupping-delete` and `batch-delete` with the request
    header the demo's modal tests use (find it in `sales/tests` with `grep -rn "HTTP_X\|modal" example/sales/tests`)
    → 200, no `data-cv-experimental-navigation`.
  - `test_tree_assets_only_on_tree_pages`: `navigation.css`/`tree.js` linked on `lot-detail`, not on `batch-list`.
- [ ] **Step 2: Run** `cd example && uv run pytest roastery/tests.py -k LotTree` → FAIL.
- [ ] **Step 3: Implement** provider, templates, script, mixins; attach.
- [ ] **Step 4: Run** example suite + check (`experimental_navigation.E001–E005` must not fire) → PASS.
- [ ] **Step 5: Write findings 46–48** (identity per ViewSet with two ViewSets on one model; explicit owner + unrelated
  current view only via direct `resolve`, re-check after upstream updates; no initial-open option).
- [ ] **Step 6: Commit** `feat(example): green-lot tree on lot, session and batch pages`.

### Task 7: Docs, trackers, full verification and browser pass

**Files:**
- Modify: `docs/theme_internals.md` (new `## Experimental navigation` section before `## Overridden templates`: the
  18 keys and their conditional registration, the two menu templates and their supported depth, the tree CSS,
  "Using experimental navigation with Tabler": enable the app, render `main` with a menu template, include
  `navigation.css`/`tree.js` on tree pages; link upstream's `experimental/navigation.md`)
- Modify: `docs/demo.md` (lot tree, lot NavBar, flat vs nested batches, one paragraph)
- Modify: `dev/crud_views_upstream_status.md` (`## Update 2026-12-01: link access (#407–#422) and experimental
  navigation (#423, #425)` at the top, in the file's prose style, with the browser log)
- Modify: `CLAUDE.md` (remove `acme_nav`; `config/navigation.py` + `CRUD_VIEWS_NAVS`; `crud_views_experimental` in
  the apps; roastery: lot tree, lot NavBar, `lotbatch`)

- [ ] **Step 1: Run all suites** (`-n auto`), `check --fail-level WARNING`, ruff, `uvx nox -s docs` → all PASS
  (docs strict).
- [ ] **Step 2: Browser pass** (`task up` or runserver on a free port; headless Chromium): lot detail, cupping
  detail, nested batch detail, flat batch detail, dashboard menu; as alex and kim; light and dark; 1280 and 375 px.
  Check: `document.documentElement.scrollWidth === clientWidth`; tree toggles open/close; active/current contrast
  readable in dark; 375 px tree card starts collapsed and its toggle opens it; top bar dropdowns and sidebar
  headings match the pre-change look. Fix CSS/class values found here (update Task 1's test values) and log each in
  the findings.
- [ ] **Step 3: Write docs and trackers**; rerun `uvx nox -s docs`.
- [ ] **Step 4: Commit** `docs: experimental navigation adoption (#423, #425) and link access (#407–#422)`.
