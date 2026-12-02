"""Experimental navigation (django-crud-views' crud_views_experimental app) under the Tabler theme: class keys and
the tree wrapper's CSS."""

import re
from pathlib import Path

import lxml.html
from crud_views.lib.button_classes import get_button_classes
from crud_views_experimental.navigation import Navigation, NavigationContext, NavNode
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory

import crud_views_tabler
from crud_views_tabler.buttons import TABLER_BUTTON_CLASSES, theme_button_classes

PREFIX = "experimental-navigation-"
KEYS = [key for key in TABLER_BUTTON_CLASSES if key.startswith(PREFIX)]
CSS = Path(crud_views_tabler.__file__).parent / "static" / "crud_views_tabler" / "crud_views_tabler.css"


def test_experimental_keys_only_with_the_app():
    # A run without the app is not feasible in-process (INSTALLED_APPS is fixed here), so this pure function is the
    # check; test_theme.py's subprocess test asserts crud_views.W362 is not raised, with the app and in every order.
    without = theme_button_classes(lambda app: False)
    assert not [key for key in without if key.startswith(PREFIX)]
    assert not [key for key in without if key.startswith("workflow:")]
    with_all = theme_button_classes(lambda app: True)
    assert len([key for key in with_all if key.startswith(PREFIX)]) == 18


def test_experimental_keys_are_registered():
    assert len(KEYS) == 18
    registered = get_button_classes()
    for key in KEYS:
        assert registered[key] == TABLER_BUTTON_CLASSES[key], key
    assert "cv-experimental-navigation-tree" in TABLER_BUTTON_CLASSES[PREFIX + "tree:wrapper"]
    assert "text-decoration-underline" not in TABLER_BUTTON_CLASSES[PREFIX + "tree:link-section"]


def test_tree_renders_with_tabler_classes():
    request = RequestFactory().get("/here/")
    request.user = AnonymousUser()
    request.resolver_match = None
    navigation = Navigation(
        template="crud_views_experimental/navigation/tree.html",
        items=[
            NavNode(id="here", label="Here", url="/here/"),
            NavNode(id="grp", label="Group", children=[NavNode(id="leaf", label="Leaf", url="/leaf/")]),
        ],
    )
    html = navigation.resolve(NavigationContext(request=request)).render()
    doc = lxml.html.fromstring(html)

    def classes(key):
        return set(TABLER_BUTTON_CLASSES[PREFIX + key].split())

    link = doc.cssselect('a[href="/here/"]')[0]
    assert classes("tree:link-active") <= set(link.get("class").split())
    assert link.get("aria-current") == "page"
    toggle = doc.cssselect("[data-cv-experimental-toggle]")[0]
    assert classes("tree:toggle") <= set(toggle.get("class").split())
    group = doc.cssselect("li > span.text-uppercase")[0]
    assert classes("tree:group") <= set(group.get("class").split())
    assert "cv-tabler-tree-row" in group.get("class").split()
    assert "cv-tabler-tree-row" in link.get("class").split()


def test_tree_css_does_not_repeat_upstream_dom_path():
    # Upstream #430 put the tree's visual defaults in :where(), so the theme's classes win without out-ranking
    # upstream's selectors (finding 42).
    css = CSS.read_text()
    for path in ("[data-cv-experimental-navigation", "li > span"):
        assert path not in css, path


def test_tree_keys_carry_theme_classes():
    def classes(key):
        return TABLER_BUTTON_CLASSES[PREFIX + key].split()

    assert "cv-tabler-tree" in classes("tree:wrapper")
    assert "cv-tabler-tree-item" in classes("tree:item")
    assert "cv-tabler-tree-row" in classes("tree:link")
    assert "cv-tabler-tree-row" in classes("tree:group")
    assert "cv-tabler-tree-toggle" in classes("tree:toggle")
    assert "cv-tabler-tree-list" in classes("tree:list")
    assert "text-decoration-underline" not in classes("tree:group")
    assert "text-decoration-underline" not in classes("tree:link")


def css_rule(css, selector):
    """The declarations of the rule whose selector is exactly ``selector``."""
    match = re.search(r"(?:^|\})\s*" + re.escape(selector) + r"\s*\{([^}]*)\}", css, re.M)
    assert match, selector
    return match.group(1)


def test_tree_css_restores_what_tabler_overrides_since_430():
    # Since #430 upstream's nested indent and small-text size are in :where(), so Tabler's .list-unstyled
    # (margin-inline-start: 0) and .small (.875em) beat them (finding 50).
    css = CSS.read_text()
    assert "margin-inline-start: 1rem" in css_rule(css, ".cv-tabler-tree-list .cv-tabler-tree-list")
    assert "font-size: 0.875rem" in css_rule(css, ".cv-tabler-tree :is(small, .small)")


def test_tree_css_styles_theme_classes():
    css = CSS.read_text()
    assert "font-size: 0.875rem" in css_rule(css, ".cv-tabler-tree")
    assert "grid-template-columns: 1.75rem minmax(0, 1fr)" in css_rule(css, ".cv-tabler-tree-item")
    assert "min-block-size: 2rem" in css_rule(css, ".cv-tabler-tree-row")


def test_tree_toggle_rule_outranks_tabler_buttons():
    # Tabler's .btn, .btn-icon and .btn-sm set the toggle's padding and min-width with one class each; two classes win
    # whatever the order of the two stylesheets.
    css = CSS.read_text()
    rule = css_rule(css, ".cv-tabler-tree .cv-tabler-tree-toggle")
    assert "min-inline-size: 1.75rem" in rule and "padding: 0" in rule


class TestMenuTemplates:
    def render(self, template):
        request = RequestFactory().get("/b/")
        request.user = AnonymousUser()
        request.resolver_match = None
        navigation = Navigation(
            template="crud_views_experimental/navigation/tree.html",
            items=[
                NavNode(id="home", label="Home", url="/", icon="tabler:home"),
                NavNode(
                    id="s",
                    label="Sales",
                    icon="tabler:building-store",
                    children=[NavNode(id="a", label="A", url="/a/"), NavNode(id="b", label="B", url="/b/")],
                ),
                NavNode(id="one", label="Dev", children=[NavNode(id="t", label="Theming", url="/t/")]),
            ],
        )
        result = navigation.resolve(NavigationContext(request=request))
        return result.render(template=f"crud_views_tabler/navigation/{template}")

    def test_horizontal_folds_groups_into_dropdowns(self):
        html = self.render("menu_horizontal.html")
        assert html.strip().startswith("<li")
        assert "<nav" not in html and "<ul" not in html
        assert re.search(
            r'<li class="nav-item dropdown active">\s*<a class="nav-link dropdown-toggle"[\s\S]*?Sales', html
        )
        assert '<a class="dropdown-item active" href="/b/" aria-current="page">' in html
        assert re.search(r'<a class="dropdown-item" href="/a/">\s*A\s*</a>', html)
        assert '<a class="nav-link" href="/t/">' in html
        assert "nav-section" not in html

    def test_vertical_renders_section_headings(self):
        html = self.render("menu_vertical.html")
        assert re.search(r'class="nav-item nav-section mt-2"[\s\S]*?Sales', html)
        assert re.search(r'class="nav-item nav-section mt-2"><div[^>]*text-secondary">Dev<', html)
        assert "dropdown-toggle" not in html
        assert re.search(r'<li class="nav-item active">\s*<a class="nav-link" href="/b/" aria-current="page">', html)

    def test_icons_render_as_tabler_svg(self):
        html = self.render("menu_horizontal.html")
        assert re.search(r'<a class="nav-link" href="/">\s*<span class="nav-link-icon"><svg', html)

    def test_active_group_toggle_has_hidden_current_section_label(self):
        html = self.render("menu_horizontal.html")
        hidden = get_button_classes()["context:hidden-label"]
        assert re.search(rf'Sales</span><span class="{re.escape(hidden)}"> Current section</span>\s*</a>', html)


def test_tree_css_tells_the_current_item_by_aria_current():
    css = CSS.read_text()
    assert "a.cv-tabler-tree-row:not([aria-current])" in css and "a.cv-tabler-tree-row[aria-current] {" in css
    assert "a.text-primary" not in css and "a:not(.text-primary)" not in css
