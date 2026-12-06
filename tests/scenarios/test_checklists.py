"""The checklists feature's steps. A When is a request made through the CLI adapter (spec/adapters/cli.toml), running
checklists.py with --json, save one of `find`, which no command requests by itself: it calls the operation. A Then
reads its response envelope or what the program kept in checklists.json."""
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

PROGRAM = pathlib.Path(__file__).parents[2] / "checklists.py"
_spec = importlib.util.spec_from_file_location("checklists", PROGRAM)
service = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(service)
scenarios("../../features/checklists.feature")


@pytest.fixture
def world(tmp_path):
    return {"dir": tmp_path, "checklists": [], "entries": [], "holds": {}, "apart": set()}


def checklists(world, *args):
    """Run one command of the program with --json and keep its response."""
    run = subprocess.run([sys.executable, str(PROGRAM), "--root", str(world["dir"]), "--json", *args],
                         capture_output=True, text=True, check=False)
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


@when(parsers.parse("the person makes a checklist {c} with a title"))
def make_with_title(world, c):
    checklists(world, "make", "--title", title(c))


@then(parsers.parse("the checklists service keeps the checklist {c}"))
def keeps_checklist(world, c):
    assert outcome(world) == "done"
    assert [k["title"] for k in saved(world)["checklists"]] == [title(c)]


@when(parsers.parse("the person makes a checklist {c} without a title"))
def make_without_title(world, c):
    checklists(world, "make")


@then("the checklists service refuses this request")
def refuses(world):
    assert outcome(world) == "refused"
    assert world["run"] is None or world["run"].returncode == 1


@then(parsers.parse("the checklists service names the {parameter:w}"))
def names(world, parameter):
    assert any("parameter:" + parameter in e["names"] for e in world["response"]["errors"])


def label(e):
    return "Entry " + e


def made(world):
    """Make the checklists the Givens name, in their order, before a request that reads them: c's id is its place."""
    for c in world["checklists"]:
        checklists(world, "make", "--title", title(c))


def ident(world, c):
    return str(world["checklists"].index(c) + 1) if c in world["checklists"] else UNKNOWN


def entries_of(world, c):
    return [e for e in saved(world)["entries"] if e["checklist"] == int(ident(world, c))]


@given(parsers.parse("an entry {e}"))
def an_entry(world, e):
    world["entries"].append(e)


@when(parsers.parse("the person adds an entry {e} to the checklist {c} with a label"))
def add_with_label(world, e, c):
    made(world)
    checklists(world, "add", ident(world, c), "--label", label(e))


@then(parsers.parse("the checklists service keeps the entry {e}"))
def keeps_entry(world, e):
    assert outcome(world) == "done"
    assert [k["label"] for k in saved(world)["entries"]] == [label(e)]


@when(parsers.parse("the person adds an entry {e} to the checklist {c} without a label"))
def add_without_label(world, e, c):
    made(world)
    checklists(world, "add", ident(world, c))


UNKNOWN = "99"  # the number of a checklist that is not kept


def kept(world):
    """Make the checklists and add the entries the Givens name before a request that reads them; an entry no named
    checklist holds goes on one more checklist. Returns each entry's id, its place in that order."""
    made(world)
    spare = None
    ids = {}
    for e in world["entries"]:
        holder = world["holds"].get(e)
        if holder is None and spare is None:
            spare = str(checklists(world, "make", "--title", "Other checklist")["content"]["id"])
        checklists(world, "add", ident(world, holder) if holder else spare, "--label", label(e))
        ids[e] = str(world["response"]["content"]["id"])
    return ids


@when(parsers.parse("the person ticks the entry {e} on the checklist {c}"))
def tick(world, e, c):
    if c in world["checklists"] and (c, e) not in world["apart"]:
        world["holds"].setdefault(e, c)
    world["ticked"] = {"entry": kept(world)[e], "checklist": ident(world, c)}
    checklists(world, "tick", world["ticked"]["checklist"], world["ticked"]["entry"])


@then(parsers.parse("the checklists service sets the status of the entry {e} to `{value}`"))
def sets_status(world, e, value):
    assert outcome(world) == "done"
    assert [k["status"] for k in saved(world)["entries"] if k["label"] == label(e)] == [value]


def returned(world, attribute):
    assert outcome(world) == "returned"
    content = world["response"]["content"]
    if isinstance(content, dict):
        content = content["entries"] if attribute == "label" else [content]
    return [k[attribute] for k in content]


@when("the person lists the checklists")
def list_checklists(world):
    made(world)
    checklists(world, "list")


@then(parsers.parse("the checklists service returns the checklist {c}"))
def returns_checklist(world, c):
    assert title(c) in returned(world, "title")


@given(parsers.parse("the checklist {c} holds the entry {e}"))
def holds(world, c, e):
    world["holds"][e] = c


@given(parsers.parse("the checklist {c} does not hold the entry {e}"))
def does_not_hold(world, c, e):
    assert world["holds"].get(e) != c
    world["apart"].add((c, e))


@when(parsers.parse("the person shows the checklist {c}"))
def show(world, c):
    kept(world)
    checklists(world, "show", ident(world, c))


@then(parsers.parse("the checklists service returns the entry {e}"))
def returns_entry(world, e):
    if "ticked" in world:
        assert outcome(world) == "done"
        content = world["response"]["content"]
        assert (content["label"], content["status"]) == (label(e), "ticked")
        assert {"entry": str(content["id"]), "checklist": str(content["checklist"])} == world["ticked"]
        return
    assert label(e) in returned(world, "label")


@then(parsers.parse("the checklists service does not return the entry {e}"))
def does_not_return_entry(world, e):
    assert label(e) not in returned(world, "label")


@then(parsers.parse("the checklists service names the entry {e}"))
def names_entry(world, e):
    assert any("entry:" + world["ticked"]["entry"] in r["names"] for r in world["response"]["errors"])


@given(parsers.parse("the checklist {c} does not exist"))
def does_not_exist(world, c):
    world["checklists"].remove(c)


@given(parsers.parse("the checklist {c} exists"))
def checklist_exists(world, c):
    assert c in world["checklists"]    # the request under test makes it again, with the same title


@then(parsers.parse("the checklists service names the checklist {c}"))
def names_checklist(world, c):
    name = f"{ident(world, c)} {title(c)}" if c in world["checklists"] else world.get("sought", UNKNOWN)
    assert any("checklist:" + name in r["names"] for r in world["response"]["errors"])


@given(parsers.parse("the {kind:w} `{name}` holds:"))
def held(world, kind, name, docstring):
    """The example data of a group's `given` block: the attributes of the checklist or entry it names."""
    world.setdefault("held", {})[name] = json.loads(docstring)


@given(parsers.parse("the checklist {c} does not conform to the checklist form"))
def checklist_of_blank_title(world, c):
    world["checklists"].remove(c)      # the request under test makes it, with the title its `given` block holds
    world["blank"] = c


@when(parsers.parse("the person makes the checklist {c} with a title"))
def make_that_checklist(world, c):
    made(world)
    checklists(world, "make", "--title", world["held"][c]["title"] if world.get("blank") == c else title(c))


@given(parsers.parse("the entry {e} does not conform to the entry form"))
def entry_of_blank_label(world, e):
    world["entries"].remove(e)         # the request under test adds it, with the label its `given` block holds
    world["blank"] = e


@when(parsers.parse("the person adds the entry {e} to the checklist {c} with a label"))
def add_that_entry(world, e, c):
    made(world)
    checklists(world, "add", ident(world, c), "--label",
               world["held"][e]["label"] if world.get("blank") == e else label(e))


@then(parsers.parse("the checklists service returns the title of the checklist {c}"))
def returns_title(world, c):
    content = world["response"]["content"]
    shown = content["title"] if outcome(world) == "returned" else content["checklist_title"]
    assert shown == title(c)


@when(parsers.parse("the person finds the checklist {c} with a title"))
def find(world, c):
    made(world)
    if "duplicates" in world:          # as an earlier release kept them: make refuses a title in use
        store = saved(world)
        for checklist in store["checklists"]:
            checklist["title"] = title(c)
        (world["dir"] / "checklists.json").write_text(json.dumps(store))
    world["sought"] = title(c)
    world["run"] = None                # no command: the operation's own response
    world["response"] = service.find(service.load(world["dir"]), title(c))


@given(parsers.parse("the checklist {c} duplicates the checklist {d}"))
def duplicates(world, c, d):
    assert {c, d} <= set(world["checklists"])
    world["duplicates"] = (c, d)
