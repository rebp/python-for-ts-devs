# Exercise 11.5-3: Emails sent twice, and DoesNotExist

A newsletter app sends a welcome email when someone subscribes:

```python
@shared_task(acks_late=True, autoretry_for=(SMTPException,), max_retries=5)
def send_welcome(subscriber):
    subscriber = Subscriber.objects.get(pk=subscriber.pk)
    mailer.send(subscriber.email, "Welcome!")
    subscriber.welcomed_at = timezone.now()
    subscriber.save()


@transaction.atomic
def subscribe(email, topics):
    subscriber = Subscriber.objects.create(email=email)
    send_welcome.delay(subscriber)
    for topic in topics:
        subscriber.topics.add(Topic.objects.get(slug=topic))
    return subscriber
```

Two bugs get reported:

- Some people get the welcome email twice.
- The worker log sometimes shows `Subscriber.DoesNotExist`.

1. Explain every cause you can find for each bug.
2. Rewrite both functions to fix them.
3. What else is wrong with passing `subscriber` to `.delay()`?

Hint: think about when the worker runs compared to the commit, and what
happens when a worker dies after `mailer.send` but before the task finishes.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/background-tasks-with-celery/ex_celery_3_duplicates.md`.
