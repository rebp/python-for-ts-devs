# Exercise 11.4-3: Organize a growing Django test suite

A blog project has three apps: `accounts`, `posts` and `comments`. Its
suite has grown to 600 tests and takes four minutes. Every test file
defines its own `user` and `post` fixtures, a few tests create rows at
module level, and one test that checks an email sent from
`transaction.on_commit` uses `transactional_db`.

1. Sketch where the `conftest.py` files go and which fixtures live in
   each. Say which fixtures you'd turn into factories, and why.
2. Say which tests really need `transactional_db`, what it costs, and
   what you'd use instead for the on_commit email test.
3. Explain why rows created at module level are a problem, even though
   each `django_db` test is rolled back.
4. List four ways to make the suite faster, and one way to stop an N+1
   from coming back.

Hint: fixtures in a `conftest.py` are visible to every test below that
folder, and pytest-django wraps each `db` test in a transaction it rolls
back.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/testing-django/ex_djangotesting_3_suite_layout.md`.
