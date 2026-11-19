---
id: review/dstengle-test-repos.github.io/temp-app-test/temp-app-test/batch-1/review-1
kind: review
batch: batch-1
pull_request: https://github.com/dstengle-test-repos/temp-app-test/pull/1
head: d97328b2aeff1d8dbe0878d3d42887c2c7996635
range: de495913aa487cc5f0871ea6e8a578de1b10db0d..d97328b2aeff1d8dbe0878d3d42887c2c7996635
result: clean
---

# batch-1 review 1

## Verdict

The batch builds all seven requirement lines of b1 (checklists#r1 to r7), each through the CLI adapter, and each has a generated scenario whose step bindings check the line's outcome. No test is removed or weakened: the change only adds lines (+475 -0). `features generate --check` exits 0, so the `.feature` file is the generated one. The size is within the limit. The repository has no `CLAUDE.md` and no judgement decisions. Nothing needs fixing before merge; what follows are observations.

## Findings

### f1 Minor observation: an unknown checklist or entry gets a `broken` outcome that no line or model outcome asks for
- item: b1
- where: checklists.py:55
`add`, `tick` and `show` give `outcome: broken`, exit 1 and `no such checklist` / `no such entry` when the number names nothing kept. The model in spec/model/checklists.md gives `add` only `done | refused: no label`, `tick` only `done` and `show` only `returned`, and no requirement line covers an unknown reference. Without this guard, `tick` would crash on `None["status"]` and `add` would keep an orphan entry, so handling the case is better than not. But it is behaviour the spec does not state. It also uses `broken` for what is the person's own bad reference. The plugin's envelope convention (its backlog b362: "a store failure is broken, not refused") keeps `broken` for store failures, so this case should be a refusal. Reproduction: `checklists.py --json add 9 --label Milk` in an empty root prints `"outcome": "broken"`. Suggested follow-up: add a line for refusing an unknown checklist or entry, give the model a `refused: no such checklist` outcome, and return `refused` there.

### f2 Minor observation: a title or label of only spaces is kept
- item: b1
- where: checklists.py:44
`if not args.title` refuses only a missing or empty title, so `make --title "   "` keeps a checklist whose title is blank. The same holds for `--label` at checklists.py:61. r2 and r4 say "without a title" / "without a label". No client sends a blank one today, so this is hardening: `args.title.strip()` would refuse it.

### f3 Minor observation: a damaged checklists.json crashes the program, and a write is not atomic
- item: -
- where: checklists.py:23
`load` calls `json.loads` with no guard, so a truncated or hand-edited `checklists.json` ends in a Python traceback rather than an envelope. `save` writes in place (`write_text`), so a write that is interrupted can leave exactly such a file. No line names this case. A fix would be to write a temporary file and rename it over the old one, and to answer a parse failure with a `broken` envelope (a real store failure, the case `broken` is for).

### f4 Minor observation: `model decisions --check` fails, but it failed at the base too
- item: -
- where: spec/decisions/index.md
The run exits 1 at `Head:` with "spec/decisions/index.md is not what `model decisions` writes: run it", and it also exits 1 at the base (`Exit code: 1 (base: 1)`). The failure is not this batch's doing. Running `model decisions` on main would clear it.
