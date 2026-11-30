---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-3/review-1
kind: review
batch: batch-3
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/3
head: b553eec82d155b38ecae0db98709d780fec5ce02
range: fefaf5dccb7b9afacbe13340b086fae33bceb061..b553eec82d155b38ecae0db98709d780fec5ce02
result: fix-now
---

# batch-3 review 1

## Verdict

The batch builds r8, r9, r11 and r12, and b5's chore. r10 is built except when the label is blank: the response then does not name the checklist, so there is one small finding to fix. No test is removed or weakened; the narrowed `{parameter:w}` step still matches `title` and `label`, the only names it had. `features generate --check` exits 0, so the `.feature` file is the generated one. All five runs exit 0, the size (8 files, +347 -16) is under the limit, b5's commit touches only its two files, and there is no `CLAUDE.md`, module map or judgement decision.

## Findings

### f1 Minor fix now: a blank label hides the checklist that does not exist, against r10
- item: b4
- where: checklists.py:104
Request: `checklists add 99 --label "   "` with no checklist 99. r10's condition holds: the checklist does not exist, and the request carries a label, since r12 calls a label of only spaces "a label" that does not conform. r10 says the service shall name the checklist. `add` returns at the blank check, so the response names only `parameter:label`. The person corrects the label and is then refused again for the checklist. At r10's own commit (c549eeb, before b4 merged) this request named the checklist, because `not args.label` is false for spaces; the merge with b4's `blank` changed that. Both lines can be met together, since `errors` is a list and `render` prints each one.

Fix: when the label is given but blank and the checklist is unknown, answer one refusal with both errors (`no label` naming `parameter:label`, and `checklist that does not exist` naming `checklist:99`). A missing label can stay as it is (r4; r10 asks for a label). Add a test of the combined request. I read this from the code; I ran nothing.

### f2 Minor observation: an entry whose checklist is not kept is still ticked
- item: b3
- where: checklists.py:113
Risk checked: whether `tick` tests that a checklist holds the entry, as r8 says. It tests only that the entry's number is in `entries`, and `is_store` (checklists.py:26) does not check that an entry's `checklist` names a kept checklist. Reproduction, from the code: with the file below, `checklists tick 1` sets the status to `ticked` and exits 0, though no checklist holds entry 1.

```json
{"checklists": [], "entries": [{"id": 1, "checklist": 5, "label": "Milk", "status": "open"}]}
```

No command produces this store (nothing deletes a checklist, and `add` refuses an unknown one), so it takes a hand-edited file. Hardening: have `tick` also check `find(store, "checklists", entry["checklist"])`, or have `is_store` reject such an entry. The r8 scenario tests only a number that was never kept ("99").

### f3 Minor observation: a read-only checklists.json is now overwritten
- item: b5
- where: checklists.py:57
The old in-place `write_text` failed on a file of mode 0444. The rename needs write permission only on the folder, so `save` now replaces a file its owner made read-only, and `copymode` keeps the mode so nothing shows it. Reproduction, from the code: `chmod 444 checklists.json`, then `checklists make --title T` as an ordinary user exits 0 and the file is changed. Conversely, a writable file in a folder that is not writable can no longer be saved. Hardening: check `os.access(path, os.W_OK)` on an existing file before writing.

### f4 Minor observation: the temporary file is briefly readable under the default mode
- item: b5
- where: checklists.py:51
The temporary file is opened under the umask (0644 is usual), filled with the whole store, and given the old file's mode only afterwards. A store kept at 0600 is therefore readable by others until `copymode` runs, and for longer if the process is killed in between, as the `.checklists.json.<pid>.tmp` file then stays in the folder. Hardening: create it with mode 0600 (`os.open` or `tempfile.NamedTemporaryFile(dir=..., delete=False)`), then apply the old file's mode, or the umask's for a new file.

### f5 Minor observation: a failed write still ends in a traceback
- item: b5
- where: checklists.py:174
`main` guards `load` only. A full disk, a folder that cannot be written, or a `--root` that does not exist (`load` reads it as an empty store) raises `OSError` out of `save`, so `make` prints a traceback and no envelope under `--json`. The old file is left whole, which is what b5 asks, and its notes ask for an envelope only for a file that does not read as a store. Reproduction, from the code: `checklists --root /nonexistent --json make --title T`.

### f6 Minor observation: a title or label of only tabs or newlines is kept
- item: b4
- where: checklists.py:73
`strip(" ")` removes only U+0020, so `make --title "$(printf '\t')"` keeps a checklist with a visibly blank title. This meets the form as written ("at least one character that is not a space"), so it is not wrong against r11 or r12. If the form is meant to cover all whitespace, use `.strip()` and reword the two vocabulary entries.
