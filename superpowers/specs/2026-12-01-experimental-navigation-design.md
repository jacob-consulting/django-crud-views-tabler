# Experimental navigation in the Tabler theme and the Acme demo: design

Date: 2026-12-01. Upstream: django-crud-views `main` at `84173229` plus PR #427 (#425, branch
`gsd/phase-06.56-…`), treated as merged.

## Intent

django-crud-views gained two features since this repo's last sync (2026-11-23, #400):

1. **Link-access rework** (#407, #412, #413, #419, #416, #422): `check_link_access` is public, breadcrumb links are
   access-checked. No stock template changed. All four suites and `check --fail-level WARNING` pass against the
   checkout unchanged (theme 115, shell 36, crispy 36, example 282). Needs a tracker entry only.
2. **Experimental navigation** (#423, moved into the optional app `crud_views_experimental` by #425): named menus and
   owner-rooted entity trees whose CRUD links are decided by `check_link_access`, with `active` /
   `active_ancestor` / `current_page` flags, 18 `experimental-navigation-*` class keys, four templates,
   `navigation.css` and `tree.js`. Reference: `../django-crud-views/docs/experimental/navigation.md`,
   `docs/reference/theme.md#experimental-navigation-overrides`, `docs/reference/javascript.md#experimental-navigation`.

Why adopt it: this repo is one of the sibling themes that exist to find where django-crud-views is hard to theme
before 1.0. The maintainer decided the theme may use experimental features: there are no downstream projects on
django-crud-views-tabler, so experimental breaking changes are simply followed.

## Goals

- **Theme support.** A Tabler project that enables `crud_views_experimental` gets a tree that looks native and two
  Tabler menu templates (top bar, sidebar), without copying upstream templates.
- **Demo main menu on the API.** `example/config/templatetags/acme_nav.py` is replaced by a `main` Navigation; the
  same entries are visible to alex, sam and kim as today (verified: `check_link_access` on the list views gives the
  same set as today's `has_perm` checks, including Sam's Customers through Guardian grants), and the Customers
  "view or add" workaround disappears.
- **Demo lot tree.** A tree per green lot (the lot, its cupping sessions, its roast batches) in a left column on every
  lot-scoped page, as upstream's questionnaire split layout.
- **Demo lot NavBar.** A stable ViewSet Navigation bar for lots, *in addition to* the tree, as upstream's
  questionnaire example combines the two.
- **Batches on both sides.** A second, nested ViewSet for `RoastBatch` under the lot, so the lot NavBar covers
  batches, while the flat batch pages stay and show the tree through an explicit root.
- Tracker and findings updated; published docs describe the theme's support.

## Non-goals

- No change to the customer pages: their NavBar stays the stable ViewSet Navigation example, no tree there.
- The tree stays roastery-only: no catalog products ("Sold as") branch.
- No reusable split-layout block in the theme yet; the split layout is demo code until a second user needs it.
- No overrides of upstream's four `crud_views_experimental/navigation/*.html` templates.
- No upstream change: `../django-crud-views` stays read-only; gaps are worked around here and logged.
- No push, no PR without the maintainer's go.

## Anti-goals

- Copied upstream navigation templates (they drift silently, and this surface is experimental, so drift is likely).
- A menu conversion that changes who sees which entry.
- A tree that silently jumps a visitor between the flat and nested batch pages.
- Class keys registered without the app installed (would raise `crud_views.W362` in projects that don't use it).

## Constraints

- CLAUDE.md fix order: upstream hook (class keys, settings, blocks) → CSS in `crud_views_tabler.css` → new template.
  Every theme CSS rule or template, and every upstream awkwardness, gets an entry in
  `dev/crud_views_upstream_findings_roastery.md` in the same commit; `dev/crud_views_upstream_status.md` gets a
  dated `## Update 2026-12-01` section.
- `django_tabler` must not import crud_views (a test greps it): everything that renders an experimental result lives
  in `crud_views_tabler` or `example/`. App code under `example/` never imports `django_tabler` or
  `crud_views_tabler`.
- nox, CI and the Render demo install django-crud-views from GitHub `main`. `crud_views_experimental` exists there only
  once PR #427 is merged (`crud_views.experimental.navigation` before it). Until then those runs fail at import; local
  development against the sibling checkout is the reference. Do not pin to the branch.
- Experimental compatibility: minor upstream releases may break this surface; nothing here promises stability to
  others.
- `RoastBatch` model, seed and permissions stay as they are; the second ViewSet is views and URLs only.

## Approaches considered

1. **Theme supports the feature, demo uses it** (picked). The theme registers Tabler values for the 18 class keys
   (only when the app is installed), adds a few scoped CSS rules, and ships two *new* menu templates the demo selects
   with `{% render_navigation … template=… %}`. Any Tabler project benefits; follows the fix order; no copies.
2. **Demo only.** Keys in the example's `CRUD_VIEWS_BUTTON_CLASSES`, templates and CSS under `example/`. Cheaper, but
   the theme gains nothing and other Tabler projects get Bootstrap defaults.
3. **Theme overrides upstream's four templates.** Full control of the markup, but exactly the copies that drift, on a
   surface that is experimental. Last resort by CLAUDE.md.

The main-menu conversion (Goal 2) was confirmed separately by the maintainer: it keeps the demo's own menu on the
feature even though visitors see little difference. For the tree's place, three mockups were compared (left column next to the content, right column, offcanvas from the
header); the maintainer picked **left column, like upstream**. For batches, "nested only" (losing the explicit-root
case and the flat URLs) and "flat only" (no NavBar on batch pages) were weighed; the maintainer picked **both**, each
side keeping its own links.

## Design

### 1. Theme (`src/crud_views_tabler/`)

**Class keys.** `buttons.TABLER_BUTTON_CLASSES` gains the 18 `experimental-navigation-top:*` and
`experimental-navigation-tree:*` keys. `CrudViewsTablerConfig.ready()` registers them only when
`self.apps.is_installed("crud_views_experimental")`, the same pattern as the `workflow:*` keys. Tree values aim at the
approved mockup:

- current item (`tree:link-active`): Tabler's light primary background with primary text, semibold
  (`bg-primary-lt`-style; exact classes left to the builder, tested light and dark for contrast like the NavBar's
  active tab, `crud_views_tabler.css` line ~83);
- section containing the current page (`tree:link-section`): bold, no underline;
- toggle (`tree:toggle`): a small ghost icon button;
- group (`tree:group`): small uppercase secondary heading;
- `tree:wrapper` keeps upstream's `cv-experimental-navigation-tree` marker class.
`top:*` values target Tabler's navbar (`nav-item`, `nav-link`, `dropdown-menu`, `dropdown-item`, `active`); they matter
for projects that use the stock `navbar.html`, not for the demo, which uses the theme's own menu templates.

**CSS** (`crud_views_tabler.css`, scoped to `[data-cv-experimental-navigation="tree"]`): compact rows instead of
upstream's 2.5rem toggle column and `.5rem 1rem` link padding (keep a usable touch target; the builder picks the
numbers and checks 375px), Tabler chevron look for the `&#8250;` toggle, Tabler font size. Upstream's
`navigation.css` also hard-codes `li > span { font-weight: 500; text-decoration: underline; }`, so every group row is
underlined whatever `tree:group` says; the theme overrides that too. `navigation.css` is included per page and so loads
after `crud_views_tabler.css`: the theme's rules must win on specificity, not order. Each rule gets a findings entry.

**Menu templates** (new, not overrides): `crud_views_tabler/navigation/menu_horizontal.html` and
`menu_vertical.html`. They render a resolved navigation's `nodes` as `<li>` items to be placed *inside* the shell's
existing navbar `<ul>` (django_tabler includes `nav_menu.html` there twice, `nav_layout` `"horizontal"` and
`"vertical"`). Markup and behaviour reproduce today's `example/templates/django_tabler/includes/nav_menu.html`:

- top-level link node → `nav-item` with `nav-link-icon` + `nav-link-title`;
- group node, horizontal: dropdown (`nav-link dropdown-toggle`, `data-bs-toggle="dropdown"`, `dropdown-menu`,
  `dropdown-item`); a group with a single child renders as that child's plain link;
- group node, vertical: a `nav-section` heading followed by its children as `nav-item`s;
- `active` / `active_ancestor` → Tabler `active` on the `nav-item` / `dropdown-item`; `current_page` →
  `aria-current="page"`; keep upstream's hidden "Current section"/"Current item" text pattern for screen readers.
Upstream's stock `navbar.html` cannot be used here: it emits its own `<nav><ul class="navbar-nav">`, which would nest
a second list inside Tabler's. Logged as a finding.

Assets: the theme does not auto-include `navigation.css`/`tree.js` (upstream: per-page opt-in). `tree.js` uses the
stock collapse adapter and `window.tabler.Collapse` through the registered `tabler` namespace; no theme script.

**Theme tests** (`tests/crud_views_tabler/`): keys registered with the app installed and absent without it (test
settings gain `crud_views_experimental`; a no-app case asserts no `experimental-navigation-*` key and no W362);
a resolved tree renders with the Tabler classes; both menu templates render links, groups as dropdown/heading,
single-child groups as links, `active` and `aria-current`.

### 2. Demo main menu

- `example/config/settings.py`: `crud_views_experimental` in `INSTALLED_APPS`; `CRUD_VIEWS_NAVS = {"main":
  "config.navigation.main"}`.
- New `example/config/navigation.py` (declarative module; `config` is not an app but importable): `main` with the same
  order, labels, icons and sections as `acme_nav.MENU`:
  - Dashboard: named URL `dashboard:index`;
  - Sales / Catalog / Roastery / Developer: group nodes; ViewSet entries are CRUD targets `key="list"` on
    `customer`, `orders`, `subscriptions`, `product`, `category`, `lot`, `batch` (flat), `shipment`,
    `showcaseitem`;
  - "How this is themed": named URL `theming`, no permission; Users: named URL `dashboard:users` with
    `permission="auth.view_user"`.
- `example/templates/django_tabler/includes/nav_menu.html` resolves `main` and renders it with the theme template for
  its `nav_layout`. It is included twice per page, so `main` resolves twice; accepted (both are cheap after the first
  permission lookup). `acme_nav.py` and its `TEMPLATES['OPTIONS']['libraries']` entry go.
- **Active-state changes** (upstream's rules replace the prefix matching), accepted as more correct:
  - on nested order/subscription pages under a customer, **Customers** is active (today: Orders/Subscriptions);
  - on the users "new" page, Users is no longer active (named URLs match exactly);
  - on nested lot pages (sessions, nested batches), **Green lots** is active; **Roast batches** only on flat batch
    pages.

### 3. Lot NavBar

`LotNavbarMixin(CrudViewNavBarMixin)` with `NavBar(viewset="lot", items=[NavItem(key="detail", label="Details"),
NavItem(child="cupping"), NavItem(child="<nested batch>")])`, on the lot's detail/update/delete views and every
cupping-session and nested-batch view, like `CustomerNavbarMixin`. Rendered by the theme's existing owner header
(`page.html`: breadcrumb, avatar, owner name as h1, bordered tabs, view title as section heading or left out when it
repeats the tab). Lot detail's toolbar drops the "Sessions" button: `cv_context_actions = ["home", "update",
"delete"]`, `cv_context_actions_inline = ["update"]`.

### 4. Batches on both sides

- **Flat `batch`** (unchanged URLs, `/batch/<pk>/…`): list with lot/profile filter, create with the lot field,
  detail/update/delete. No NavBar.
- **Nested**, a new ViewSet on `RoastBatch` with `parent=ParentViewSet(name="lot")` (name e.g. `lotbatch`; builder's
  call): list (this lot's batches), create (lot from the URL, `RoastBatchForm` without the lot field; the model's
  stock check in `clean()` needs `instance.lot` set before validation), detail, update, delete. Same permissions.
- Main menu "Roast batches" and the global list keep pointing at the flat pages.

### 5. Lot tree

- One declaration in the roastery app, e.g. `roastery/navigation.py: lot_tree = Navigation(viewset="lot",
  template="crud_views_experimental/navigation/tree.html", node_content_template=<demo template>, items=<provider>)`.
  `viewset="lot"` names the owner, so the mixin supplies the lot as `context.root`
  (`crud_views_experimental/navigation/_integration.py:92-107`); `Navigation`'s default template is the top-menu
  `navbar.html`, hence the explicit tree template. The provider is rooted at `context.root` (the lot):
  - lot node: CRUD `lot` `detail`; badge: lot average score;
  - "Cupping sessions": CRUD `cupping` `list` with `known_ancestors` the lot; children: each session's `detail`,
    badge: session average;
  - "Roast batches": **nested side** → CRUD nested `list` with children nested `detail`; **flat side** → a plain
    group (no flat per-lot list exists) with children flat `batch` `detail`; caption: profile and weight loss.
  - Side = the current page's ViewSet: flat `batch` views → flat side; everything else → nested side. So batch links
    never cross sides; lot and session links exist once and lead to the lot's (NavBar) pages from either side.
  - Session and batch links open the detail page for everyone; editing stays a toolbar action there.
  - Order: sessions by date descending, batches newest first (as the mockups); batch queries batched per tree
    (`select_related`/one query per collection), no query per node.
- Metadata (`average`, `profile`, `weight_loss`, counts) as node keywords/`metadata_hook`, rendered by a demo
  `node_content_template` (badges as in the mockup); labels: lot code, session date, `#<n> · <date>` for batches.
- **Attachment:** `CrudViewNavigationMixin` with `cv_navigations = {"lot": lot_tree}` on lot detail/update/delete,
  all cupping-session views and all nested-batch views. Flat batch detail/update/delete resolve it **in the view**:
  `lot_tree.resolve(NavigationContext(request=self.request, view=self, root=self.object.lot), name="lot")`, put into
  the template context. The template tag cannot do it: with an owner set, a flat batch view as current view fails
  upstream's attachment check ("View is outside navigation owner 'lot' ancestry", `_integration.py:84-89`), and
  `view=None` would lose the current-item flags and the provider's side choice. The direct `Navigation.resolve`
  skips that check; nothing in upstream's docs says whether that is intended, so it is a finding (e) and the first
  thing to re-check after an upstream update. Flat batch list/create show no tree.
- **Modals:** session delete and flat batch delete keep `cv_modal = True`. In the modal they show no NavBar, tree or
  split layout; the full-page fallback of those URLs does, and the tests use direct GETs.
- **Layout (approved mockup A):** a left `col-lg-3` card headed "This lot" with the tree, content in `col-lg-9`. Demo
  template on top of `project/crud_views.html` for the lot-scoped views; includes upstream's `navigation.css` and
  `tree.js` only on those pages. Narrow screens: the tree card stacks above the content behind a "This lot" toggle;
  without JavaScript it stays expanded. Initial open state is upstream's, decided by the maintainer: root level and the
  path to the current page open, other branches closed (`_render.py:32`). So on lot detail "Cupping sessions" and
  "Roast batches" start closed, unlike the mockup; no JavaScript or override to change that. Upstream is asked for an
  open-state option (finding (g)).

### 6. Docs and trackers

- `docs/theme_internals.md` (and the page that lists class keys, if any): the experimental keys, the conditional
  registration, the two menu templates, the tree CSS; a short "Using experimental navigation with Tabler" section
  (enable the app, pick the menu template, include the assets on tree pages).
- `dev/crud_views_upstream_status.md`: `## Update 2026-12-01` covering the link-access rework (nothing to change) and
  this adoption, with the browser pass.
- `dev/crud_views_upstream_findings_roastery.md`: new findings for (a) stock `navbar.html`'s own `<nav><ul>` does not
  fit a shell that already owns the navbar list; (b) the stable NavBar cannot attach to pages outside its owner's URL
  nesting and has no explicit-owner form, hence the second batch ViewSet; (c) the tree's 40px rows and
  `text-decoration-underline` section default vs. a compact admin sidebar; (d) current-item identity is per ViewSet,
  so two ViewSets on one model need the provider to pick the side; (e) no supported way to pass both an explicit owner
  and a current view outside its URL nesting (the tag and mixin reject it; only the direct `resolve` works); (f)
  `navigation.css` hard-codes the group underline outside the class keys; (g) no way to choose a tree's initial open
  state (e.g. open the owner's direct branches on the owner's page); plus one entry per CSS rule.
- `CLAUDE.md`: `acme_nav` and its library registration removed from the description; mention
  `crud_views_experimental`, `config/navigation.py` and the lot tree/NavBar.

### 7. Verification

- Example tests: menu visibility per alex/sam/kim equals today's set; active entries per the list in §2; lot NavBar
  tabs and active tab on lot, session, nested-batch pages, absent on flat batch pages; tree present on all
  lot-scoped pages and flat batch detail/update/delete, absent on flat list/create; flat-side batch links are flat,
  nested-side batch links nested; nested batch CRUD works (create takes the lot from the URL); "Sessions" button gone.
- Theme tests as in §1. All four suites with `-n auto`, `check --fail-level WARNING`, ruff, `uvx nox -s docs`.
- Browser pass (headless Chromium) on lot detail, session detail, nested batch detail, flat batch detail and the menu,
  as alex and kim, light and dark, 1280 and 375px, no sideways scroll (`scrollWidth === clientWidth`), tree toggles
  work; logged in the status update.

## Left to the builder

Exact Tabler classes and CSS numbers, the nested ViewSet's name, where the flat batch pages resolve the tree
(template tag vs. view context), module names, test file layout, how the menu templates handle icons inside dropdowns
(today: section icon on the toggle, none on dropdown items).
