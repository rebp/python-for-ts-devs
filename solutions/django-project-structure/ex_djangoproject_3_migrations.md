# Exercise 14.2-3: Data migrations and renaming a field (answer)

1. The migration:

   ```python
   from django.db import migrations
   from django.utils.text import slugify


   def forwards(apps, schema_editor):
       Post = apps.get_model("blog", "Post")
       for post in Post.objects.filter(slug=""):
           post.slug = slugify(post.title)
           post.save(update_fields=["slug"])


   def backwards(apps, schema_editor):
       Post = apps.get_model("blog", "Post")
       Post.objects.update(slug="")


   class Migration(migrations.Migration):
       dependencies = [("blog", "0004_post_slug")]

       operations = [migrations.RunPython(forwards, backwards)]
   ```

   Create the empty file with `uv run manage.py makemigrations blog --empty -n fill_post_slugs`.

2. `apps.get_model` returns the model as it was at this point in the
   migration history, built from the migration files. `from blog.models
   import Post` gives today's class. Months later, when `Post` has fields
   that don't exist yet at migration 0005, running the migrations on a new
   database would fail with "no such column", because the imported class
   selects columns the table doesn't have. The historical model has only
   the fields from 0001 to 0004, and no custom methods or managers, so the
   migration behaves the same forever.

3. `backwards` makes the migration reversible, so
   `manage.py migrate blog 0004` works. Without it Django raises
   `IrreversibleError`. `migrations.RunPython.noop` is fine when there's
   nothing to undo.

4. Renaming `Post.body` to `Post.content`:
   1. Rename the field in `models.py`.
   2. `makemigrations`: Django asks "Did you rename post.body to
      post.content?". Answer yes so it writes `RenameField` (an
      `ALTER TABLE ... RENAME COLUMN`). Answering no gives `RemoveField` +
      `AddField`, which drops the column and its data.
   3. Read it with `sqlmigrate blog 0006`, then run `migrate`.
   4. Deploy the code and the migration together. If old code keeps running
      during a rolling deploy, do it in steps instead: add the new column,
      copy the data with a data migration, switch the code, then remove the
      old column in a later release.
