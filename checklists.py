#!/usr/bin/env python3
"""checklists: the CLI adapter of the checklists service (spec/adapters/cli.toml). Each command is a request of one
operation: `checklists make --title T`, `checklists add C --label L`, `checklists tick C E`, `checklists list`
and `checklists show C`, where C is a checklist's number and E an entry's number on its checklist, counted from 1 on
each. The checklists and their entries are kept in checklists.json under --root. Every response is an envelope
(outcome, content, errors, notices): printed as one JSON object under --json, else as text; a refusal exits 1 and names
what is missing."""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

OPTIONS = {"title": "--title", "label": "--label"}


class DamagedStore(Exception):
    """checklists.json does not read as a store."""


def kept_whole(record, **kinds):
    """Whether the record is an object with a value of its kind for each name."""
    return isinstance(record, dict) and all(type(record.get(name)) is kind for name, kind in kinds.items())


def is_store(store):
    return (kept_whole(store, checklists=list, entries=list)
            and all(kept_whole(c, id=int, title=str) for c in store["checklists"])
            and all(kept_whole(e, id=int, checklist=int, label=str, status=str) and e["status"] in ("open", "ticked")
                    for e in store["entries"]))


def load(root):
    try:
        store = json.loads((Path(root) / "checklists.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"checklists": [], "entries": []}
    except (OSError, ValueError, RecursionError) as error:
        raise DamagedStore from error
    if not is_store(store):
        raise DamagedStore
    return numbered(store)


def numbered(store):
    """The store with each entry's id its place on its checklist, from 1: a file of v0.1.0 numbers the entries of all
    its checklists together."""
    count = {}
    for entry in store["entries"]:
        entry["id"] = count[entry["checklist"]] = count.get(entry["checklist"], 0) + 1
    return store


def save(root, store):
    """Write the store to a temporary file in the folder of checklists.json and rename it over the old one, so that a
    write cut short leaves the old one whole."""
    path = (Path(root) / "checklists.json").resolve()
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        with temporary.open("w", encoding="utf-8") as file:
            file.write(json.dumps(store, indent=1) + "\n")
            file.flush()
            os.fsync(file.fileno())
        if path.exists():
            shutil.copymode(path, temporary)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def done(content):
    return {"outcome": "done", "content": content, "errors": [], "notices": []}


def returned(content):
    return {"outcome": "returned", "content": content, "errors": [], "notices": []}


def refused(reason, parameter):
    return {"outcome": "refused", "content": None, "notices": [],
            "errors": [{"reason": reason, "names": ["parameter:" + parameter]}]}


def blank(value):
    """Whether a title or a label is missing or has no character that is not a space (the checklist and entry forms)."""
    return not (value or "").strip(" ")


def unknown(reason, name):
    """A refusal of a request that names a checklist or an entry the store does not keep, as `checklist:1`."""
    return {"outcome": "refused", "content": None, "notices": [], "errors": [{"reason": reason, "names": [name]}]}


def make(store, args):
    if blank(args.title):
        return refused("no title", "title")
    checklist = {"id": len(store["checklists"]) + 1, "title": args.title}
    store["checklists"].append(checklist)
    return done(checklist)


def find(store, kind, number):
    return next((k for k in store[kind] if k["id"] == number), None)


def held(store, checklist):
    """The entries the checklist of this id holds, in their order."""
    return [e for e in store["entries"] if e["checklist"] == checklist]


def broken(reason, name):
    """A request the store cannot answer."""
    return {"outcome": "broken", "content": None, "notices": [], "errors": [{"reason": reason, "names": [name]}]}


def add(store, args):
    absent = unknown("checklist that does not exist", f"checklist:{args.checklist}")
    known = find(store, "checklists", args.checklist) is not None
    if blank(args.label):
        response = refused("no label", "label")
        if args.label is not None and not known:
            response["errors"] += absent["errors"]
        return response
    if not known:
        return absent
    entry = {"id": len(held(store, args.checklist)) + 1, "checklist": args.checklist, "label": args.label,
             "status": "open"}
    store["entries"].append(entry)
    return done(entry)


def tick(store, args):
    if find(store, "checklists", args.checklist) is None:
        return unknown("checklist that does not exist", f"checklist:{args.checklist}")
    entry = next((e for e in held(store, args.checklist) if e["id"] == args.entry), None)
    if entry is None:
        return unknown("entry that the checklist does not hold", f"entry:{args.entry}")
    entry["status"] = "ticked"
    return done(entry)


def listing(store, args):
    return returned(store["checklists"])


def show(store, args):
    if find(store, "checklists", args.checklist) is None:
        return unknown("checklist that does not exist", f"checklist:{args.checklist}")
    return returned(held(store, args.checklist))


def text(item):
    """A checklist as its number and title, an entry as its number on its checklist, its box and its label."""
    if "title" in item:
        return f"{item['id']} {item['title']}"
    box = "x" if item["status"] == "ticked" else " "
    return f"{item['id']} [{box}] {item['label']}"


def render(response, as_json):
    """Print the response and give its exit code: 0 for an answer, 1 for a refusal or a broken request."""
    if as_json:
        print(json.dumps(response, indent=1))
    else:
        for error in response["errors"]:
            names = ", ".join(OPTIONS.get(n.split(":", 1)[1], n) for n in error["names"])
            print(f"checklists: {response['outcome']} ({error['reason']}): {names}", file=sys.stderr)
        if response["outcome"] == "done":
            content = response["content"]
            on = f" (checklist {content['checklist']})" if "checklist" in content else ""
            print(text(content) + on)
        if response["outcome"] == "returned":
            for item in response["content"]:
                print(text(item))
    return 1 if response["errors"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="checklists")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("make").add_argument("--title")
    adding = sub.add_parser("add")
    adding.add_argument("checklist", type=int)
    adding.add_argument("--label")
    ticking = sub.add_parser("tick")
    ticking.add_argument("checklist", type=int)
    ticking.add_argument("entry", type=int)
    sub.add_parser("list")
    sub.add_parser("show").add_argument("checklist", type=int)
    args = parser.parse_args(argv)
    try:
        store = load(args.root)
    except DamagedStore:
        return render(broken("damaged store", "file:checklists.json"), args.json)
    response = {"make": make, "add": add, "tick": tick, "list": listing, "show": show}[args.command](store, args)
    if response["outcome"] == "done":
        save(args.root, store)
    return render(response, args.json)


if __name__ == "__main__":
    sys.exit(main())
