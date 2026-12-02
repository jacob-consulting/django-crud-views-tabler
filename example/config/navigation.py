"""The Acme main menu, declared once on django-crud-views' experimental navigation.

``django_tabler/includes/nav_menu.html`` resolves it per include and renders it as section headings in the sidebar
and as one dropdown per section in the top bar, where fourteen links side by side do not fit. A ViewSet entry with no
``icon`` shows its ViewSet's header icon; the link is checked with the user's permissions, so the menu needs none of
its own except for the plain ``users`` URL.
"""

from crud_views_experimental.navigation import Navigation, NavNode


def _list(id, viewset, label, **extra):
    return NavNode(id=id, viewset=viewset, key="list", label=label, **extra)


main = Navigation(
    items=[
        NavNode(id="dashboard", label="Dashboard", url_name="dashboard:index", icon="tabler:dashboard"),
        NavNode(
            id="sales",
            label="Sales",
            icon="sales",
            children=[
                _list("customer", "customer", "Customers"),
                _list("orders", "orders", "Orders"),
                _list("subscriptions", "subscriptions", "Subscriptions"),
            ],
        ),
        NavNode(
            id="catalog",
            label="Catalog",
            icon="catalog",
            children=[_list("product", "product", "Products"), _list("category", "category", "Categories")],
        ),
        NavNode(
            id="roastery",
            label="Roastery",
            icon="roastery",
            children=[
                _list("lot", "lot", "Green lots"),
                _list("batch", "batch", "Roast batches"),
                _list("shipment", "shipment", "Shipments"),
            ],
        ),
        NavNode(
            id="developer",
            label="Developer",
            icon="tabler:code",
            children=[
                _list("showcaseitem", "showcaseitem", "Form showcase", icon="tabler:layout-grid"),
                NavNode(id="theming", label="How this is themed", url_name="theming", icon="tabler:palette"),
            ],
        ),
        NavNode(
            id="users",
            label="Users",
            icon="tabler:users",
            children=[
                NavNode(
                    id="user-list",
                    label="Users",
                    url_name="dashboard:users",
                    permission="auth.view_user",
                    icon="tabler:users",
                )
            ],
        ),
    ]
)
