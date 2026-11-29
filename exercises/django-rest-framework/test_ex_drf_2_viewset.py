"""Tests for exercise 11.3-2.

Edit: ex_drf_2_viewset.py
"""

from typing import Any

import pytest
from django.contrib.auth.models import User
from ex_drf_2_viewset import Post
from rest_framework.test import APIClient

from course_django import count_queries, model_tables

tables = model_tables(Post)
pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def urls(settings: Any) -> None:
    settings.ROOT_URLCONF = "ex_drf_2_viewset"


@pytest.fixture
def ada() -> User:
    return User.objects.create_user("ada", password="x")


@pytest.fixture
def grace() -> User:
    return User.objects.create_user("grace", password="x")


def client_for(user: User | None) -> APIClient:
    client = APIClient()
    if user is not None:
        client.force_authenticate(user=user)
    return client


def test_anonymous_gets_401_or_403() -> None:
    response = APIClient().get("/posts/")
    assert response.status_code in (401, 403)


def test_create_sets_owner(ada: User) -> None:
    response = client_for(ada).post(
        "/posts/",
        {"title": "Hello", "body": "First", "owner": "grace", "published": True},
        format="json",
    )
    assert response.status_code == 201, response.content
    data = response.json()
    assert data == {
        "id": data["id"],
        "title": "Hello",
        "body": "First",
        "owner": "ada",
        "published": False,
    }
    assert Post.objects.get(pk=data["id"]).owner == ada


def test_invalid_payload_is_400(ada: User) -> None:
    response = client_for(ada).post("/posts/", {"body": "x"}, format="json")
    assert response.status_code == 400
    assert "title" in response.json()


def test_list_is_paginated_and_filtered(ada: User, grace: User) -> None:
    for n in range(3):
        Post.objects.create(title=f"Ada {n}", owner=ada, published=n == 0)
    Post.objects.create(title="Grace", owner=grace, published=True)
    client = client_for(grace)

    page = client.get("/posts/?limit=2").json()
    assert page["count"] == 4
    assert [p["title"] for p in page["results"]] == ["Ada 0", "Ada 1"]
    assert page["next"] is not None

    mine = client.get("/posts/?owner=ada").json()
    assert [p["title"] for p in mine["results"]] == ["Ada 0", "Ada 1", "Ada 2"]

    published = client.get("/posts/?published=true").json()
    assert [p["title"] for p in published["results"]] == ["Ada 0", "Grace"]

    assert client.get("/posts/?limit=500").json()["count"] == 4


def test_list_loads_owners_in_one_query(ada: User, grace: User) -> None:
    for n in range(5):
        Post.objects.create(title=f"P{n}", owner=ada if n % 2 else grace)
    client = client_for(ada)
    with count_queries() as queries:
        response = client.get("/posts/")
    assert response.status_code == 200
    assert len(queries) == 2  # COUNT(*) for pagination + one SELECT with a JOIN


def test_anyone_authenticated_reads_only_owner_writes(ada: User, grace: User) -> None:
    post = Post.objects.create(title="Mine", owner=ada)
    url = f"/posts/{post.pk}/"
    assert client_for(grace).get(url).status_code == 200
    assert (
        client_for(grace).patch(url, {"title": "No"}, format="json").status_code == 403
    )
    assert client_for(grace).delete(url).status_code == 403
    response = client_for(ada).patch(url, {"title": "Yes"}, format="json")
    assert response.status_code == 200
    assert response.json()["title"] == "Yes"
    assert client_for(ada).delete(url).status_code == 204
    assert client_for(ada).get(url).status_code == 404


def test_publish_action(ada: User, grace: User) -> None:
    post = Post.objects.create(title="Draft", owner=ada)
    url = f"/posts/{post.pk}/publish/"
    assert client_for(grace).post(url).status_code == 403
    response = client_for(ada).post(url)
    assert response.status_code == 200
    assert response.json()["published"] is True
    post.refresh_from_db()
    assert post.published is True
    assert client_for(ada).post("/posts/9999/publish/").status_code == 404
