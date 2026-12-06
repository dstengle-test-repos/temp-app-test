---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-6/review-1
kind: review
batch: batch-6
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/6
head: dd2e7bfe2efa1cc2d150b3ab4000446c147845fb
range: 15692fafd32ed1dc336a2e5e3a4d46c00b5a547c..dd2e7bfe2efa1cc2d150b3ab4000446c147845fb
result: fix-now
---

# batch-6 review 1

## Verdict

The batch builds b6's lines (r22, r23) and the three chores (b7, b8, b9) as their notes settle them, with `broken` envelopes naming `file:checklists.json`. One finding to fix: the size check passed at the base and fails at `Head:`.

## Findings

### f1 Important fix now: checklists.py goes over the 300-line limit
- item: b8
- where: checklists.py:77
`shop tools size --limit 300` shows `failed (base: passed)`. Its output is:
```
checklists.py 305
outcome: failed
```
The batch adds about 22 lines to checklists.py. The largest share is b8's `read_only` helper (6 lines) and its branch in `main`, then b7's missing-root and failed-write branches, then b9's `os.open`. This check passed at the base, so the batch broke it. Fix: bring checklists.py back to 300 lines or fewer on b8's branch. One way is to fold `read_only` into `main`'s save branch. Another is to tighten the new docstrings, without changing behaviour.

### f2 Minor observation: test_store_failures.py finds the program from the current folder
- item: b7
- where: tests/test_store_failures.py:15
```
PROGRAM = pathlib.Path("checklists.py").resolve()  # the suite runs from the project folder
```
If the suite runs from any other folder (`cd tests && python3 -m unittest test_store_failures`), the module fails to load at import time instead of testing anything. The other test files locate the program from their own path. tests/test_read_only_store.py:13 gets around this by importing `PROGRAM` from test_add_refusal. That works, but it ties one test module to another. The chore's check runs from the project folder, so this passes today.
