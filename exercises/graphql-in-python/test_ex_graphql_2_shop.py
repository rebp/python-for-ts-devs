"""Tests for exercise 10.6-2.

Edit: ex_graphql_2_shop.py::build_shop_schema
"""

from ex_graphql_2_shop import build_shop_schema
from graphql import graphql_sync

ADD = """
mutation ($input: ProductInput!) {
  addProduct(input: $input) { id name price }
}
"""


def test_add_and_list() -> None:
    store: list[dict] = []
    schema = build_shop_schema(store)
    result = graphql_sync(
        schema, ADD, variable_values={"input": {"name": " Mug ", "price": 9.5}}
    )
    assert result.errors is None
    assert result.data == {"addProduct": {"id": "1", "name": "Mug", "price": 9.5}}
    listed = graphql_sync(schema, "{ products { id name } }")
    assert listed.errors is None
    assert listed.data == {"products": [{"id": "1", "name": "Mug"}]}


def test_bad_input_gives_coded_error() -> None:
    store: list[dict] = []
    schema = build_shop_schema(store)
    for bad in [{"name": "Mug", "price": 0}, {"name": "  ", "price": 3.0}]:
        result = graphql_sync(schema, ADD, variable_values={"input": bad})
        assert result.data is None, bad
        assert result.errors and len(result.errors) == 1, bad
        error = result.errors[0]
        assert error.extensions == {"code": "BAD_USER_INPUT"}, bad
        assert error.path == ["addProduct"], bad
    assert store == []


def test_schema_has_query_and_mutation() -> None:
    schema = build_shop_schema([])
    assert schema.query_type is not None
    assert schema.mutation_type is not None
    assert "ProductInput" in schema.type_map
