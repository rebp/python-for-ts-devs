# Exercise 11.3-3: Design a reviews API

A shop wants an API for product reviews. Any visitor can read reviews. A
signed-in customer can post one review per product, with a rating from 1
to 5 and a text. Only the author can edit or delete their review, and staff
can delete any review.

1. List the endpoints (method and URL) and say which DRF view class or
   router setup you would use.
2. Sketch the serializer: which fields, which are read-only, and where the
   rating range and the one-review-per-product rule are checked.
3. Write the permission classes for the view, including a custom one.
4. Give the status code and why for each case: a missing rating; a
   rating of 9; an anonymous user posting; a customer editing someone
   else's review; a review id that doesn't exist; a second review of the
   same product.
5. Why is `fields = "__all__"` a bad idea here?

Hint: `IsAuthenticatedOrReadOnly` covers the anonymous case, and an object
permission runs only after `get_object()` finds the row.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/django-rest-framework/ex_drf_3_design.md`.
