"""Reference solution for exercise 10.6-1."""

from typing import Any

from graphql import (
    GraphQLArgument,
    GraphQLField,
    GraphQLID,
    GraphQLList,
    GraphQLNonNull,
    GraphQLObjectType,
    GraphQLSchema,
    GraphQLString,
)

AUTHORS = {
    "a1": {"id": "a1", "name": "Ada Writer"},
    "a2": {"id": "a2", "name": "Ben Author"},
}
BOOKS = {
    "b1": {"id": "b1", "title": "Learning GraphQL", "author_id": "a1"},
    "b2": {"id": "b2", "title": "Python Basics", "author_id": "a1"},
    "b3": {"id": "b3", "title": "Typed Data", "author_id": "a2"},
}


def build_library_schema() -> GraphQLSchema:
    """Build the library schema code-first."""
    author_type: GraphQLObjectType
    book_type = GraphQLObjectType(
        "Book",
        lambda: {
            "id": GraphQLField(GraphQLNonNull(GraphQLID)),
            "title": GraphQLField(GraphQLNonNull(GraphQLString)),
            "author": GraphQLField(
                GraphQLNonNull(author_type),
                resolve=lambda book, info: AUTHORS[book["author_id"]],
            ),
        },
    )
    author_type = GraphQLObjectType(
        "Author",
        lambda: {
            "id": GraphQLField(GraphQLNonNull(GraphQLID)),
            "name": GraphQLField(GraphQLNonNull(GraphQLString)),
            "books": GraphQLField(
                GraphQLNonNull(GraphQLList(GraphQLNonNull(book_type))),
                resolve=lambda author, info: [
                    b for b in BOOKS.values() if b["author_id"] == author["id"]
                ],
            ),
        },
    )

    def resolve_book(_root: Any, _info: Any, id: str) -> dict | None:
        return BOOKS.get(id)

    query = GraphQLObjectType(
        "Query",
        {
            "book": GraphQLField(
                book_type,
                args={"id": GraphQLArgument(GraphQLNonNull(GraphQLID))},
                resolve=resolve_book,
            ),
            "books": GraphQLField(
                GraphQLNonNull(GraphQLList(GraphQLNonNull(book_type))),
                resolve=lambda _root, _info: list(BOOKS.values()),
            ),
        },
    )
    return GraphQLSchema(query=query)
