---
id: model/dstengle-test-repos.github.io/temp-app-test/temp-app-test/checklists
area: checklists
kind: core
imports: []
---

# checklists

## Purpose

The checklists the person makes and keeps, the entries on them, and the checklists service that answers the person's
requests.

```model
actor the person kind of agent

object checklist
  attributes: title (text)
  relations: holds → entry (many)
  relations: duplicates → checklist (many)

object entry
  attributes: label (text); status: open | ticked
  lifecycle status: open → ticked

service checklists
  operation make(title)  outcomes: done → the checklist | refused: no title, checklist that exists
  operation add(checklist, label)  outcomes: done → the entry | refused: no label, checklist that does not exist
  operation tick(checklist, entry)  outcomes: done → the entry | refused: checklist that does not exist, entry that the checklist does not hold
  operation list()  outcomes: returned → every checklist
  operation show(checklist)  outcomes: returned → every entry | refused: checklist that does not exist
  operation find(title)  outcomes: returned → the checklist | refused: checklist that does not exist, title of several checklists

object checklist form kind of artifact

object entry form kind of artifact
```
