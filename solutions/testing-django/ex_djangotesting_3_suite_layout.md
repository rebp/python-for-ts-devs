# Exercise 14.4-3: Organize a growing Django test suite (answer)

1. Layer the conftest files so each fixture lives at the highest folder
   that needs it, and no higher:

   ```text
   pytest.ini / pyproject.toml   DJANGO_SETTINGS_MODULE = blog.settings_test
   conftest.py                   make_user, make_post, api helpers, autouse fixtures
                                 that apply everywhere (e.g. block real HTTP)
   accounts/tests/conftest.py    make_profile, logged-in client for accounts tests
   posts/tests/conftest.py       published_post, make_tag
   comments/tests/conftest.py    make_comment (uses make_post from the root)
   ```

   `user` and `post` become factories (`make_user(**overrides)`,
   `make_post(**overrides)`): one function with sensible, unique defaults
   that each test overrides only where it matters. Tests then say what's
   special about their data, and adding a required field to a model means
   changing one factory instead of 40 fixtures. factory_boy does the same
   with less code if the project wants a dependency.

2. Only tests that need a real commit: code using `transaction.on_commit`
   when you can't capture the callbacks, several threads or processes
   sharing the database, or checking behavior across `transaction.atomic`
   boundaries. `transactional_db` truncates every table after each test
   instead of rolling back, which is many times slower, and rows created
   outside the test (or by a fixture with a wider scope) can be wiped or
   leak between tests. For the email test, keep `db` and use
   `django_capture_on_commit_callbacks(execute=True)`, then check
   `mailoutbox`.

3. Module-level code runs once, at import time, when pytest collects the
   file: before any test transaction starts and, by default, before the
   test database even exists. It either fails ("Database access not
   allowed") or writes to a database that isn't rolled back, so the rows
   are shared by every test and the results depend on test order. Create
   data in fixtures (function scope by default) instead.

4. Faster:
   - `--reuse-db` locally so the test database isn't rebuilt each run
     (`--create-db` after changing models).
   - A test settings module with a fast password hasher (MD5), the
     in-memory email backend, no debug toolbar, SQLite in memory or a
     local database, and `--nomigrations` when the migrations are slow.
   - Use `db` instead of `transactional_db`, and tests with no database
     at all (plain functions, `rf` instead of the full `client`) wherever
     possible.
   - Create only the rows a test needs; share expensive read-only data
     with a wider-scoped fixture built inside `django_db_blocker.unblock()`
     in `django_db_setup`.
   - Run in parallel with pytest-xdist (`-n auto`), and mark slow tests
     (`@pytest.mark.slow`) so `-m "not slow"` gives a fast inner loop.

   Against N+1 regressions, wrap the code in
   `django_assert_num_queries(n)` (or `django_assert_max_num_queries`)
   with several rows, so a query per row shows up as a failing count.
