"""Reference solution for exercise 10.6-2."""

from typing import Any

from graphql import GraphQLError, GraphQLSchema, build_schema, extend_schema, parse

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
    """Build the base schema, extend it with the mutation and attach resolvers."""
    schema = build_schema(BASE_SDL)
    schema.query_type.fields["products"].resolve = lambda _root, _info: store
    schema = extend_schema(schema, parse(EXTENSION_SDL))

    def add_product(_root: Any, _info: Any, input: dict) -> dict:
        name = input["name"].strip()
        if not name:
            raise GraphQLError(
                "name must not be empty", extensions={"code": "BAD_USER_INPUT"}
            )
        if input["price"] <= 0:
            raise GraphQLError(
                "price must be greater than 0", extensions={"code": "BAD_USER_INPUT"}
            )
        product = {"id": str(len(store) + 1), "name": name, "price": input["price"]}
        store.append(product)
        return product

    schema.mutation_type.fields["addProduct"].resolve = add_product
    return schema
