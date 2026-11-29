"""Tests for exercise 4.6-2.

Edit: ex_regex_2_expand.py::expand
"""

from ex_regex_2_expand import expand


def test_whole_words_any_case() -> None:
    shortcuts = {"brb": "be right back", "asap": "as soon as possible"}
    assert (
        expand("BRB, reply asap", shortcuts)
        == "be right back, reply as soon as possible"
    )
    assert expand("brbx and xasap", shortcuts) == "brbx and xasap"


def test_special_characters_are_literal() -> None:
    shortcuts = {"e.g.": "for example", "c++": "C plus plus"}
    assert expand("e.g. c++ code", shortcuts) == "for example C plus plus code"
    assert expand("eXgX", shortcuts) == "eXgX"


def test_empty_shortcuts() -> None:
    assert expand("anything", {}) == "anything"
