#!/usr/bin/env python3
"""checklists: the CLI adapter of the checklists service (spec/adapters/cli.toml). Each command is a request of one
operation: `checklists make --title T`. The checklists are kept in checklists.json under --root. Every response is
an envelope (outcome, content, errors, notices): printed as one JSON object under --json, else as text; a refusal
exits 1 and names what is missing."""
import argparse
import json
import sys
from pathlib import Path

OPTIONS = {"title": "--title"}


def load(root):
    path = Path(root) / "checklists.json"
    return json.loads(path.read_text()) if path.is_file() else {"checklists": [], "entries": []}


def save(root, store):
    (Path(root) / "checklists.json").write_text(json.dumps(store, indent=1) + "\n")


def done(content):
    return {"outcome": "done", "content": content, "errors": [], "notices": []}


def refused(reason, parameter):
    return {"outcome": "refused", "content": None, "notices": [],
            "errors": [{"reason": reason, "names": ["parameter:" + parameter]}]}


def make(store, args):
    if not args.title:
        return refused("no title", "title")
    checklist = {"id": len(store["checklists"]) + 1, "title": args.title}
    store["checklists"].append(checklist)
    return done(checklist)


def render(response, as_json):
    """Print the response and give its exit code: 0 for an answer, 1 for a refusal."""
    if as_json:
        print(json.dumps(response, indent=1))
    else:
        for error in response["errors"]:
            names = ", ".join(OPTIONS.get(n.split(":", 1)[1], n) for n in error["names"])
            print("checklists: refused (%s): needs %s" % (error["reason"], names), file=sys.stderr)
        if response["outcome"] == "done" and response["content"]:
            print(response["content"]["id"])
    return 1 if response["errors"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="checklists")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("make").add_argument("--title")
    args = parser.parse_args(argv)
    store = load(args.root)
    response = {"make": make}[args.command](store, args)
    if response["outcome"] == "done":
        save(args.root, store)
    return render(response, args.json)


if __name__ == "__main__":
    sys.exit(main())
