# temp-app-test

`checklists` is a small command-line program for keeping checklists: make a checklist, add entries to it, tick
entries off, and list and show your checklists.

## Install

Install the `checklists` command with [pipx](https://pipx.pypa.io/) straight from the repository:

```sh
pipx install git+https://github.com/dstengle-test-repos/temp-app-test.git
```

or from a clone of it:

```sh
git clone https://github.com/dstengle-test-repos/temp-app-test.git
pipx install ./temp-app-test
```

`pip install .` in a virtualenv works too. It needs Python 3 and nothing else.

## Use

`checklists --help` names each command; `checklists <command> --help` shows its arguments. A checklist is named
by its id or its title (an argument of digits only is an id); an entry by its number on its checklist, counted from 1.

Make a checklist with a title (it answers with the new checklist's id and title):

```console
$ checklists make --title Groceries
1 Groceries
```

Add an entry with a label to a checklist:

```console
$ checklists add Groceries --label Milk
1 [ ] Milk (1 Groceries)
$ checklists add 1 --label Bread
2 [ ] Bread (1 Groceries)
```

Tick an entry off by its number on the checklist:

```console
$ checklists tick Groceries 1
1 [x] Milk (1 Groceries)
```

List every checklist:

```console
$ checklists list
1 Groceries
```

Show a checklist and its entries:

```console
$ checklists show Groceries
1 Groceries
1 [x] Milk
2 [ ] Bread
```

A request that cannot be done is refused: the program prints what is missing or wrong on stderr and exits 1, for
example `checklists make` without `--title`, or `checklists show Nope` for a checklist that does not exist:

```console
$ checklists show Nope
checklists: refused (checklist that does not exist): checklist:Nope
```

### JSON output

Give `--json` (before the command) to get every response as one JSON object, with its `outcome`, `content`,
`errors` and `notices`:

```sh
checklists --json show Groceries
```

## Where the checklists are kept

The checklists and their entries are kept in one file, `checklists.json`, in a set place, whichever folder you run
the command from:

- `$XDG_DATA_HOME/checklists/checklists.json`, or
- `~/.local/share/checklists/checklists.json` when `XDG_DATA_HOME` is unset or empty.

The folder is made when it is missing.

To keep a set of checklists in another folder, name it with `--root` (before the command):

```sh
checklists --root ~/projects/move make --title Boxes
checklists --root ~/projects/move list
```

### Moving an older checklists.json

Earlier versions kept `checklists.json` in the folder the command ran from. When you run `checklists` without
`--root`, the set place has no `checklists.json` yet and the current folder has one, the program moves it to the
set place once, says so on stderr, and carries on. A `checklists.json` already in the set place is never
overwritten; to use another one, give its folder with `--root`.
