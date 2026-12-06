"""Theme diagnostics follow core's public icon parsing and renderer lookup."""

import pytest
from django.test import override_settings

from crud_views_tabler.checks import check_tabler_icons


@pytest.mark.parametrize(
    ("value", "warns"),
    [
        (None, False),
        ("", False),
        ("   ", False),
        (5, False),
        ("raw-icon-class", False),
        ("far:eye", False),
        ("unknown:missing", False),
        ("tabler:user", False),
        (" tabler:user ", False),
        ("tabler:does-not-exist", True),
        (" tabler:does-not-exist ", True),
        ("tabler:", True),
        ("tabler:missing:part", True),
    ],
)
def test_icon_value_diagnostics(value, warns):
    with override_settings(CRUD_VIEWS_ICONS={"probe": value}):
        messages = check_tabler_icons()
    assert len(messages) == int(warns)
    if warns:
        assert messages[0].id == "crud_views_tabler.W001"
        assert f"Icon 'probe' = {value!r}:" in messages[0].msg


def test_semantic_value_uses_public_resolution():
    with override_settings(CRUD_VIEWS_ICONS={"probe": "target", "target": "tabler:does-not-exist"}):
        messages = check_tabler_icons()
    assert len(messages) == 2
    assert any("Icon 'probe' = 'target':" in message.msg for message in messages)
