"""Experimental navigation (django-crud-views' crud_views_experimental app) under the Tabler theme: class keys and
the tree wrapper's CSS."""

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


def test_tree_css_overrides_upstream_group_underline():
    css = CSS.read_text()
    start = css.index('[data-cv-experimental-navigation="tree"] li > span')
    rule = css[start : css.index("}", start)]
    assert "text-decoration: none" in rule
