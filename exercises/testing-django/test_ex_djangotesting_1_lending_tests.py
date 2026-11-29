"""Tests for exercise 11.4-1.

Edit: ex_djangotesting_1_lending_tests.py::

Your tests run in a separate pytest process, like the checks in lesson 7.1.
`run_learner_tests` in course_helpers.py skips conftest files, and Django
needs one to be configured, so this file has its own runner: it copies your
test file into a temporary folder next to a conftest.py that calls
`course_django.setup()`, then runs it against lending.py and against broken
copies of it.
"""

import ast
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

LEARNER_FILE = "ex_djangotesting_1_lending_tests.py"
ROOT = Path(__file__).resolve().parents[2]

MODELS = """
import datetime as dt

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        app_label = "djangotesting_1"


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")

    class Meta:
        app_label = "djangotesting_1"


class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="loans")
    member = models.CharField(max_length=100)
    due = models.DateField()
    returned = models.BooleanField(default=False)

    class Meta:
        app_label = "djangotesting_1"
        ordering = ("due", "id")
"""

FORMAT = """
    return [
        f"{loan.book.title} by {loan.book.author.name} ({loan.member})"
        for loan in loans
    ]
"""

BROKEN = {
    "counts a loan due today as overdue": MODELS
    + """
def overdue_loans(today):
    loans = Loan.objects.filter(returned=False, due__lte=today).select_related(
        "book__author"
    )
"""
    + FORMAT,
    "lists returned loans": MODELS
    + """
def overdue_loans(today):
    loans = Loan.objects.filter(due__lt=today).select_related("book__author")
"""
    + FORMAT,
    "runs one query per loan (N+1)": MODELS
    + """
def overdue_loans(today):
    loans = Loan.objects.filter(returned=False, due__lt=today)
"""
    + FORMAT,
}


def run_django_learner_tests(
    lesson_dir: Path, tmp_path: Path, broken_lending: str | None = None
) -> tuple[bool, str]:
    """Run the learner's test file in its own pytest process with Django set up."""
    (tmp_path / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    (tmp_path / "conftest.py").write_text(
        "import course_django\n\ncourse_django.setup()\n", encoding="utf-8"
    )
    shutil.copy(lesson_dir / LEARNER_FILE, tmp_path / LEARNER_FILE)
    search_path = [str(lesson_dir), str(ROOT)]
    if broken_lending is not None:
        override = tmp_path / "override"
        override.mkdir()
        (override / "lending.py").write_text(broken_lending, encoding="utf-8")
        search_path.insert(0, str(override))
    env = {
        **os.environ,
        "PYTHONPATH": os.pathsep.join(search_path),
        "PYTHONUTF8": "1",
    }
    env.pop("DJANGO_SETTINGS_MODULE", None)
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            LEARNER_FILE,
            "-c",
            "pytest.ini",
            "--rootdir",
            str(tmp_path),
            "-p",
            "no:cacheprovider",
            "-q",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        cwd=tmp_path,
        timeout=120,
        check=False,
    )
    return result.returncode == 0, result.stdout + result.stderr


@pytest.fixture(scope="module")
def working_run(
    lesson_dir: Path, tmp_path_factory: pytest.TempPathFactory
) -> tuple[bool, str]:
    return run_django_learner_tests(lesson_dir, tmp_path_factory.mktemp("ok"))


def test_uses_parametrize_and_query_count(lesson_dir: Path) -> None:
    source = (lesson_dir / LEARNER_FILE).read_text(encoding="utf-8")
    tree = ast.parse(source)
    decorators = [
        ast.unparse(d)
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
        for d in node.decorator_list
    ]
    assert any("parametrize" in d for d in decorators), "use @pytest.mark.parametrize"
    assert any("fixture" in d for d in decorators), "write at least one fixture"
    assert "django_assert_num_queries" in source, "use django_assert_num_queries"


def test_your_tests_pass_against_the_working_code(
    working_run: tuple[bool, str],
) -> None:
    passed, output = working_run
    assert passed, "your tests fail against lending.py:\n" + output
    match = re.search(r"(\d+) passed", output)
    assert match and int(match.group(1)) >= 3, "write at least three test cases"


@pytest.mark.parametrize("bug", list(BROKEN))
def test_your_tests_catch_a_broken_version(
    bug: str, lesson_dir: Path, tmp_path: Path, working_run: tuple[bool, str]
) -> None:
    assert working_run[0], "first make your tests pass against lending.py"
    passed, _ = run_django_learner_tests(lesson_dir, tmp_path, BROKEN[bug])
    assert not passed, (
        f"your tests still pass when overdue_loans {bug}. Add a case that catches it."
    )
