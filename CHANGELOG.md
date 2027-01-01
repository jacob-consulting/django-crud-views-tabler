# Changelog

## 0.1.1 (2027-01-01)

- `django_tabler`: the light/dark links keep the other query parameters, such as a list's filter and page (#18).

## 0.1.0 (2026-12-08)

First release as the `django-crud-views-tabler` distribution:

- `crud_views_tabler`: Tabler 1.6.1 theme for django-crud-views.
- `django_tabler`: Tabler page shell, layouts and layout switch, sign-in page, icon tags and the `crispy_tabler`
  crispy-forms template pack.
- Supports Python 3.12–3.15 and Django 4.2, 5.2 and 6.1; requires django-crud-views 1.0.0rc1 or later.
- `django_tabler`: the page footer is an overridable include, `django_tabler/includes/footer.html`. The demo's footer
  links to the django-crud-views docs and GitHub.
