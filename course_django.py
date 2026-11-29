"""Shared Django setup for the Django lessons (section 14). You don't need to read this file.

How Django tests work in this course
====================================

Django needs settings and an app registry before any model class can be
defined. Most lessons don't use Django, so nothing here runs until a Django
lesson asks for it, and there is no global DJANGO_SETTINGS_MODULE.

1. Settings. Each Django lesson folder in exercises/ has a conftest.py with:

       import course_django

       course_django.setup()

   `setup()` calls `settings.configure(...)` and `django.setup()` once per
   process: in-memory SQLite, USE_TZ, the contrib apps (admin, auth,
   contenttypes, sessions, messages) and rest_framework, and ROOT_URLCONF
   pointing at the empty `urlpatterns` below (override it per test with
   pytest-django's `settings` fixture or `override_settings`). Calling it
   again does nothing. Don't put a conftest.py in solutions/: the
   `--solutions` import hook would index it as a module.

2. Models. Exercise models live in the exercise module itself and set an
   explicit app label, one per exercise module, written "<key>_<n>":

       class Book(models.Model):
           title = models.CharField(max_length=200)

           class Meta:
               app_label = "djangoorm_1"

   The label doesn't need to be in INSTALLED_APPS: `setup()` listens for new
   model classes and adds an app with that label to Django's registry the
   first time it sees it (`install_app(label)` does the same by hand). So
   reverse lookups (`Author.objects.filter(books__title=...)`), the admin
   and contenttypes all see the models. There are no migration files; see
   "Tables" below. Because the stub and the solution share module names and
   labels, the `--solutions` hook swaps one for the other and the registry
   only ever holds one of them. Two exercise modules must not share a label.
   Stubs must still import cleanly (an import error stops the whole test
   run), so a stub defines every model class, even if it leaves the fields
   out.

3. Tables. Use pytest-django as usual (`db` fixture or
   `@pytest.mark.django_db`; every test runs inside a transaction that is
   rolled back). At the start of the run pytest-django builds the test
   database with `migrate --run-syncdb`, which also creates tables for every
   exercise model imported during collection (their labels have no
   migrations). `model_tables(...)` is a module-scoped autouse fixture that
   makes sure the tables exist (creating any that are missing with Django's
   schema editor) and gives pytest-django's database setup a clear place in
   the test module. Call it in every Django test module, with the test-module
   imports sorted as ruff wants them (course_django counts as first-party):

       import pytest
       from ex_djangoorm_1_library import Author, Book

       from course_django import count_queries, model_tables

       tables = model_tables(Author, Book)  # module-scoped, autouse
       pytestmark = pytest.mark.django_db

       def test_books_by_author() -> None:
           ada = Author.objects.create(name="Ada")
           Book.objects.create(title="Notes", author=ada, pages=10)
           with count_queries() as queries:
               titles = [book.title for book in ada.books.all()]
           assert titles == ["Notes"]
           assert len(queries) == 1

   Pass models in any order; they are created parents first. A module may
   also be passed instead of models, which means every concrete model
   defined in it.

4. Queries. `count_queries()` is `CaptureQueriesContext` on the default
   connection: `len(queries)` is the number of SQL statements run inside the
   block and `queries.captured_queries` holds their SQL.

Non-Django tests are unaffected: pytest-django stays inert until Django's
settings are configured, and after that it only adds fixtures.
"""

from collections.abc import Generator
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

urlpatterns: list[Any] = []

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "rest_framework",
]


def setup() -> None:
    """Configure Django for the tests once: in-memory SQLite and the usual contrib apps."""
    import django
    from django.conf import settings

    if settings.configured:
        return
    settings.configure(
        DEBUG=False,
        SECRET_KEY="course-tests-only",
        ALLOWED_HOSTS=["testserver", "localhost"],
        DATABASES={
            "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}
        },
        INSTALLED_APPS=INSTALLED_APPS,
        MIDDLEWARE=[
            "django.contrib.sessions.middleware.SessionMiddleware",
            "django.middleware.common.CommonMiddleware",
            "django.middleware.csrf.CsrfViewMiddleware",
            "django.contrib.auth.middleware.AuthenticationMiddleware",
            "django.contrib.messages.middleware.MessageMiddleware",
        ],
        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "APP_DIRS": True,
                "OPTIONS": {
                    "context_processors": [
                        "django.template.context_processors.request",
                        "django.contrib.auth.context_processors.auth",
                        "django.contrib.messages.context_processors.messages",
                    ]
                },
            }
        ],
        ROOT_URLCONF="course_django",
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
        USE_TZ=True,
        TIME_ZONE="UTC",
        MIGRATION_MODULES={},
        PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"],
    )
    django.setup()
    from django.db.models.signals import class_prepared

    class_prepared.connect(_install_app_for_model, weak=False)


def install_app(label: str) -> None:
    """Add an app with this label to Django's registry, as if it were in INSTALLED_APPS."""
    from django.apps import AppConfig, apps
    from django.conf import settings

    if label in apps.app_configs:
        return
    settings.MIGRATION_MODULES[label] = (
        None  # no migration files: tables come from the models
    )
    module = ModuleType(label)
    module.__path__ = [str(Path(__file__).parent)]
    config = AppConfig(label, module)
    config.apps = apps
    config.models = apps.all_models[label]
    apps.app_configs[label] = config
    apps.clear_cache()


def _install_app_for_model(sender: Any, **kwargs: Any) -> None:
    install_app(sender._meta.app_label)


def _concrete_models(items: tuple[Any, ...]) -> list[Any]:
    from django.db import models

    found: list[Any] = []
    for item in items:
        if isinstance(item, ModuleType):
            found += [
                value
                for value in vars(item).values()
                if isinstance(value, type)
                and issubclass(value, models.Model)
                and value.__module__ == item.__name__
                and not value._meta.abstract
            ]
        else:
            found.append(item)
    return found


def _parents_first(model_list: list[Any]) -> list[Any]:
    """Order models so that every table is created after the tables it points to."""
    remaining = list(dict.fromkeys(model_list))
    ordered: list[Any] = []
    while remaining:
        for model in remaining:
            targets = {
                field.related_model
                for field in model._meta.fields
                if field.is_relation and field.related_model is not model
            }
            if not targets & set(remaining):
                break
        else:
            model = remaining[0]  # a cycle; SQLite doesn't mind
        ordered.append(model)
        remaining.remove(model)
    return ordered


def model_tables(*models_or_modules: Any) -> Any:
    """A module-scoped autouse fixture that creates (then drops) the tables for these models.

    Assign it to a name in the test module: `tables = model_tables(Author, Book)`.
    """

    @pytest.fixture(scope="module", autouse=True)
    def _tables(django_db_setup: None, django_db_blocker: Any) -> Generator[list[Any]]:
        from django.db import connection

        with django_db_blocker.unblock():
            existing = set(connection.introspection.table_names())
            ordered = [
                model
                for model in _parents_first(_concrete_models(models_or_modules))
                if model._meta.db_table not in existing
            ]
            with connection.schema_editor() as editor:
                for model in ordered:
                    editor.create_model(model)
            yield ordered
            with connection.schema_editor() as editor:
                for model in reversed(ordered):
                    editor.delete_model(model)

    return _tables


def count_queries() -> Any:
    """Record the SQL run inside a `with` block: `len(queries)` is how many statements ran."""
    from django.db import connection
    from django.test.utils import CaptureQueriesContext

    return CaptureQueriesContext(connection)
