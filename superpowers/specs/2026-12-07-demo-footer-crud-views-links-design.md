# Demo footer: links to django-crud-views (Tabler, CoreUI, AdminLTE)

Short design, 2026-12-07. The same document sits in all three theme repos; each repo implements its own part.

## Intent

Every page of each theme demo should point visitors to django-crud-views itself: its GitHub repository and its
Read the Docs documentation. The model is the bootstrap5 example's footer
(`django-crud-views/examples/bootstrap5/project/templates/project/footer.html`): a book icon with "Docs" and a GitHub
icon with "GitHub".

## Goals, non-goals

- Goal: two links in the footer of every page, in all three demos:
  - Docs (book icon): `https://django-crud-views.readthedocs.io/`
  - GitHub (GitHub icon): `https://github.com/jacob-consulting/django-crud-views`
  - Both open in a new tab (`target="_blank" rel="noopener"`), as in the bootstrap5 footer.
- Goal: each demo uses its own theme's icon set and footer styling, not Font Awesome.
- Non-goal (my call, since the question was left open): the version number and the "Live demo" link from the bootstrap5
  footer are left out. The live-demo link points at the bootstrap5 demo, not at the theme demos.
- Non-goal (my call): the existing footer content stays ("Tabler docs" / "Tabler 1.6.1", "Powered by CoreUI",
  "Demo data only"). The new links are added next to it.
- Anti-goal: demo-specific links in the shipped theme package. Projects that use `django_tabler` or `django_coreui`
  must not get these links.

## Approach (agreed)

The demo overrides a footer template. The package layout only gets a template hook for that override. Rejected:
editing the package layout directly, because every downstream project would then show django-crud-views links.

### Tabler (`django-crud-views-tabler`)

- Package: move the `<footer>` markup in `src/django_tabler/templates/django_tabler/layouts/app.html` unchanged into a
  new `src/django_tabler/templates/django_tabler/includes/footer.html`. The layout includes it. Rendered output for
  existing projects stays byte-for-byte the same.
- Demo: `example/templates/django_tabler/includes/footer.html` overrides it. It adds two `list-inline-item` links
  before "Tabler docs", using `{% icon "book" %}` and `{% icon "brand-github" %}` (both already vendored).

### CoreUI (`django-crud-views-coreui`)

- Package: same move. The footer goes from `src/django_coreui/templates/django_coreui/layouts/app.html` into
  `django_coreui/includes/footer.html`. Output is unchanged.
- Demo: `example/templates/django_coreui/includes/footer.html` adds the two links, using `{% icon "cil-book" %}` and a
  GitHub icon.
- GitHub icon: CoreUI's GitHub logo (`cib-github`) is in the brand set, which `scripts/vendor_icons.py` and
  `icons.py` don't support. They only take 512×512 free icons. My call: inline the `cib-github` SVG in the demo's
  footer template with a source and license comment, and leave the package's icon registry alone.

### AdminLTE (`django-crud-views-adminlte`)

- The footer comes from adminlte-django's `ADMINLTE["footer_left"]` / `["footer_right"]`. These are HTML strings,
  rendered through `adminlte_safe`.
- Demo only: in `example/config/settings.py`, append the two links to `footer_left`. They go in `footer_left`
  because `footer_right` is hidden below the `sm` breakpoint. "Demo data only" stays in `footer_right`. They use
  Bootstrap Icons (`bi bi-book`, `bi bi-github`), which the demo already loads. No package change.

## Verification

- Each repo's existing test suite passes.
- A test per demo renders a page and asserts that both URLs are present in the footer.
- Tabler/CoreUI: a test (or an existing layout test) confirms that the package footer without the demo override still
  renders the old content.
- A visual check of one page per demo, in light and dark mode.

## Delivery

One branch and one PR per theme repo (no direct pushes to `main`). This spec is committed on each branch.

## Left to the builder

The exact placement and spacing within each footer row, and the link text ("Docs" / "GitHub", as in bootstrap5).
