"""Lesson 10.6 · GraphQL in Python · exercise 2.

Check your work with: uv run course.py 10.6-2
"""

from graphql import GraphQLSchema

BASE_SDL = """
type Product {
  id: ID!
  name: String!
  price: Float!
}

type Query {
  products: [Product!]!
}
"""

EXTENSION_SDL = """
input ProductInput {
  name: String!
  price: Float!
}

type Mutation {
  addProduct(input: ProductInput!): Product!
}

extend schema {
  mutation: Mutation
}
"""


def build_shop_schema(store: list[dict]) -> GraphQLSchema:
    """Build a shop schema from SDL, extend it, and attach resolvers.

    - Build BASE_SDL with build_schema. Query.products returns `store`.
    - Add EXTENSION_SDL with extend_schema(schema, parse(...)).
    - Mutation.addProduct strips the name, appends
      {"id": str(len(store) + 1), "name": ..., "price": ...} to `store`
      and returns it.
    - An empty name or a price <= 0 raises a GraphQLError with
      extensions={"code": "BAD_USER_INPUT"} and leaves `store` unchanged.
    """
    raise NotImplementedError("Your code here")
