"""Tests for exercise 10.6-1.

Edit: ex_graphql_1_library.py::build_library_schema
"""

from ex_graphql_1_library import build_library_schema
from graphql import graphql_sync, print_schema


def run(source: str, variables: dict | None = None) -> object:
    return graphql_sync(build_library_schema(), source, variable_values=variables)


def test_schema_shape() -> None:
    sdl = print_schema(build_library_schema())
    assert "book(id: ID!): Book\n" in sdl
    assert "books: [Book!]!" in sdl
    assert "author: Author!" in sdl


def test_book_with_nested_author() -> None:
    result = run(
        "query ($id: ID!) { book(id: $id) { title author { name books { id } } } }",
        {"id": "b1"},
    )
    assert result.errors is None
    assert result.data == {
        "book": {
            "title": "Learning GraphQL",
            "author": {"name": "Ada Writer", "books": [{"id": "b1"}, {"id": "b2"}]},
        }
    }


def test_unknown_id_is_null_without_errors() -> None:
    result = run('{ book(id: "nope") { title } }')
    assert result.errors is None
    assert result.data == {"book": None}


def test_all_books() -> None:
    result = run("{ books { id author { id } } }")
    assert result.errors is None
    assert result.data == {
        "books": [
            {"id": "b1", "author": {"id": "a1"}},
            {"id": "b2", "author": {"id": "a1"}},
            {"id": "b3", "author": {"id": "a2"}},
        ]
    }


def test_missing_argument_is_a_validation_error() -> None:
    result = run("{ book { title } }")
    assert result.data is None
    assert result.errors
