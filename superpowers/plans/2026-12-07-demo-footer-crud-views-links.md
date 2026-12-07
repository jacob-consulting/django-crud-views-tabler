# Demo footer: django-crud-views links — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every page of the Tabler, CoreUI and AdminLTE demos shows a "Docs" link (book icon) and a "GitHub" link
(GitHub icon) to django-crud-views in its footer.

**Architecture:** Tabler and CoreUI: move the layout's `<footer>` into an overridable include in the package, with
output unchanged, and override that include in the demo. AdminLTE: change only the demo's `ADMINLTE` footer setting.
There are three independent repos, so each task is its own branch and PR.

**Tech Stack:** Django templates, pytest + pytest-django (`-n auto`), uv.

**Spec:** `superpowers/specs/2026-12-07-demo-footer-crud-views-links-design.md` (the same file in all three repos).

## Global Constraints

- Docs URL, exact: `https://django-crud-views.readthedocs.io/`. Link text: `Docs`, book icon.
- GitHub URL, exact: `https://github.com/jacob-consulting/django-crud-views`. Link text: `GitHub`, GitHub icon.
- Both links: `target="_blank" rel="noopener"`, icons `aria-hidden="true"` (as in the bootstrap5 example footer).
- No version number and no "Live demo" link.
- The existing footer content stays.
- No django-crud-views links in the shipped packages (`src/`). Only the demo (`example/`) shows them.
- Each repo: branch `feat/demo-footer-crud-views-links` from an up-to-date `main`, one PR. No direct push to `main`.
  Push with `git push https://github.com/jacob-consulting/<repo>.git <branch>` (SSH fails in this VM).
- Commit the spec and this plan on each branch. Commit messages end with
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. PR bodies end with
  `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- Line length 120, double quotes (ruff), in each repo.

## Review Focus

1. A project that uses the package without overriding the footer: the rendered footer must stay as it is today
   ("Tabler docs" / "Tabler 1.6.1", "Powered by CoreUI {version}"). Pinned in Tasks 1 and 2, step 1.
2. Narrow screens: AdminLTE's `footer_right` is `d-none d-sm-inline`, so links there disappear on phones. Put the
   links in `footer_left` instead, which always shows. This settles a detail the spec left open; tell Alex in the PR.
   Pinned in Task 3, step 1.
3. Dark mode: the links must stay readable. Use the theme's muted link class (`link-secondary`). Check visually in
   each task's final step.
4. The demo's sign-in page has no app footer in any theme. That is expected: "every page" means every page that uses
   the app layout. Don't add a footer to the login page.
5. CoreUI's inline GitHub SVG must scale with the text and use `currentColor` like the `{% icon %}` output, or it will
   render huge or black in dark mode. Pinned in Task 2, step 1 (it asserts `fill` / `currentcolor`) and checked
   visually.

---

### Task 1: Tabler (`~/projects/alex/django-crud-views-tabler`)

**Files:**
- Create: `src/django_tabler/templates/django_tabler/includes/footer.html` (the `<footer>…</footer>` block moved
  verbatim from the layout)
- Modify: `src/django_tabler/templates/django_tabler/layouts/app.html:34-50`: replace the footer with
  `{% include "django_tabler/includes/footer.html" %}`
- Create: `example/templates/django_tabler/includes/footer.html` (demo override)
- Modify: `docs/branding.md` (add a table row), `CHANGELOG.md` (one line under 0.1.0 unreleased)
- Test: `tests/django_tabler/test_django_tabler.py`, `example/dashboard/tests.py`

**Interfaces:**
- Produces: the overridable template `django_tabler/includes/footer.html`. It has no context requirements beyond what
  the layout already provides.

- [ ] **Step 1: Write the failing package tests** in `tests/django_tabler/test_django_tabler.py`, class
  `PackageTests` (`INCLUDES` is already defined there):

```python
def test_layout_footer_is_an_overridable_include(self):
    layout = (INCLUDES.parent / "layouts" / "app.html").read_text()
    self.assertIn('{% include "django_tabler/includes/footer.html" %}', layout)
    self.assertNotIn("<footer", layout)

def test_default_footer_is_unchanged(self):
    footer = (INCLUDES / "footer.html").read_text()
    self.assertIn('<footer class="footer footer-transparent d-print-none">', footer)
    self.assertIn(">Tabler docs</a>", footer)
    self.assertIn("Tabler 1.6.1", footer)
    self.assertNotIn("django-crud-views", footer)
```

- [ ] **Step 2: Write the failing demo test** in `example/dashboard/tests.py`, class `DashboardTests` (it has a
  logged-in `self.client` from `setUp`):

```python
def test_footer_links_to_django_crud_views(self):
    html = self.client.get(reverse("dashboard:index")).content.decode()
    footer = re.search(r"<footer.*?</footer>", html, re.S).group(0)
    for url in ("https://django-crud-views.readthedocs.io/", "https://github.com/jacob-consulting/django-crud-views"):
        self.assertRegex(footer, rf'<a href="{re.escape(url)}"[^>]*target="_blank" rel="noopener"')
    self.assertIn(">Tabler docs</a>", footer)  # existing content stays
    self.assertIn("<svg", footer)  # icons rendered by {% icon %}
```

- [ ] **Step 3: Run the tests and check that they fail.**
  Run: `uv run pytest tests/django_tabler --ds tests.django_tabler.settings -n auto -k footer`
  and `cd example && uv run pytest dashboard/tests.py -n auto -k footer`.
  Expected: three failures (the include and footer file are missing, and the demo has no links).

- [ ] **Step 4: Move the footer into `includes/footer.html` and include it from the layout.** Copy the markup
  verbatim, keeping its indentation relative to the include. Add a one-line `{# … #}` comment on top saying projects
  override this file to change the footer.

- [ ] **Step 5: Create the demo override** `example/templates/django_tabler/includes/footer.html`. Use the package
  footer with two `<li class="list-inline-item">` entries placed before "Tabler docs" in the first `<ul>`:
  `{% icon "book" %}Docs` and `{% icon "brand-github" %}GitHub`, as `<a class="link-secondary" …>` with the global
  URLs and attributes. Start the file with `{% load tabler %}` (the same as `example/templates/project/theming.html`).

- [ ] **Step 6: Document and log the change.** In `docs/branding.md`, add a table row:
  `` | `django_tabler/includes/footer.html` | Tabler docs link, copyright, Tabler version | The page footer | ``.
  In `CHANGELOG.md` under 0.1.0, add: `` - `django_tabler`: the page footer is an overridable include,
  `django_tabler/includes/footer.html`. The demo's footer links to the django-crud-views docs and GitHub. ``

- [ ] **Step 7: Run both suites in full.**
  Run: `uv run pytest tests/django_tabler --ds tests.django_tabler.settings -n auto`, then
  `uv run pytest tests/crud_views_tabler --ds tests.crud_views_tabler.settings -n auto`, then
  `cd example && uv run pytest -n auto && uv run python manage.py check --fail-level WARNING`.
  Expected: all pass, check clean.

- [ ] **Step 8: Check visually.** Run `cd example && uv run python manage.py runserver`, log in, and look at the
  dashboard and one crud_views list page in light and dark mode, both wide and phone-width. Both links should be
  visible and muted, with their icons aligned.

- [ ] **Step 9: Commit, push, open the PR.**

```bash
git add src/django_tabler/templates example/templates example/dashboard/tests.py tests/django_tabler docs/branding.md CHANGELOG.md superpowers/specs/2026-12-07-demo-footer-crud-views-links-design.md superpowers/plans/2026-12-07-demo-footer-crud-views-links.md
git commit -m "feat(demo): link footer to django-crud-views docs and GitHub"
```

---

### Task 2: CoreUI (`~/projects/alex/django-crud-views-coreui`)

**Files:**
- Create: `src/django_coreui/templates/django_coreui/includes/footer.html` (the `<footer>…</footer>` block from
  `layouts/app.html:38-41`, moved verbatim, including its `{% coreui_version %}` tag and the `{% load %}` it needs)
- Modify: `src/django_coreui/templates/django_coreui/layouts/app.html:38-41`: replace the footer with
  `{% include "django_coreui/includes/footer.html" %}`
- Create: `example/templates/django_coreui/includes/footer.html` (demo override)
- Modify: `docs/branding.md` (add a table row), `CHANGELOG.md` (one line)
- Test: `tests/django_coreui/test_django_coreui.py`, `example/dashboard/tests.py`

**Interfaces:**
- Produces: the overridable template `django_coreui/includes/footer.html`.

- [ ] **Step 1: Write the failing tests.** Package tests, next to `test_footer_version_comes_from_assets` (keep that
  test passing; it uses `render_page()` and `TEMPLATES`):

```python
def test_layout_footer_is_an_overridable_include(self):
    layout = (TEMPLATES / "django_coreui" / "layouts" / "app.html").read_text()
    self.assertIn('{% include "django_coreui/includes/footer.html" %}', layout)
    self.assertNotIn("<footer", layout)

def test_default_footer_has_no_crud_views_links(self):
    self.assertNotIn("django-crud-views", (TEMPLATES / "django_coreui" / "includes" / "footer.html").read_text())
```

  Demo test in `example/dashboard/tests.py`, `DashboardTests`. It has the same body as Task 1, step 2, but replaces
  the "Tabler docs" assertion with `self.assertIn(">CoreUI</a>", footer)`, and adds:

```python
    self.assertRegex(footer, r'<svg[^>]*class="[^"]*cib-github')  # the inlined brand icon is there
    self.assertIn("currentcolor", footer.lower())  # icons follow the text colour (dark mode)
```

- [ ] **Step 2: Run the tests and check that they fail.** Run the same commands as Task 1, step 3, with
  `tests/django_coreui --ds tests.django_coreui.settings`. Expected: three failures.

- [ ] **Step 3: Move the footer into `includes/footer.html` and include it from the layout** (as in Task 1, step 4).

- [ ] **Step 4: Create the demo override** `example/templates/django_coreui/includes/footer.html`. Copy the package
  footer and put the two links into its `ms-auto` div, before "Powered by", separated by `&middot;`:
  `{% icon "cil-book" "me-1" %}Docs` and the GitHub icon followed by `GitHub`. Add `{% load coreui %}`.
  For the GitHub icon, fetch
  `https://cdn.jsdelivr.net/npm/@coreui/icons@3.1.0/dist/esm/brand/cib-github.js`. It holds a `[viewBox, markup]`
  pair, and brand icons may not be 512×512. Inline it as
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="<from the file>" class="icon me-1 cib-github" aria-hidden="true">…</svg>`.
  Match the attributes and classes that `{% icon "cil-book" %}` renders (inspect `django_coreui.icons.svg`) so both
  icons have the same size. Above it, add a `{# … #}` comment naming the source URL and the license. Read
  `https://cdn.jsdelivr.net/npm/@coreui/icons@3.1.0/LICENSE` and use what it says for brand icons. If brand icons are
  not under a free license that allows this, stop and ask Alex.

- [ ] **Step 5: Document and log the change.** As in Task 1, step 6, with `django_coreui/includes/footer.html` and the
  default "copyright, Powered by CoreUI and its version".

- [ ] **Step 6: Run both suites in full.** Run the same commands as Task 1, step 7, with `tests/django_coreui` /
  `tests/crud_views_coreui` and their settings. Expected: all pass, check clean.

- [ ] **Step 7: Check visually** (as in Task 1, step 8): the GitHub icon has the same size as the book icon and turns
  light in dark mode.

- [ ] **Step 8: Commit, push, open the PR.** Use the same message and the matching paths.

---

### Task 3: AdminLTE (`~/projects/alex/adminlte/django-crud-views-adminlte`)

**Files:**
- Modify: `example/config/settings.py:211`, `ADMINLTE["footer_left"]`
- Test: `example/dashboard/tests.py`
- Modify: `CHANGELOG.md` (one line, demo)

**Interfaces:** none. The package is unchanged.

- [ ] **Step 1: Write the failing demo test** in `example/dashboard/tests.py`, `DashboardTests`. Use the same body as
  Task 1, step 2, with these assertions instead of the Tabler and SVG ones:

```python
    self.assertIn("Demo data only", footer)  # footer_right stays
    self.assertIn('<i class="bi bi-book" aria-hidden="true"></i>', footer)
    self.assertIn('<i class="bi bi-github" aria-hidden="true"></i>', footer)
    # The links are in footer_left: footer_right is hidden below the sm breakpoint.
    right = re.search(r'<div class="float-end d-none d-sm-inline">.*?</div>', footer, re.S).group(0)
    self.assertNotIn("readthedocs", right)
```

- [ ] **Step 2: Run the test and check that it fails.**
  Run: `cd example && uv run pytest dashboard/tests.py -n auto -k footer`. Expected: FAIL.

- [ ] **Step 3: Change `footer_left`** to the existing text followed by ` &middot; ` and the two links, written as
  `<a href="…" class="link-secondary text-decoration-none" target="_blank" rel="noopener"><i class="bi bi-book" aria-hidden="true"></i> Docs</a>`
  and the matching GitHub link, separated by ` &middot; `. Build the string with implicit concatenation across lines
  to stay within 120 characters. Keep the `# tracker A3` context comment accurate.

- [ ] **Step 4: Log the change** in `CHANGELOG.md`: `- Demo: the footer links to the django-crud-views docs and
  GitHub.`

- [ ] **Step 5: Run the full suites.** Run `uv run pytest tests/crud_views_adminlte --ds
  tests.crud_views_adminlte.settings -n auto`, then `cd example && uv run pytest -n auto && uv run python manage.py
  check --fail-level WARNING`, then `uv run ruff check example/config/settings.py && uv run ruff format --check
  example/config/settings.py`. Expected: all pass.

- [ ] **Step 6: Check visually** (as in Task 1, step 8), including phone width, where the links must still show.

- [ ] **Step 7: Commit, push, open the PR.** Use the same message, and mention in the PR body that the links went into
  `footer_left` rather than `footer_right` so they stay visible on phones.
