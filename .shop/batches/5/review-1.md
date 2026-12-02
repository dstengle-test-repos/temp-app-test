---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-5/review-1
kind: review
batch: batch-5
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/5
head: c3bdc655f544f68540d4b6acb7e86e7c71ad8f6f
range: abda57977ddb447183b525e839268ebc10c06ba0..c3bdc655f544f68540d4b6acb7e86e7c71ad8f6f
result: fix-now
---

# batch-5 review 1

## Verdict

The batch builds all three items: b13's pyproject.toml installs a `checklists` command, b14's README and `--help` descriptions cover what the item asks, and b15 keeps the store in the set data folder and moves a current-folder `checklists.json` there once. One finding to fix: `shop tools check` exits 1 at Head and exited 0 at the base. There are two observations.

## Findings

### f1 Important fix now: shop tools check fails at Head (ruff SIM201, UP031) and passed at the base
- item: b15
- where: checklists.py:84
`## Runs` gives `shop tools check --base abda579` as `Exit code: 1 (base: 0)`, with this output:

```
checklists.py:84:49: SIM201 Use `here.resolve() != kept.resolve()` instead of `not here.resolve() == kept.resolve()`
tests/scenarios/conftest.py:27:60: UP031 Use format specifiers instead of percent format
```

Both files are among b15's chore files.

- **SIM201:** this comes from b15's own new line in `place()`.
- **UP031:** this is on a line that was already there (`"*/shopsystem-bdd/%s/scripts" % version`). It shows up now because b15's commit 9b78064 changed `tests/scenarios/conftest.py`, so the check reads that file.

Fix, on b15's branch:
1. Write `here.resolve() != kept.resolve()` in checklists.py:84.
2. Write `f"*/shopsystem-bdd/{version}/scripts"` in tests/scenarios/conftest.py:27.

### f2 Minor observation: a set data folder that cannot be made gives a traceback, not a refusal
- item: b15
- where: checklists.py:82
`place()` calls `folder.mkdir(parents=True, exist_ok=True)`, and `shutil.move` at checklists.py:85, outside any handler. `main()` calls `place()` before its `try`. So a `HOME` or `XDG_DATA_HOME` that cannot be written ends in an uncaught `OSError` traceback, not the program's exit 1 with a refusal on stderr.

Reproduction: `XDG_DATA_HOME=/proc python3 checklists.py list`.

No line names this case, so it does not hold the merge.

### f3 Minor observation: the move notice is printed outside the response envelope
- item: b15
- where: checklists.py:86
The one-time move prints its notice straight to stderr, and it never enters the envelope's `notices`. So under `--json` the JSON object does not record the move. The item says "says so on stderr (a notice)", and the test `test_the_notice_leaves_json_output_whole` asserts exactly this behaviour. It fits the line as written. It is recorded only because the envelope's `notices` field exists for messages like this.
