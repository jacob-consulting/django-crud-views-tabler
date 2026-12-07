import re
from io import StringIO
from pathlib import Path
from unittest import mock
from urllib.parse import urlencode

from django.apps import apps
from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.models import Permission
from django.contrib.staticfiles import finders
from django.core.management import call_command
from django.template.loader import render_to_string
from django.test import SimpleTestCase, TestCase
from django.urls import get_resolver, reverse
from django.utils import timezone
from django_fsm import FSMFieldMixin

import crud_views_tabler
import django_tabler

User = get_user_model()


class AuthTests(TestCase):
    def test_pages_require_login(self):
        for name in ("dashboard:index", "dashboard:users"):
            response = self.client.get(reverse(name))
            self.assertRedirects(response, f"{reverse('login')}?next={reverse(name)}")

    def test_login_page_renders(self):
        response = self.client.get(reverse("login"))
        self.assertContains(response, "Login to your account")

    def test_wrong_password_shows_error(self):
        User.objects.create_user("ann", password="s3cret-pass")
        response = self.client.post(reverse("login"), {"username": "ann", "password": "nope"})
        self.assertContains(response, "alert-danger")

    def test_login_and_logout(self):
        User.objects.create_user("ann", password="s3cret-pass")
        response = self.client.post(reverse("login"), {"username": "ann", "password": "s3cret-pass"})
        self.assertRedirects(response, reverse("dashboard:index"))
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("login"))
        self.assertEqual(self.client.get(reverse("dashboard:index")).status_code, 302)


class DashboardTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ann", first_name="Ann", last_name="Lee", password="s3cret-pass")
        self.client.force_login(self.user)

    def test_members_do_not_see_users_link(self):
        response = self.client.get(reverse("dashboard:index"))
        self.assertNotContains(response, reverse("dashboard:users"))

    def test_footer_links_to_django_crud_views(self):
        html = self.client.get(reverse("dashboard:index")).content.decode()
        footer = re.search(r"<footer.*?</footer>", html, re.S).group(0)
        for url in (
            "https://django-crud-views.readthedocs.io/",
            "https://github.com/jacob-consulting/django-crud-views",
        ):
            self.assertRegex(footer, rf'<a href="{re.escape(url)}"[^>]*target="_blank" rel="noopener"')
        self.assertIn(">Tabler docs</a>", footer)  # existing content stays
        self.assertIn("<svg", footer)  # icons rendered by {% icon %}


class DemoAccountTests(TestCase):
    def test_seed_creates_demo_accounts(self):
        call_command("seed_demo", stdout=StringIO())
        for name in ("alex", "sam", "kim"):
            self.assertTrue(User.objects.filter(username=name).exists())
        self.assertIsNotNone(authenticate(username="sam", password="demo"))
        self.assertTrue(User.objects.get(username="sam").groups.filter(name="Account managers").exists())

    def test_seed_demo_refuses_when_accounts_exist(self):
        call_command("seed_demo", stdout=StringIO())
        out = StringIO()
        call_command("seed_demo", stdout=out)
        self.assertEqual(out.getvalue().strip(), "Demo data already present; use --reset to rebuild.")
        self.assertEqual(User.objects.filter(username__in=("alex", "sam", "kim")).count(), 3)

    def test_login_page_lists_demo_accounts(self):
        html = self.client.get("/accounts/login/").content.decode()
        for name in ("Alex", "Sam", "Kim"):
            self.assertIn(name, html)
        self.assertIn('data-demo-user="sam"', html)

    def test_crud_views_extends_project_template(self):
        self.assertEqual(settings.CRUD_VIEWS_EXTENDS, "project/crud_views.html")


class DashboardIconTests(TestCase):
    def test_dashboard_icons_still_render(self):
        self.client.force_login(User.objects.create_user("ann"))
        html = self.client.get(reverse("dashboard:index")).content.decode()
        self.assertIn("<svg", html)
        self.assertNotIn("<i class=", html)


class UserListTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser("root", "root@example.com", "s3cret-pass")
        self.client.force_login(self.admin)

    def test_members_are_forbidden(self):
        self.client.force_login(User.objects.create_user("ann"))
        self.assertEqual(self.client.get(reverse("dashboard:users")).status_code, 403)

    def test_view_permission_is_enough_to_list(self):
        viewer = User.objects.create_user("viewer")
        viewer.user_permissions.add(Permission.objects.get(codename="view_user"))
        self.client.force_login(viewer)
        response = self.client.get(reverse("dashboard:users"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'id="modal-user"')

    def test_search(self):
        User.objects.create_user("ann", email="ann@example.com")
        User.objects.create_user("bob", email="bob@example.com")
        response = self.client.get(reverse("dashboard:users"), {"q": "ann@"})
        self.assertEqual([u.username for u in response.context["page"]], ["ann"])

    def test_create_user(self):
        response = self.client.post(
            reverse("dashboard:user_create"),
            {
                "username": "carol",
                "email": "carol@example.com",
                "password1": "a-Long-pass-123",
                "password2": "a-Long-pass-123",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("dashboard:users"))
        self.assertContains(response, "was created")
        self.assertTrue(User.objects.get(username="carol").check_password("a-Long-pass-123"))

    def test_invalid_create_reopens_form_with_errors(self):
        response = self.client.post(
            reverse("dashboard:user_create"),
            {
                "username": "root",
                "password1": "x",
                "password2": "y",
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "data-show-on-load", status_code=400)
        self.assertContains(response, "is-invalid", status_code=400)

    def test_create_requires_add_permission(self):
        viewer = User.objects.create_user("viewer")
        viewer.user_permissions.add(Permission.objects.get(codename="view_user"))
        self.client.force_login(viewer)
        response = self.client.post(reverse("dashboard:user_create"), {"username": "x"})
        self.assertEqual(response.status_code, 403)


class LayoutSwitchTests(TestCase):
    def setUp(self):
        self.client.force_login(User.objects.create_user("switcher"))
        self.html = self.client.get(reverse("dashboard:index")).content.decode()

    def test_page_renders_both_navigations(self):
        self.assertEqual(self.html.count('<header class="navbar navbar-expand-md'), 1)
        self.assertEqual(self.html.count('<aside class="navbar navbar-vertical navbar-expand-lg'), 1)

    def test_sidebar_comes_before_the_page_wrapper_inside_page(self):
        # Tabler's CSS shows or hides each navigation through `.page > .navbar`.
        self.assertRegex(self.html, r"<div class=\"page\">\s*<aside class=\"navbar navbar-vertical")

    def test_each_navigation_has_its_own_menu_target(self):
        self.assertIn('data-bs-target="#navbar-menu"', self.html)
        self.assertIn('id="navbar-menu"', self.html)
        self.assertIn('data-bs-target="#sidebar-menu"', self.html)
        self.assertIn('id="sidebar-menu"', self.html)

    def test_no_id_is_used_twice(self):
        ids = re.findall(r"\sid=\"([^\"]+)\"", self.html)
        self.assertEqual(sorted(ids), sorted(set(ids)))

    def test_each_navigation_has_a_layout_switch(self):
        self.assertEqual(self.html.count('aria-label="Layout settings"'), 2)

    def test_sidebar_tools_are_in_the_footer_outside_the_collapse(self):
        # Tabler restyles every dropdown inside a folded .navbar-collapse as a small flyout,
        # which collapses the layout panel and traps the user in the folded sidebar.
        sidebar = self.html[self.html.index("<aside") : self.html.index("</aside>")]
        footer = sidebar[sidebar.index('class="navbar-footer"') : sidebar.index('id="sidebar-menu"')]
        for label in ("Layout settings", "Enable dark mode", "Open user menu"):
            with self.subTest(label=label):
                self.assertIn(f'aria-label="{label}"', footer)

    def test_sidebar_tools_share_one_row_on_a_phone(self):
        # Below the sidebar's lg breakpoint the footer sits in the top bar.
        self.assertRegex(self.html, r'class="navbar-footer">\s*<ul class="navbar-nav flex-row flex-lg-column">')

    def test_sidebar_switch_menu_is_anchored_to_its_start(self):
        # Tabler anchors a footer dropup to its end on a phone, which runs off the left edge.
        sidebar = self.html[self.html.index("<aside") : self.html.index("</aside>")]
        self.assertRegex(
            sidebar, r'aria-label="Layout settings"[\s\S]*?<div class="dropdown-menu start-0 end-auto p-3"'
        )

    def test_switch_offers_every_option_with_its_tabler_settings(self):
        for label, layout_settings in (
            ("Top", '{"navbar-position":"horizontal","sidebar":"default"}'),
            ("Side", '{"navbar-position":"vertical","sidebar":"default"}'),
            ("Folded", '{"navbar-position":"vertical","sidebar":"folded"}'),
            ("Fluid", '{"layout":"fluid"}'),
            ("Boxed", '{"layout":"boxed"}'),
            ("Dark", '{"navbar-theme":"dark"}'),
            ("Floating", '{"navbar-style":"floating"}'),
        ):
            with self.subTest(label=label):
                self.assertRegex(self.html, rf"data-layout-settings='{re.escape(layout_settings)}'[^>]*>\s*{label}\s*<")

    def test_sidebar_switch_opens_upwards(self):
        # It sits at the bottom of the sidebar: opening sideways runs off the window.
        sidebar = self.html[self.html.index("<aside") : self.html.index("</aside>")]
        self.assertRegex(sidebar, r'<li class="nav-item dropup">\s*<button[^>]*aria-label="Layout settings"')

    def test_stylesheet_is_loaded_and_exists(self):
        self.assertIn('href="/static/django_tabler/django_tabler.css"', self.html)
        self.assertIsNotNone(finders.find("django_tabler/django_tabler.css"))

    def test_switch_script_is_loaded_and_exists(self):
        self.assertIn('src="/static/django_tabler/layout-switch.js"', self.html)
        self.assertIsNotNone(finders.find("django_tabler/layout-switch.js"))

    def test_server_sets_only_the_demo_default_layout(self):
        # The demo's default (layout_defaults.html): the dark sidebar of the approved mockup. These are server
        # values; what the user picks lands in localStorage and wins over them.
        self.assertIn(
            '<html lang="en" data-bs-navbar-position="vertical" data-bs-navbar-theme="dark" '
            'data-tabler-layout-defaults="{&quot;navbar-position&quot;: &quot;vertical&quot;, '
            '&quot;navbar-theme&quot;: &quot;dark&quot;}">',
            self.html,
        )


class LayoutBoundaryTests(SimpleTestCase):
    def test_example_overrides_the_site_name(self):
        self.assertEqual(render_to_string("django_tabler/includes/site_name.html"), "Acme Roasters")

    def test_boundary_scan_covers_only_the_two_packages(self):
        # Under nox the packages live in site-packages: the scan must not walk every installed distribution.
        roots = {Path(django_tabler.__file__).parent, Path(crud_views_tabler.__file__).parent}
        files = list(_package_sources())
        self.assertTrue(files)
        self.assertTrue(all(any(path.is_relative_to(root) for root in roots) for path in files))

    def test_src_does_not_import_the_example(self):
        pattern = re.compile(
            r"^\s*(from|import)\s+(catalog|customers|dashboard|config|sales|roastery|shipping|showcase)\b", re.MULTILINE
        )
        for path in _package_sources():
            with self.subTest(path=path):
                self.assertIsNone(pattern.search(path.read_text()))


def _counts():
    """Row counts of every demo model, by label."""
    from django.apps import apps

    labels = ("catalog", "sales", "roastery")
    models = [m for label in labels for m in apps.get_app_config(label).get_models()]
    counts = {m._meta.label: m._base_manager.count() for m in models}
    counts["auth.User"] = User.objects.count()
    return counts


class SeedWorldTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", stdout=StringIO())

    def test_seed_refuses_on_populated_db(self):
        before = _counts()
        out = StringIO()
        call_command("seed_demo", stdout=out)
        self.assertEqual(out.getvalue().strip(), "Demo data already present; use --reset to rebuild.")
        self.assertEqual(_counts(), before)

    def test_seed_reset_is_deterministic(self):
        from sales.models import Customer

        User.objects.create_superuser("admin", "a@example.com", "admin")
        call_command("seed_demo", "--reset", stdout=StringIO())
        first = (_counts(), Customer.objects.order_by("pk").first().name)
        call_command("seed_demo", "--reset", stdout=StringIO())
        self.assertEqual((_counts(), Customer.objects.order_by("pk").first().name), first)
        self.assertTrue(User.objects.filter(username="admin").exists())  # reset never touches other users
        self.assertEqual(User.objects.count(), 4)

    def test_seed_world_shape(self):

        from catalog.models import Beans, Equipment, Product, Subscription
        from django.db.models import Count
        from guardian.shortcuts import get_objects_for_user
        from roastery.models import GreenLot
        from sales.models import Customer, CustomerSubscription, Order, OrderState

        self.assertGreaterEqual(Customer.objects.count(), 20)
        self.assertGreaterEqual(Order.objects.count(), 60)
        self.assertEqual({o.state for o in Order.objects.all()}, {s.value for s in OrderState})
        self.assertGreaterEqual(Order.objects.filter(state=OrderState.DELIVERED).count(), 20)  # history, not all drafts
        self.assertLess(Order.objects.filter(state=OrderState.DRAFT).count(), 15)
        self.assertGreaterEqual(Product.objects.count(), 25)
        for model in (Beans, Equipment, Subscription):
            self.assertGreater(model.objects.count(), 0)
        lots = GreenLot.objects.annotate(n=Count("sessions__scores")).filter(n__gt=0)
        self.assertGreaterEqual(lots.count(), 6)
        sam = User.objects.get(username="sam")
        self.assertGreaterEqual(get_objects_for_user(sam, "sales.view_customer", Customer).count(), 3)
        dates = [o.created_at.date() for o in Order.objects.all()]
        today = timezone.localdate()
        self.assertGreaterEqual((today - min(dates)).days, 80)
        self.assertLessEqual((today - min(dates)).days, 92)
        for start in range(0, 90, 30):  # every month has orders
            window = [d for d in dates if start <= (today - d).days < start + 30]
            self.assertGreaterEqual(len(window), 10)
        self.assertGreaterEqual(CustomerSubscription.objects.filter(is_active=True).count(), 10)
        self.assertTrue(Order.objects.filter(roast_batches__isnull=False).exists())


class RoasteryDashboardTests(TestCase):
    """Known small world: exact numbers for the stat cards, scoped per user."""

    @classmethod
    def setUpTestData(cls):
        from datetime import timedelta
        from decimal import Decimal

        from catalog.models import Beans, Origin, Subscription
        from roastery.models import CuppingScore, CuppingSession, GreenLot, RoastBatch
        from sales.models import Customer, CustomerSubscription, Order, OrderLine
        from sales.permissions import grant_customer

        call_command("seed_demo", stdout=StringIO())  # accounts and groups only matter; wipe the rest
        for model in (RoastBatch, Order, CustomerSubscription, Customer, CuppingScore, CuppingSession, GreenLot):
            model.objects.all().delete()
        cls.alex, cls.sam, cls.kim = (User.objects.get(username=n) for n in ("alex", "sam", "kim"))

        origin = Origin.objects.first()
        beans = Beans.objects.create(
            name="Dash beans", slug="dash-beans", sku="D-1", price=Decimal("10.00"), origin=origin
        )
        sub = Subscription.objects.create(name="Dash sub", slug="dash-sub", sku="D-2", price=Decimal("30.00"))
        cls.consumer = Customer.objects.create(name="Consumer One", kind="consumer")
        cls.shop = Customer.objects.create(name="Shop Two", kind="wholesale", company="Shop", price_tier="B")  # 12%
        grant_customer(cls.sam, cls.consumer)

        today = timezone.localdate()
        now = timezone.now()

        def order(customer, state, qty, days_ago, roast_in=None):
            o = Order.objects.create(
                customer=customer,
                state=state,
                requested_roast_date=today + timedelta(days=roast_in) if roast_in is not None else None,
            )
            OrderLine.objects.create(order=o, product=beans, quantity=qty)
            Order.objects.filter(pk=o.pk).update(created_at=now - timedelta(days=days_ago))
            return o

        cls.to_roast = order(cls.consumer, "confirmed", 5, 5, roast_in=2)  # 50.00
        order(cls.shop, "shipped", 10, 10)  # 100.00 - 12.00 = 88.00
        order(cls.shop, "delivered", 10, 40)  # 88.00, previous 30 days
        order(cls.consumer, "draft", 100, 0)  # excluded
        order(cls.consumer, "cancelled", 100, 2)  # excluded
        order(cls.shop, "roasted", 1, 3)  # 10.00 - 1.20 = 8.80
        order(cls.shop, "confirmed", 2, 1, roast_in=20)  # 17.60, not due this week

        CustomerSubscription.objects.create(customer=cls.consumer, product=sub, next_delivery=today + timedelta(days=3))
        CustomerSubscription.objects.create(customer=cls.shop, product=sub, next_delivery=today + timedelta(days=1))
        CustomerSubscription.objects.create(customer=cls.shop, product=sub, next_delivery=today, is_active=False)

        cls.lot = GreenLot.objects.create(
            code="XX-24-001",
            origin=origin,
            producer="P",
            variety="V",
            harvest_year=2024,
            kg_purchased=Decimal("100"),
            kg_on_hand=Decimal("40.5"),
            price_per_kg=Decimal("8"),
            arrived_on=today,
        )
        GreenLot.objects.create(
            code="XX-24-002",
            origin=origin,
            producer="P",
            variety="V",
            harvest_year=2024,
            kg_purchased=Decimal("10"),
            kg_on_hand=Decimal("10"),
            price_per_kg=Decimal("8"),
            arrived_on=today,
        )
        cls.session = CuppingSession.objects.create(lot=cls.lot, held_on=today)
        for taster, value in ((cls.kim, "8"), (cls.alex, "7")):
            CuppingScore.objects.create(
                session=cls.session, taster=taster, **{a: Decimal(value) for a in CuppingScore.ATTRIBUTES}
            )

    def get(self, user):
        self.client.force_login(user)
        return self.client.get(reverse("dashboard:index"))

    def test_stats_match_data(self):
        from decimal import Decimal

        ctx = self.get(self.alex).context
        self.assertEqual(ctx["revenue_30d"], Decimal("164.40"))  # confirmed, roasted, shipped, delivered by created_at
        self.assertEqual(ctx["revenue_trend_pct"], Decimal("86.8"))  # vs 88.00 in the 30 days before
        self.assertEqual(ctx["open_orders"], 3)  # two confirmed, one roasted
        self.assertEqual(ctx["orders_waiting_to_roast"], 2)
        self.assertEqual(list(ctx["orders_to_roast"]), [self.to_roast])
        self.assertEqual(ctx["active_subscriptions"], 2)
        self.assertEqual(ctx["next_subscription_run"], timezone.localdate() + timezone.timedelta(days=1))
        self.assertEqual(ctx["green_stock_kg"], Decimal("50.5"))
        self.assertEqual([s.pk for s in ctx["recent_cuppings"]], [self.session.pk])
        self.assertEqual(ctx["recent_cuppings"][0].average, Decimal("82.5"))  # totals 30 + 7 * 8 and 30 + 7 * 7

    def test_revenue_by_week_has_12_points(self):
        from decimal import Decimal

        weeks = self.get(self.alex).context["revenue_by_week"]
        self.assertEqual(len(weeks), 12)
        self.assertTrue(all(label.startswith("W") for label, _ in weeks))
        self.assertEqual(sum(v for _, v in weeks), Decimal("252.40"))  # the delivered order of 40 days ago counts too

    def test_sam_dashboard_counts_only_granted_customers(self):
        from decimal import Decimal

        ctx = self.get(self.sam).context
        self.assertEqual(ctx["revenue_30d"], Decimal("50.00"))
        self.assertIsNone(ctx["revenue_trend_pct"])  # nothing in the previous period
        self.assertEqual(ctx["open_orders"], 1)
        self.assertEqual(ctx["active_subscriptions"], 1)
        self.assertEqual(ctx["next_subscription_run"], timezone.localdate() + timezone.timedelta(days=3))
        self.assertEqual(sum(v for _, v in ctx["revenue_by_week"]), Decimal("50.00"))
        self.assertEqual(list(ctx["orders_to_roast"]), [self.to_roast])
        self.assertNotContains(self.get(self.sam), "Shop Two")

    def test_kim_sees_all_sales_numbers_and_the_roastery(self):
        from decimal import Decimal

        ctx = self.get(self.kim).context
        self.assertEqual(ctx["revenue_30d"], Decimal("164.40"))
        self.assertEqual(ctx["green_stock_kg"], Decimal("50.5"))

    def test_rows_link_to_crud_pages(self):
        response = self.get(self.alex)
        self.assertContains(
            response, reverse("order-detail", kwargs={"customer_pk": self.consumer.pk, "pk": self.to_roast.pk})
        )
        self.assertContains(response, reverse("cupping-detail", kwargs={"lot_pk": self.lot.pk, "pk": self.session.pk}))

    def test_chart_assets_are_pinned_with_sri(self):
        html = self.get(self.alex).content.decode()
        self.assertRegex(
            html,
            r'@tabler/core@[\d.]+/dist/libs/apexcharts/[^"]*"[^>]*integrity="sha384-[^"]+"[^>]*crossorigin="anonymous"',
        )
        self.assertIn('id="revenue-data"', html)
        self.assertIsNotNone(finders.find("dashboard/revenue-chart.js"))


def _text(html):
    """The visible text of highlighted code: tags stripped, entities unescaped."""
    import html as html_lib

    return html_lib.unescape(re.sub(r"<[^>]+>", "", html))


class ShowCodeTests(TestCase):
    """The "Show code" panel on crud_views pages and the "How this is themed" page (config/showcode.py)."""

    def setUp(self):
        self.admin = User.objects.create_superuser("root", password="s3cret-pass")
        self.client.force_login(self.admin)

    def test_code_panel_on_crud_pages(self):
        """The page carries the empty shell; the sources come from the fragment endpoint."""
        html = self.client.get(reverse("customer-list")).content.decode()
        url = reverse("code-panel", kwargs={"app_label": "sales"})
        self.assertEqual(url, "/_code/sales/")
        self.assertIn('id="code-panel"', html)
        self.assertIn(f'data-code-url="{url}"', html)
        self.assertIn('data-code-active="sales/views/customers.py"', html)
        self.assertIn('href="#code-panel"', html)  # the "Show code" toggle in the page header
        self.assertIn("acme/code-panel.js", html)
        self.assertNotIn("GuardianViewSet", html)  # no source on the page itself
        fragment = self.client.get(url)
        self.assertEqual(fragment.status_code, 200)
        self.assertIn("cv_customer = GuardianViewSet", _text(fragment.content.decode()))
        self.assertIn('data-code-file="sales/views/customers.py"', fragment.content.decode())

    def test_code_panel_endpoint_rejects_other_labels(self):
        for label in ("auth", "nonexistent", "dashboard", "crud_views_tabler", "django_tabler"):
            self.assertEqual(self.client.get(f"/_code/{label}/").status_code, 404, label)
        for path in ("/_code/../config/", "/_code/..%2Fconfig/", "/_code/config/settings.py/"):
            self.assertEqual(self.client.get(path).status_code, 404, path)

    def test_code_panel_endpoint_requires_login(self):
        self.client.logout()
        url = reverse("code-panel", kwargs={"app_label": "sales"})
        self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_pygments_stylesheet_has_light_and_dark_colours(self):
        css = self.client.get(reverse("pygments-css"))
        self.assertEqual(css["Content-Type"], "text/css")
        text = css.content.decode()
        self.assertIn(":root:not([data-bs-theme=dark]) .code-block .k {", text)
        self.assertIn("[data-bs-theme=dark] .code-block .k {", text)
        self.assertNotIn("\npre {", "\n" + text)  # nothing unscoped
        self.assertIn(reverse("pygments-css"), self.client.get(reverse("theming")).content.decode())

    def test_settings_excerpt_handles_every_assignment_form(self):
        from config.showcode import settings_excerpt

        text = (
            "SECRET_KEY = 'x'\nINSTALLED_APPS = ['a']\nINSTALLED_APPS += ['b']\n"
            "CRUD_VIEWS_EXTENDS: str = 'p.html'\nDEBUG = True\n"
        )
        self.assertEqual(
            settings_excerpt(text),
            ["INSTALLED_APPS = ['a']", "INSTALLED_APPS += ['b']", "CRUD_VIEWS_EXTENDS: str = 'p.html'"],
        )

    def test_package_files_skip_binaries(self):
        import tempfile

        from config.showcode import _highlighted, _package_files

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "apps.py").write_text("x = 1\n")
            (root / "logo.png").write_bytes(b"\x89PNG\r\n\x1a\n\xff\xfe")
            (root / "bad.css").write_bytes(b"\xff\xfe\x00")
            self.assertEqual([p.name for p in _package_files(root)], ["apps.py", "bad.css"])  # png: no lexer
            bad = root / "bad.css"
            self.assertIsNone(_highlighted(bad, bad.stat().st_mtime_ns))  # not UTF-8: skipped, not a 500

    def test_code_panel_never_shows_theme_imports(self):
        from config.showcode import collect_sources_for_app

        for app in ("sales", "catalog", "roastery", "shipping"):
            sources = collect_sources_for_app(app)
            self.assertTrue(sources, app)
            for source in sources:
                for name in ("django_tabler", "crud_views_tabler"):
                    self.assertNotIn(name, _text(source.html), source.label)

    def test_code_panel_lists_models_views_and_templates_but_not_seed(self):
        from config.showcode import collect_sources_for_app

        labels = [s.label for s in collect_sources_for_app("sales")]
        self.assertIn("sales/models.py", labels)
        self.assertIn("sales/views/customers.py", labels)
        self.assertIn("sales/templates/sales/order_detail.html", labels)
        self.assertNotIn("sales/seed.py", labels)
        self.assertFalse([label for label in labels if "/tests" in label])

    def test_code_panel_shows_the_lot_tree_declaration(self):
        from config.showcode import collect_sources_for_app

        labels = [s.label for s in collect_sources_for_app("roastery")]
        self.assertIn("roastery/navigation.py", labels)
        self.assertLess(labels.index("roastery/navigation.py"), labels.index("roastery/views.py"))

    def test_code_panel_only_for_example_apps(self):
        from config.showcode import collect_app_sources, collect_sources_for_app

        class NotAnExampleView:
            pass

        NotAnExampleView.__module__ = "crud_views.lib.views"
        self.assertEqual(collect_app_sources(NotAnExampleView()), [])
        self.assertEqual(collect_sources_for_app("../config"), [])
        self.assertEqual(collect_sources_for_app("dashboard"), [])

    def test_panel_is_collapsed_by_default(self):
        html = self.client.get(reverse("customer-list")).content.decode()
        match = re.search(r'<div class="([^"]*)" id="code-panel"', html)
        self.assertIsNotNone(match)
        self.assertIn("collapse", match.group(1).split())
        self.assertNotIn("show", match.group(1).split())

    def test_theming_page_counts(self):
        from config.showcode import collect_theme_sources

        sources = collect_theme_sources()
        html = self.client.get(reverse("theming")).content.decode()
        lines = sum(s.lines for s in sources)
        self.assertIn(f"The whole theme is {len(sources)} files, {lines} lines.", html)
        self.assertIn("Your app code is unchanged.", html)
        for source in sources:
            self.assertIn(source.label, html)

    def test_theme_sources_cover_the_theme_app(self):
        from config.showcode import collect_theme_sources

        labels = [s.label for s in collect_theme_sources()]
        for label in (
            "crud_views_tabler/apps.py",
            "crud_views_tabler/buttons.py",
            "crud_views_tabler/static/crud_views_tabler/crud_views_tabler.css",
            "crud_views_tabler/templates/crud_views_tabler/page.html",
            "example/config/settings.py (excerpt)",
        ):
            self.assertIn(label, labels)
        self.assertFalse([label for label in labels if "__pycache__" in label or "/tests" in label])

    def test_theming_page_shows_the_settings_but_not_the_secret_key(self):
        html = self.client.get(reverse("theming")).content.decode()
        text = _text(html)
        for name in ("INSTALLED_APPS", "CRUD_VIEWS_EXTENDS", "CRISPY_TEMPLATE_PACK", "DJANGO_TABLES2_TEMPLATE"):
            self.assertIn(name, text)
        self.assertNotIn("SECRET_KEY", html)
        self.assertNotIn(settings.SECRET_KEY, html)
        self.assertNotIn("django-insecure", html)

    def test_theming_page_links_to_the_docs(self):
        html = self.client.get(reverse("theming")).content.decode()
        self.assertIn("https://django-crud-views.readthedocs.io/en/latest/reference/theme/", html)
        self.assertIn("https://django-crud-views-tabler.readthedocs.io/en/latest/theme_internals/", html)

    def test_theming_is_in_the_nav_for_every_user(self):
        User.objects.create_user("plain", password="s3cret-pass")
        self.client.force_login(User.objects.get(username="plain"))
        response = self.client.get(reverse("dashboard:index"))
        self.assertContains(response, reverse("theming"))
        self.assertContains(response, "How this is themed")
        self.assertEqual(self.client.get(reverse("theming")).status_code, 200)

    def test_theming_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse("theming"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('theming')}")


def _grant(user, *codenames):
    for codename in codenames:
        app_label, codename = codename.split(".")
        user.user_permissions.add(Permission.objects.get(content_type__app_label=app_label, codename=codename))


class NavigationTests(TestCase):
    """The sidebar shows section headings; the top bar folds each section into a dropdown so it fits at 1280 px."""

    def setUp(self):
        self.user = User.objects.create_user("navi")
        self.client.force_login(self.user)

    def page(self, url):
        html = self.client.get(url).content.decode()
        header = html[html.index('<header class="navbar') : html.index("</header>")]
        sidebar = html[html.index("<aside") : html.index("</aside>")]
        return header, sidebar

    def test_top_bar_folds_sections_into_dropdowns(self):
        _grant(
            self.user,
            "sales.view_customer",
            "sales.view_order",
            "catalog.view_product",
            "catalog.view_category",
            "roastery.view_greenlot",
        )
        header, sidebar = self.page(reverse("dashboard:index"))
        for section in ("Sales", "Catalog", "Roastery"):
            self.assertRegex(
                header, rf'class="nav-link dropdown-toggle"[^>]*>[\s\S]*?<span class="nav-link-title">{section}</span>'
            )
        self.assertRegex(header, r'<a class="dropdown-item" href="/customer/">\s*Customers\s*</a>')
        self.assertNotIn("nav-section", header)
        self.assertIn('class="nav-item nav-section', sidebar)
        self.assertNotIn("dropdown-toggle", sidebar)
        self.assertRegex(sidebar, r'href="/customer/"[^>]*>[\s\S]*?<span class="nav-link-title">Customers</span>')

    def test_active_entry_marks_its_section_in_the_top_bar(self):
        _grant(self.user, "sales.view_customer", "sales.view_order")
        header, sidebar = self.page(reverse("orders-list"))
        self.assertRegex(
            header, r'<li class="nav-item dropdown active">\s*<a class="nav-link dropdown-toggle"[^>]*>[\s\S]*?Sales'
        )
        self.assertRegex(header, r'<a class="dropdown-item active" href="/orders/" aria-current="page">')
        self.assertRegex(
            sidebar, r'<li class="nav-item active">\s*<a class="nav-link" href="/orders/" aria-current="page">'
        )

    def test_a_section_with_one_entry_is_a_plain_link_in_the_top_bar(self):
        header, sidebar = self.page(reverse("dashboard:index"))
        self.assertNotIn("dropdown-toggle", header.split('id="navbar-menu"')[1].split("</ul>")[0])
        self.assertRegex(header, r'<a class="nav-link" href="/theming/">')
        self.assertIn("Developer", sidebar)

    def test_sections_follow_the_permissions(self):
        header, sidebar = self.page(reverse("dashboard:index"))
        for section in ("Catalog", "Roastery", "Users"):
            self.assertNotIn(f">{section}<", header + sidebar)
        # Finding 45: the Guardian customer list passes check_link_access for every signed-in user (the rows are
        # scoped to their grants), so Sales shows with Customers alone; Orders and Subscriptions stay hidden.
        self.assertIn('href="/customer/"', sidebar)
        self.assertIn('href="/customer/"', header)
        self.assertNotIn('href="/orders/"', sidebar)
        self.assertNotIn('href="/subscriptions/"', sidebar)
        _grant(self.user, "sales.view_order")
        header, sidebar = self.page(reverse("dashboard:index"))
        # Shipments live under Roastery and need only the order permission.
        self.assertIn("Roastery", sidebar)
        self.assertIn('href="/shipment/"', sidebar)
        self.assertNotIn('href="/lot/"', sidebar)

    def test_menu_entries_per_demo_user(self):
        import random

        from catalog.seed import seed as seed_catalog
        from roastery.seed import seed as seed_roastery
        from sales.seed import seed as seed_sales

        from dashboard.seed import seed as seed_dashboard

        world = {}
        rng = random.Random(1)
        for seed in (seed_dashboard, seed_catalog, seed_sales, seed_roastery):
            seed(rng, world)
        common = [
            reverse(name)
            for name in (
                "dashboard:index",
                "customer-list",
                "orders-list",
                "subscriptions-list",
                "product-list",
                "category-list",
                "lot-list",
                "batch-list",
                "shipment-list",
            )
        ]
        expected = {
            "alex": [*common, reverse("showcaseitem-list"), reverse("theming"), reverse("dashboard:users")],
            "sam": [*common, reverse("theming")],
            "kim": [*common, reverse("theming")],
        }
        for username, hrefs in expected.items():
            with self.subTest(username):
                self.assertTrue(self.client.login(username=username, password="demo"))
                _, sidebar = self.page(reverse("dashboard:index"))
                self.assertEqual(re.findall(r'<a class="nav-link" href="([^"]+)"', sidebar), hrefs)

    def test_nested_order_page_marks_customers(self):
        import random

        from catalog.seed import seed as seed_catalog
        from sales.models import Order
        from sales.seed import seed as seed_sales

        from dashboard.seed import seed as seed_dashboard

        rng = random.Random(1)
        world = {}
        for seed in (seed_dashboard, seed_catalog, seed_sales):
            seed(rng, world)
        order = Order.objects.first()
        self.client.login(username="alex", password="demo")
        _, sidebar = self.page(reverse("order-detail", kwargs={"customer_pk": order.customer_id, "pk": order.pk}))
        active = re.findall(r'<li class="nav-item active">\s*<a class="nav-link" href="([^"]+)"', sidebar)
        self.assertEqual(active, [reverse("customer-list")])

    def test_users_create_page_does_not_mark_users(self):
        # An invalid POST re-renders the user list from the user_create URL; the entry must not light up there.
        _grant(self.user, "auth.view_user", "auth.add_user")
        response = self.client.post(reverse("dashboard:user_create"), {})
        html = response.content.decode()
        sidebar = html[html.index("<aside") : html.index("</aside>")]
        self.assertIn(f'href="{reverse("dashboard:users")}"', sidebar)
        self.assertNotRegex(sidebar, r'<li class="nav-item active">\s*<a class="nav-link" href="/users/"')


class FaviconTests(TestCase):
    def test_every_page_links_the_brand_favicon(self):
        # Without a <link rel="icon"> browsers ask for /favicon.ico, a 404 on every page.
        self.client.force_login(User.objects.create_user("fav"))
        for url in (reverse("dashboard:index"), reverse("theming")):
            with self.subTest(url=url):
                self.assertContains(
                    self.client.get(url), '<link rel="icon" href="/static/acme/favicon.svg" type="image/svg+xml" />'
                )
        self.client.logout()
        self.assertContains(self.client.get(reverse("login")), 'href="/static/acme/favicon.svg"')
        self.assertIn("#a0522d", Path(finders.find("acme/favicon.svg")).read_text())


class ManageViewsTests(TestCase):
    # Upstream #361: manage pages need an active member of CRUD_VIEWS_MANAGE_GROUP in every mode, DEBUG grants
    # nothing, and "no" closes them for everyone. The seed makes alex the only member.

    def setUp(self):
        call_command("seed_demo", stdout=StringIO())
        self.users = {name: User.objects.get(username=name) for name in ("alex", "sam", "kim")}

    def get(self, username, url):
        self.client.force_login(self.users[username])
        return self.client.get(url)

    def test_settings_default_to_yes_without_the_environment_variable(self):
        source = (Path(settings.BASE_DIR) / "config" / "settings.py").read_text()
        self.assertIn(
            'CRUD_VIEWS_MANAGE_VIEWS_ENABLED = os.environ.get("CRUD_VIEWS_MANAGE_VIEWS_ENABLED", "yes")', source
        )

    def test_alex_opens_the_manage_page(self):
        self.assertEqual(self.get("alex", "/customer/manage/").status_code, 200)
        self.assertContains(self.client.get("/customer/"), 'href="/customer/manage/"')
        from sales.models import Customer

        customer = Customer.objects.first()
        nested = reverse("address-manage", kwargs={"customer_pk": customer.pk})
        self.assertEqual(self.client.get(nested).status_code, 200)

    def test_sam_and_kim_are_refused(self):
        from sales.models import Customer

        nested = reverse("address-manage", kwargs={"customer_pk": Customer.objects.first().pk})
        for username, list_url in (("sam", "/customer/"), ("kim", "/batch/")):
            with self.subTest(username):
                self.assertEqual(self.get(username, "/customer/manage/").status_code, 403)
                self.assertEqual(self.client.get(nested).status_code, 403)
                self.assertNotContains(self.client.get(list_url), "/manage/")

    def test_shipment_resource_has_a_manage_page(self):
        # Upstream #372: Resource ViewSets get the manage page too; opening it never calls the courier API (D-03)
        with mock.patch("shipping.resources.fetch_shipments", side_effect=AssertionError("courier called")):
            response = self.get("alex", "/shipment/manage/")
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'class="badge bg-azure-lt"')  # the theme's manage:badge-resource
            for username in ("sam", "kim"):
                with self.subTest(username):
                    self.assertEqual(self.get(username, "/shipment/manage/").status_code, 403)

    def test_manage_matrix_lists_sams_object_grants(self):
        # Finding 35: user-level Guardian grants used to be invisible; CRUD_VIEWS_MANAGE_SHOW_USERS lists them
        html = self.get("alex", "/customer/manage/").content.decode()
        self.assertIn("sam", html, msg="sam missing from the matrix")
        self.assertIn("badge badge-outline text-secondary", html)  # the theme's manage:badge-objects

    def test_access_check_traces_sam_on_customers(self):
        # Upstream #370, on in the demo (CRUD_VIEWS_MANAGE_ACCESS_TRACE): alex traces sam's access by path
        from guardian.shortcuts import get_objects_for_user
        from sales.models import Customer

        mine = get_objects_for_user(self.users["sam"], "sales.view_customer", accept_global_perms=False)
        cases = (
            (mine.first(), 'class="badge bg-green-lt">Allowed<'),
            (Customer.objects.exclude(pk__in=mine).first(), 'class="badge bg-red-lt">Denied<'),
        )
        for customer, outcome in cases:
            with self.subTest(customer=customer.pk):
                response = self.get(
                    "alex",
                    "/customer/manage/?"
                    + urlencode(
                        {
                            "cv_access_mode": "path",
                            "cv_access_user": "sam",
                            "cv_access_path": f"/customer/{customer.pk}/detail/",
                        }
                    ),
                )
                html = response.content.decode()
                self.assertIn('id="cv-manage-access-trace"', html)
                self.assertIn(outcome, html[html.index('id="cv-manage-access-trace"') :])

    def test_superuser_outside_the_group_is_refused(self):
        self.client.force_login(User.objects.create_superuser("root", password="x"))
        self.assertEqual(self.client.get("/customer/manage/").status_code, 403)
        self.assertNotContains(self.client.get("/customer/"), "/manage/")

    def test_no_mode_refuses_alex(self):
        # crud_views reads its settings once at import, so the value is patched on its settings object.
        from crud_views.lib.settings import crud_views_settings

        with mock.patch.object(crud_views_settings, "manage_views_enabled", "no"):
            self.assertEqual(self.get("alex", "/customer/manage/").status_code, 403)

    def test_reset_keeps_alex_in_the_manage_group(self):
        from crud_views.lib.settings import crud_views_settings

        call_command("seed_demo", "--reset", stdout=StringIO())
        alex = User.objects.get(username="alex")
        self.assertTrue(alex.groups.filter(name=crud_views_settings.manage_group).exists())


class MigrationsTests(TestCase):
    """The migrations were generated on Django 6.1; every supported Django (5.2 too) must see no model changes."""

    def test_models_match_migrations(self):
        out = StringIO()
        try:
            call_command("makemigrations", "--check", "--dry-run", stdout=out, stderr=out)
        except SystemExit:
            self.fail(f"makemigrations --check found changes:\n{out.getvalue()}")


def _package_sources():
    """Every .py file of django_tabler and crud_views_tabler: the theme's own code, wherever it is installed."""
    for package in (django_tabler, crud_views_tabler):
        yield from Path(package.__file__).parent.rglob("*.py")


class IconVocabularyTests(SimpleTestCase):
    """The app names icons by domain meaning; only settings and config/icons.py know the library."""

    def test_example_code_names_no_library(self):
        root = Path(settings.BASE_DIR)
        # navigation.py names the few menu icons that have no semantic name
        allowed = {root / "config" / "settings.py", root / "config" / "icons.py", root / "config" / "navigation.py"}
        offenders = [
            str(path.relative_to(root))
            for path in root.rglob("*.py")
            if path not in allowed
            and re.search(r"[\"']tabler:", path.read_text(encoding="utf-8"))
            and not path.name.startswith("test")
        ]
        self.assertEqual(offenders, [])

    def test_every_semantic_name_has_an_svg(self):
        from config.icons import ACME_ICONS
        from crud_views.lib.icons import resolve_icon

        from django_tabler.icons import ICONS

        self.assertTrue(ACME_ICONS)
        for key in ACME_ICONS:
            library, name = resolve_icon(key)
            self.assertEqual(library, "tabler", key)
            self.assertIn(name, ICONS, key)

    @staticmethod
    def _used_icons():
        """Every icon value the example's code names, as (where, value): views, property groups, workflow, models,
        courier events and the sidebar menu."""
        from catalog.models import Product
        from config.navigation import main
        from crud_views.lib.viewset import _REGISTRY
        from shipping.courier import EVENT_PLAN

        _ = get_resolver().url_patterns  # importing the URLconf registers every ViewSet
        used = []

        def walk_groups(where, groups):
            for group in groups or []:
                if isinstance(group, dict) and group.get("icon"):
                    used.append((f"{where} group {group.get('title')}", group["icon"]))

        for name, viewset in _REGISTRY.items():
            used.append((f"ViewSet {name}.icon_header", viewset.icon_header))
            for key, view in viewset.get_all_views().items():
                for attr in ("cv_icon_action", "cv_icon_header"):
                    used.append((f"{name}.{key}.{attr}", getattr(view, attr, None)))
                display = getattr(view, "cv_property_display", None)
                if isinstance(display, dict):
                    for model, groups in display.items():
                        walk_groups(f"{name}.{key}[{model.__name__}]", groups)
                else:
                    walk_groups(f"{name}.{key}", display)

        def subclasses(cls):
            for sub in cls.__subclasses__():
                yield sub
                yield from subclasses(sub)

        for cls in (Product, *subclasses(Product)):
            if "card_icon" in vars(cls):
                used.append((f"{cls.__name__}.card_icon", cls.card_icon))
        for model in apps.get_models():
            for field in model._meta.get_fields():
                if isinstance(field, FSMFieldMixin):
                    for transition in field.get_all_transitions(model):
                        used.append(
                            (f"{model.__name__} transition {transition.name}", (transition.custom or {}).get("icon"))
                        )
        for description, _location, _hours, icon in EVENT_PLAN:
            used.append((f"courier event {description}", icon))

        # the menu renders these through {% cv_icon %}: semantic names (config/icons.py) or tabler:<name>
        def walk_nodes(nodes):
            for node in nodes:
                used.append((f"menu {node.label or node.id}", node.icon))
                walk_nodes(node.children)

        walk_nodes(main.items)
        return [(where, value) for where, value in used if value]

    def test_every_icon_used_in_code_resolves(self):
        from crud_views.lib.icons import resolve_icon

        from django_tabler.icons import ICONS

        used = self._used_icons()
        self.assertGreater(len(used), 40)
        self.assertTrue([w for w, _v in used if " transition " in w], "no workflow transition icon collected")
        for where, value in used:
            resolved = resolve_icon(value)
            self.assertIsNotNone(resolved, f"{where}: {value!r}")
            library, name = resolved
            self.assertEqual(library, "tabler", f"{where}: {value!r} is not a table key (renders as a raw class)")
            self.assertIn(name, ICONS, f"{where}: {value!r}")
