# Exercise 11.1-3: Spot and fix an N+1

A page lists recent loans in a library app. With 50 loans it runs 101 SQL
queries:

```python
loans = Loan.objects.filter(returned=False)          # Loan.book is a ForeignKey
print("Open loans:", len(loans))
for loan in loans:
    print(loan.book.title, "by", loan.book.author.name)   # Book.author is a ForeignKey
```

1. Say which line runs the first query and why `Loan.objects.filter(...)`
   on its own runs none.
2. Explain where the other 100 queries come from.
3. Rewrite the snippet so it runs one query in total, and say how you would
   check the count.
4. If each book also had `tags` (a ManyToManyField) to print, what would you
   add, and how many queries would that be?

Hint: querysets are lazy, and a foreign key you haven't loaded is fetched
the first time you touch it.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/django-models-and-orm/ex_djangoorm_3_n_plus_one.md`.
