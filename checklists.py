#!/usr/bin/env python3
"""checklists: the CLI adapter of the checklists service (spec/adapters/cli.toml). Each command is a request of one
operation: `checklists make --title T`, `checklists add C --label L`, `checklists tick C E`, `checklists list`
and `checklists show C`, where C is a checklist's id or title (digits only are an id) and E an entry's number on its
checklist, counted from 1 on each. A response shows a checklist's title wherever it shows its id. The checklists and
their entries are kept in checklists.json in the set place (see `place`), or under --root. Every response is an envelope (outcome, content, errors,
notices): printed as one JSON object under --json, else as text; a refusal exits 1 and names what is missing."""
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
    write cut short leaves the old one whole. The temporary file is made with the old one's mode (a new store's under
    the umask), so a private store is never readable by others, not even while it is written."""
    path = (Path(root) / "checklists.json").resolve()
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o666
    try:
        temporary.unlink(missing_ok=True)
        descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
        with open(descriptor, "w", encoding="utf-8") as file:
            file.write(json.dumps(store, indent=1) + "\n")
            file.flush()
            os.fsync(file.fileno())
        if path.exists():
            shutil.copymode(path, temporary)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def read_only(root):
    """Whether checklists.json exists and the user cannot write it: a save would replace a file made read-only."""
    path = Path(root) / "checklists.json"
    return path.exists() and not os.access(path, os.W_OK)


def place(root):
    """The folder of checklists.json: --root where given, else $XDG_DATA_HOME/checklists, or
    ~/.local/share/checklists when XDG_DATA_HOME is unset or empty, made when missing. Without --root, a
    checklists.json in the current folder is moved to the set place once, when the set place has none, with a notice
    on stderr; one already in the set place is never overwritten."""
    if root is not None:
        return Path(root)
    data = os.environ.get("XDG_DATA_HOME") or str(Path.home() / ".local" / "share")
    folder = Path(data) / "checklists"
    folder.mkdir(parents=True, exist_ok=True)
    kept, here = folder / "checklists.json", Path("checklists.json")
    if here.is_file() and not kept.exists() and here.resolve() != kept.resolve():
        shutil.move(str(here), str(kept))
        print(f"checklists: moved {here.resolve()} to {kept}", file=sys.stderr)
    return folder


def done(content):
    return {"outcome": "done", "content": content, "errors": [], "notices": []}


def returned(content):
    return {"outcome": "returned", "content": content, "errors": [], "notices": []}


def refused(reason, parameter):
    return {"outcome": "refused", "content": None, "notices": [],
            "errors": [{"reason": reason, "names": ["parameter:" + parameter]}]}


def blank(value):
    """Whether a title or a label is missing or has no character that is not whitespace (a space, a tab, a newline or
    another blank character: the checklist and entry forms)."""
    return not (value or "").strip()


def unknown(reason, name):
    """A refusal of a request that names a checklist or an entry the store does not keep, as `checklist:1`."""
    return {"outcome": "refused", "content": None, "notices": [], "errors": [{"reason": reason, "names": [name]}]}


def named(checklist):
    """A checklist as its id and title: the one way the program shows which checklist it is."""
    return f"{checklist['id']} {checklist['title']}"


def shown(checklist, entry):
    """An entry as a response returns it: with the title of the checklist that holds it beside that checklist's id."""
    return {**entry, "checklist_title": checklist["title"]}


def titled(store, title):
    """The checklists of a title: one at most, save in a store an earlier release of the program kept."""
    return [c for c in store["checklists"] if c["title"] == title]


def find(store, title):
    """The operation that looks a checklist up by its title. No command requests it: a command's checklist argument
    does. A title that an old store gives to several checklists is refused, asking for the id."""
    matches = titled(store, title)
    if not matches:
        return unknown("checklist that does not exist", f"checklist:{title}")
    if len(matches) > 1:
        return unfit("title of several checklists", matches, ["parameter:title"], ["give the checklist's id"])
    return returned(matches[0])


def resolve(store, argument):
    """The checklist a command's checklist argument names, and the refusal when it names none. An argument of digits
    only is an id, the one rule of the command line's own; any other is a title, and is answered by `find`."""
    if not (argument.isascii() and argument.isdigit()):
        response = find(store, argument)
        return (response["content"], None) if response["outcome"] == "returned" else (None, response)
    number = argument.lstrip("0") or "0"
    checklist = next((c for c in store["checklists"] if str(c["id"]) == number), None)
    if checklist is None:
        return None, unknown("checklist that does not exist", f"checklist:{argument}")
    return checklist, None


def unfit(reason, checklists, names=(), notices=()):
    """A refusal of a request for the checklists the store keeps, each named as `checklist:1 Groceries`, after any
    other names."""
    return {"outcome": "refused", "content": None, "notices": list(notices),
            "errors": [{"reason": reason, "names": [*names, *("checklist:" + named(c) for c in checklists)]}]}


def make(store, args):
    if blank(args.title):
        return refused("no title", "title")
    kept = titled(store, args.title)
    if kept:
        return unfit("checklist that exists", kept)
    checklist = {"id": len(store["checklists"]) + 1, "title": args.title}
    store["checklists"].append(checklist)
    return done(checklist)


def held(store, checklist):
    """The entries the checklist of this id holds, in their order."""
    return [e for e in store["entries"] if e["checklist"] == checklist]


def broken(reason, name):
    """A request the store cannot answer."""
    return {"outcome": "broken", "content": None, "notices": [], "errors": [{"reason": reason, "names": [name]}]}


def add(store, args):
    checklist, refusal = resolve(store, args.checklist)
    if blank(args.label):
        response = refused("no label", "label")
        if args.label is not None and refusal:
            response["errors"] += refusal["errors"]
            response["notices"] += refusal["notices"]
        return response
    if refusal:
        return refusal
    entry = {"id": len(held(store, checklist["id"])) + 1, "checklist": checklist["id"], "label": args.label,
             "status": "open"}
    store["entries"].append(entry)
    return done(shown(checklist, entry))


def tick(store, args):
    checklist, refusal = resolve(store, args.checklist)
    if refusal:
        return refusal
    entry = next((e for e in held(store, checklist["id"]) if e["id"] == args.entry), None)
    if entry is None:
        return unknown("entry that the checklist does not hold", f"entry:{args.entry}")
    entry["status"] = "ticked"
    return done(shown(checklist, entry))


def listing(store, args):
    return returned(store["checklists"])


def show(store, args):
    checklist, refusal = resolve(store, args.checklist)
    if refusal:
        return refusal
    return returned({**checklist, "entries": [shown(checklist, e) for e in held(store, checklist["id"])]})


def line(entry):
    """An entry as its number on its checklist, its box and its label."""
    box = "x" if entry["status"] == "ticked" else " "
    return f"{entry['id']} [{box}] {entry['label']}"


def lines(content):
    """A response's content as text: a checklist as its id and title, with the entries it is shown with below it, and
    an entry returned by itself with the checklist that holds it."""
    if content is None:
        return []
    if isinstance(content, list):
        return [named(c) for c in content]
    if "label" in content:
        holder = {"id": content["checklist"], "title": content["checklist_title"]}
        return [f"{line(content)} ({named(holder)})"]
    return [named(content), *(line(e) for e in content.get("entries", []))]


def parameter(name, args):
    """A name in a response as text: one of a parameter as the command's option for it, where it has one."""
    kind, _, value = name.partition(":")
    if kind != "parameter":
        return name
    return OPTIONS[value] if value in OPTIONS and hasattr(args, value) else value


def render(response, args):
    """Print the response and give its exit code: 0 for an answer, 1 for a refusal or a broken request."""
    if args.json:
        print(json.dumps(response, indent=1))
    else:
        for error in response["errors"]:
            names = ", ".join(parameter(n, args) for n in error["names"])
            print(f"checklists: {response['outcome']} ({error['reason']}): {names}", file=sys.stderr)
        for notice in response["notices"]:
            print(f"checklists: {notice}", file=sys.stderr)
        for row in lines(response["content"]):
            print(row)
    return 1 if response["errors"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="checklists")
    parser.add_argument("--root")
    parser.add_argument("--json", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("make", help="make a checklist with a title").add_argument("--title")
    adding = sub.add_parser("add", help="add an entry with a label to a checklist")
    adding.add_argument("checklist")
    adding.add_argument("--label")
    ticking = sub.add_parser("tick", help="tick off an entry, by its number, on a checklist")
    ticking.add_argument("checklist")
    ticking.add_argument("entry", type=int)
    sub.add_parser("list", help="list every checklist")
    sub.add_parser("show", help="show a checklist and its entries").add_argument("checklist")
    args = parser.parse_args(argv)
    args.root = place(args.root)
    if not args.root.is_dir():
        return render(broken("store folder that does not exist", "file:checklists.json"), args)
    try:
        store = load(args.root)
    except DamagedStore:
        return render(broken("damaged store", "file:checklists.json"), args)
    response = {"make": make, "add": add, "tick": tick, "list": listing, "show": show}[args.command](store, args)
    if response["outcome"] == "done":
        if read_only(args.root):
            return render(broken("read-only store", "file:checklists.json"), args)
        try:
            save(args.root, store)
        except OSError:
            return render(broken("write that failed", "file:checklists.json"), args)
    return render(response, args)


if __name__ == "__main__":
    sys.exit(main())
