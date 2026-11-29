"""Lesson 10.6 · GraphQL in Python · exercise 1.

Check your work with: uv run course.py 10.6-1
"""

from graphql import GraphQLSchema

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
    """Build this schema code-first, with GraphQLObjectType and friends.

        type Book { id: ID!  title: String!  author: Author! }
        type Author { id: ID!  name: String!  books: [Book!]! }
        type Query { book(id: ID!): Book  books: [Book!]! }

    Resolve the data from AUTHORS and BOOKS above.

    - book(id) returns the book, or null (with no errors) for an unknown id.
    - books returns every book in BOOKS order.
    - Book.author looks the author up by "author_id".
    - Author.books lists that author's books in BOOKS order.
    """
    raise NotImplementedError("Your code here")
