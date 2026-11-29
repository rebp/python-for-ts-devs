# Exercise 11.1-3: Spot and fix an N+1 (answer)

1. `len(loans)` runs the first query. `filter()` only builds a QuerySet that
   describes the SQL; Django runs it when the queryset is evaluated: when you
   iterate, slice with a step, call `len()`, `bool()` or `list()`, or print
   its repr. `len()` fills the queryset's cache, so the `for` loop reuses
   those rows instead of querying again.
2. Each `loan.book` is a foreign key that wasn't loaded, so the first access
   runs one query per loan (50). Then `loan.book.author` does the same for
   each book (50 more). 1 + 50 + 50 = 101: the N+1 problem.
3. Join both foreign keys into the first query with `select_related`:

   ```python
   loans = Loan.objects.filter(returned=False).select_related("book__author")
   print("Open loans:", len(loans))
   for loan in loans:
       print(loan.book.title, "by", loan.book.author.name)
   ```

   Check it with `django.test.utils.CaptureQueriesContext(connection)` around
   the code (in tests, `assert len(queries) == 1`), or with
   `connection.queries` when `DEBUG = True`. `print(loans.query)` shows the
   SQL with its JOINs.
4. Add `.prefetch_related("book__tags")`. Many-to-many can't be joined into
   one row per loan, so Django runs a second query for all the tags at once
   and matches them in Python: 2 queries in total, however many loans.
   If you only need a count, `annotate(Count(...))` or `.count()` is cheaper
   than `len()`, which loads every row.
