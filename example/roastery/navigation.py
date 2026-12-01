"""The lot tree: one green lot with its cupping sessions and roast batches, beside every lot-scoped page.

Declared on django-crud-views' experimental navigation with the lot as owner (``viewset="lot"``), so on the lot's own
pages and on every page nested under it ``CrudViewNavigationMixin`` supplies the lot as ``context.root``. The flat
batch pages (``/batch/<pk>/``) are outside the lot's URL nesting: their views pass the batch's lot as an explicit
root (``FlatLotTreeMixin`` in ``views.py``).

Roast batches have two ViewSets on one model, and the current entry is matched per ViewSet, so the provider picks
the side from the current view: on a flat ``batch`` page the batches link to flat pages, under a plain group (there is
no flat per-lot list); everywhere else they link to the nested ``lotbatch`` pages under the lot's batch list. Batch
links never cross sides.
"""

from crud_views_experimental.navigation import Navigation, NavigationContext, NavNode
from django.utils.translation import gettext_lazy as _

from .models import mean


def _text(value) -> str | None:
    """Node metadata must be JSON: decimals travel as strings."""
    return None if value is None else str(value)


def lot_nodes(context: NavigationContext) -> list[NavNode]:
    from .views import cv_batch

    lot = context.root
    flat = getattr(context.view, "cv_viewset", None) is cv_batch
    sessions = list(lot.sessions.prefetch_related("scores").order_by("-held_on", "-pk"))
    batches = list(lot.batches.order_by("-roasted_on", "-pk"))
    # the lot's average from the prefetched sessions; GreenLot.average_score would query every session's scores again
    average = mean(score.total for session in sessions for score in session.scores.all())

    # icon="" keeps the ViewSet's header icon off the child rows (the mockup shows icons on the branches only)
    session_nodes = [
        NavNode(
            id=f"session:{s.pk}",
            viewset="cupping",
            key="detail",
            obj=s,
            known_ancestors=(lot,),
            label=f"{s.held_on:%d %b %Y}",
            icon="",
            average=_text(s.average),
        )
        for s in sessions
    ]

    def batch_node(b):
        return NavNode(
            id=f"batch:{b.pk}",
            viewset="batch" if flat else "lotbatch",
            key="detail",
            obj=b,
            known_ancestors=() if flat else (lot,),
            label=f"#{b.pk} · {b.roasted_on:%d %b}",
            icon="",
            profile=b.get_profile_display(),
            loss=_text(b.weight_loss_pct),
        )

    if flat:
        batches_node = NavNode(
            id="batches", label=_("Roast batches"), icon="batch", children=[batch_node(b) for b in batches]
        )
    else:
        batches_node = NavNode(
            id="batches",
            viewset="lotbatch",
            key="list",
            known_ancestors=(lot,),
            label=_("Roast batches"),
            count=len(batches),
            children=[batch_node(b) for b in batches],
        )
    return [
        NavNode(id=f"lot:{lot.pk}", viewset="lot", key="detail", obj=lot, average=_text(average)),
        NavNode(
            id="sessions",
            viewset="cupping",
            key="list",
            known_ancestors=(lot,),
            label=_("Cupping sessions"),
            count=len(sessions),
            children=session_nodes,
        ),
        batches_node,
    ]


lot_tree = Navigation(
    viewset="lot",
    label=_("This lot"),
    template="crud_views_experimental/navigation/tree.html",
    node_content_template="roastery/lot_tree_node.html",
    items=lot_nodes,
)
