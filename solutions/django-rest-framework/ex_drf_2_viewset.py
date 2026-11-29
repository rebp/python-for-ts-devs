"""Reference solution for exercise 11.3-2."""

from typing import Any

from django.conf import settings
from django.db import models
from django.db.models import QuerySet
from rest_framework import permissions, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.routers import DefaultRouter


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
    owner = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Post
        fields = ("id", "title", "body", "owner", "published")
        read_only_fields = ("id", "published")


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request: Request, view: Any, obj: Post) -> bool:
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user


class PostPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 50


class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = (permissions.IsAuthenticated, IsOwnerOrReadOnly)
    pagination_class = PostPagination

    def get_queryset(self) -> QuerySet[Post]:
        posts = Post.objects.select_related("owner")
        owner = self.request.query_params.get("owner")
        if owner:
            posts = posts.filter(owner__username=owner)
        if self.request.query_params.get("published") == "true":
            posts = posts.filter(published=True)
        return posts

    def perform_create(self, serializer: PostSerializer) -> None:
        serializer.save(owner=self.request.user)

    @action(detail=True, methods=["post"])
    def publish(self, request: Request, pk: str | None = None) -> Response:
        post = self.get_object()
        post.published = True
        post.save(update_fields=["published"])
        return Response(self.get_serializer(post).data)


router = DefaultRouter()
router.register("posts", PostViewSet, basename="post")
urlpatterns = router.urls
