# Exercise 11.2-3: Data migrations and renaming a field

A blog app has a `Post` model with a `title`. Migration
`blog/migrations/0004_post_slug.py` added a new field,
`slug = models.SlugField(blank=True, default="")`, so every existing post
now has an empty slug.

1. Write migration `0005_fill_post_slugs.py`: a data migration that fills
   each empty slug with `slugify(post.title)`. Say which command creates the
   empty migration file.
2. Explain why `forwards` must get the model with `apps.get_model(...)`
   instead of `from blog.models import Post`. What breaks, and when?
3. Why pass a second function to `RunPython`? What happens without it?
4. Later you rename `Post.body` to `Post.content`. List the steps and
   commands in order, say what `makemigrations` will ask you and what goes
   wrong with the wrong answer.

Hint: a migration runs against the schema as it was at that point in
history, not as it is today.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/django-project-structure/ex_djangoproject_3_migrations.md`.
