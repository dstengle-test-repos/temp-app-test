"""The checklists feature's steps. A When is a request made through the CLI adapter (spec/adapters/cli.toml), running
checklists.py with --json; a Then reads its response envelope or what the program kept in checklists.json."""
import json
import pathlib
import subprocess
import sys

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

PROGRAM = pathlib.Path(__file__).parents[2] / "checklists.py"
scenarios("../../features/checklists.feature")


@pytest.fixture
def world(tmp_path):
    return {"dir": tmp_path, "checklists": [], "entries": [], "holds": {}}


def checklists(world, *args):
    """Run one command of the program with --json and keep its response."""
    run = subprocess.run([sys.executable, str(PROGRAM), "--root", str(world["dir"]), "--json", *args],
                         capture_output=True, text=True)
    world["run"] = run
    try:
        world["response"] = json.loads(run.stdout)
    except ValueError:
        world["response"] = {}
    return world["response"]


def saved(world):
    path = world["dir"] / "checklists.json"
    return json.loads(path.read_text()) if path.exists() else {"checklists": [], "entries": []}


def title(c):
    return "Checklist " + c


def outcome(world):
    return world["response"].get("outcome")


@given(parsers.parse("a checklist {c}"))
def a_checklist(world, c):
    world["checklists"].append(c)


@when(parsers.parse("the person makes the checklist {c} with a title"))
def make_with_title(world, c):
    checklists(world, "make", "--title", title(c))


@then(parsers.parse("the checklists service keeps the checklist {c}"))
def keeps_checklist(world, c):
    assert outcome(world) == "done"
    assert [k["title"] for k in saved(world)["checklists"]] == [title(c)]


@when(parsers.parse("the person makes the checklist {c} without a title"))
def make_without_title(world, c):
    checklists(world, "make")


@then("the checklists service refuses this request")
def refuses(world):
    assert world["run"].returncode == 1 and outcome(world) == "refused"


@then(parsers.parse("the checklists service names the {parameter}"))
def names(world, parameter):
    assert any("parameter:" + parameter in e["names"] for e in world["response"]["errors"])
