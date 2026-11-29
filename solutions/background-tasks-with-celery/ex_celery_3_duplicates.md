# Exercise 11.5-3: Emails sent twice, and DoesNotExist (answer)

1. Causes.

   **DoesNotExist.** `send_welcome.delay(...)` runs inside
   `transaction.atomic`, so the message reaches the broker before the
   commit. A fast worker picks it up and queries a row that other
   connections can't see yet. Worse, if `Topic.objects.get(...)` raises
   later, the whole transaction rolls back and the row never exists, but the
   task is already queued, so the worker fails every time (and the email
   may even go out for a subscriber who doesn't exist).

   **Sent twice.** Celery delivers at least once, so a task can run more
   than once:
   - `acks_late=True` acknowledges the message only after the task
     finishes. If the worker crashes or is restarted (a deploy) after
     `mailer.send` but before the end, the broker hands the message to
     another worker, which sends again.
   - `autoretry_for=(SMTPException,)` retries the whole task. If the mail
     was accepted but the connection dropped before the reply, the retry
     sends it again.
   - Retries or redelivery also happen when a task runs longer than the
     broker's visibility timeout (Redis), which redelivers it.
   The task has no check for "already sent", so every extra run sends.

2. Fixed:

   ```python
   @shared_task(
       bind=True,
       acks_late=True,
       autoretry_for=(SMTPException,),
       retry_backoff=True,
       max_retries=5,
   )
   def send_welcome(self, subscriber_id):
       with transaction.atomic():
           subscriber = (
               Subscriber.objects.select_for_update()
               .filter(pk=subscriber_id, welcomed_at__isnull=True)
               .first()
           )
           if subscriber is None:
               return "skipped"  # gone, or already welcomed
           mailer.send(subscriber.email, "Welcome!")
           subscriber.welcomed_at = timezone.now()
           subscriber.save(update_fields=["welcomed_at"])
       return "sent"


   @transaction.atomic
   def subscribe(email, topics):
       subscriber = Subscriber.objects.create(email=email)
       for topic in topics:
           subscriber.topics.add(Topic.objects.get(slug=topic))
       transaction.on_commit(lambda: send_welcome.delay(subscriber.pk))
       return subscriber
   ```

   `on_commit` queues the task only after the commit, and never on
   rollback. The task checks `welcomed_at` under a row lock, so two runs at
   the same time can't both send, and a run after a success does nothing.
   The window between `mailer.send` and the save can't be closed fully;
   to shrink it further, pass an idempotency key (the subscriber id) to the
   mail provider if it supports one, or record "sending" before calling it.

3. Arguments are serialised to JSON, and a model instance isn't
   JSON-serialisable, so `.delay(subscriber)` fails (or, with pickle, sends
   a stale snapshot of the row). Even when it works, the worker gets the
   data as it was when the task was queued, possibly minutes earlier. Pass
   the id and load the row in the task.
