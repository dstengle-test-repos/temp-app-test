---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-4/review-1
kind: review
batch: batch-4
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/4
head: 4beefeaf2c1c4f3e68ce291163fe935ac6956e4c
range: 552557531594a1bbde7c2e946b39aee3e2ceb452..4beefeaf2c1c4f3e68ce291163fe935ac6956e4c
result: fix-now
---

# batch-4 review 1

## Verdict

The change builds every requirement line of b11 and b12, and the retired lines' scenarios are replaced, with no test weakened. Two findings to fix: `shop tools check` passed at the base and fails at the head, once in each item's tests.

## Findings

### f1 Minor fix now: ruff RUF012 in the entry-number tests fails `shop tools check`
- item: b11
- where: tests/test_entry_numbers.py:59
`shop tools check` exits 1 at the head and 0 at the base. The line of its output that is b11's:

```
tests/test_entry_numbers.py:59:11: RUF012 Mutable default value for class attribute
```

`StoreOfV010.OLD` is a dict bound as a class attribute. Fix: move `OLD` to module level, as `STORE` is in `tests/test_store.py`, and use it in `setUp`.

### f2 Minor fix now: ruff RUF012 in the name tests fails `shop tools check`
- item: b12
- where: tests/test_names.py:144
The same check exits 1 at the head and 0 at the base. The lines of its output that are b12's:

```
tests/test_names.py:144:12: RUF012 Mutable default value for class attribute
tests/test_names.py:146:12: RUF012 Mutable default value for class attribute
```

`OldDuplicates.kept` and `OldDuplicates.asks` are lists bound as class attributes. Fix: make both tuples. `check_refused` already compares `notices` through `list(notices)`. `both` should then build its names as a list, `["parameter:title", *kept]`, as it does now. `test_a_third_is_refused` should pass `list(self.kept)`, since the JSON names are a list.

### f3 Minor observation: a title that starts with a hyphen cannot be given as a plain checklist argument
- item: b12
- where: checklists.py:250
Risk checked: whether every title `make` keeps can be used where an id can. The positionals at lines 250, 253 and 256 are plain argparse strings, and argparse reads a word that starts with `-` as an option. By my reading, not run:

```
checklists make --title=-Trip
checklists --json show -Trip
```

The first keeps the checklist. The second exits 2 with argparse's usage text and no envelope. The id still works, and so does `show -- -Trip`. No line names this case.

### f4 Minor observation: the model's outcomes of show, add and tick are behind the program
- item: b12
- where: spec/model/checklists.md:32
The model still gives `show(checklist)` the outcome `returned → every entry`. By r16 it now returns the checklist's title too, and the content changed from a list of entries to an object with `id`, `title` and `entries`. The program also refuses `show`, `add` and `tick` with `title of several checklists`, which the model lists only for `find`. The item's own model section did not change these lines, so no requirement line is broken. A reader of the model would expect the old answer.

### f5 Minor observation: a store's checklist with an extra `label` key crashes `show` and `list` is unaffected
- item: b12
- where: checklists.py:214
Risk checked: whether `lines` can take a checklist for an entry. It tells them apart by `"label" in content`. `show` spreads the stored checklist into its content, and `is_store` allows extra keys. By my reading, with this file `checklists show 1` ends in a `KeyError: 'checklist'` traceback in text mode:

```
{"checklists": [{"id": 1, "title": "Groceries", "label": "x"}], "entries": []}
```

The base printed the checklist's entries for this file. The program never writes such a key, so only a hand-edited file reaches this. Testing for `"checklist_title"` instead of `"label"`, or building `show`'s content from `id` and `title` alone, would close it.

### f6 Minor observation: the `kept` helper's docstring is out of date
- item: b11
- where: tests/scenarios/test_checklists.py:128
It says the helper returns "each entry's id, its place in that order". An entry's id is now its place on its own checklist, so two entries on different checklists can have the same id. The code is right; only the docstring is stale.
