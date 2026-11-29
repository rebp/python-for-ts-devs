"""Lesson 11.3 · Django REST Framework · exercise 2.

Check your work with: uv run course.py 11.3-2

The Post model is done. Build a /posts/ API for it:

- PostSerializer (ModelSerializer): fields id, title, body, owner,
  published. owner is the owner's username, read-only (use source=).
  id and published are read-only.
- IsOwnerOrReadOnly (BasePermission): anyone may read (safe methods);
  only the post's owner may change, delete or publish it.
- PostPagination (LimitOffsetPagination): default_limit 10, max_limit 50.
- PostViewSet (ModelViewSet): needs an authenticated user and
  IsOwnerOrReadOnly, uses PostPagination, and:
  - get_queryset(): all posts with their owner loaded in the same query
    (select_related); ?owner=<username> keeps that user's posts and
    ?published=true keeps published ones.
  - creating a post sets owner to the request's user.
  - POST /posts/<id>/publish/ sets published to True and returns the
    serialized post. Only the owner may do it.
- router: a DefaultRouter with the viewset registered at "posts"
  (basename "post"), and urlpatterns = router.urls.
"""

from typing import Any

from django.conf import settings
from django.db import models
from rest_framework import permissions, serializers, viewsets
from rest_framework.pagination import LimitOffsetPagination


class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField(blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
    )
    published = models.BooleanField(default=False)

    class Meta:
        app_label = "drf_2"
        ordering = ("id",)


class PostSerializer(serializers.ModelSerializer):
    pass  # Your code here


class IsOwnerOrReadOnly(permissions.BasePermission):
    pass  # Your code here


class PostPagination(LimitOffsetPagination):
    pass  # Your code here


class PostViewSet(viewsets.ModelViewSet):
    pass  # Your code here


urlpatterns: list[Any] = []  # Your code here: a DefaultRouter's urls
