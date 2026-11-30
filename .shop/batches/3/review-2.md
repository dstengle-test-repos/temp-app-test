---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-3/review-2
kind: review
batch: batch-3
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/3
head: 3fa5c990668e4c1018187719eefdfddb7687e868
range: b553eec82d155b38ecae0db98709d780fec5ce02..3fa5c990668e4c1018187719eefdfddb7687e868
result: clean
---

# batch-3 review 2

## Verdict

The fix meets r10 and r12 for the request f1 gives; nothing to fix now, one observation on its test. I read the code and ran nothing.

## Findings

### f7 Minor observation: the text test does not check that the checklist is named
- item: b4
- where: tests/test_add_refusal.py:38
The test checks the text output for a blank label on an unknown checklist. Its second assertion stops before the name:

```
self.assertIn("(checklist that does not exist): ", run.stderr)
```

It would pass if `render` printed nothing after the colon. The first assertion includes its name, `--label`. The code is right today: by my reading, `render` (checklists.py:150) prints `checklist:99`, and the JSON test checks that name. Fix: assert `(checklist that does not exist): checklist:99`.

## Earlier findings
- f1: fixed
