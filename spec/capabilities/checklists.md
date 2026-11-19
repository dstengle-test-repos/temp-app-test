---
id: capability/dstengle-test-repos.github.io/temp-app-test/temp-app-test/checklists
title: Checklists
narrator: the person
group: service
area: checklists
specifies: service checklists
language: codified-2
rests_on: []
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7]
---

# Checklists

## Purpose

Making checklists, adding entries to them, ticking entries off, and listing and showing the checklists the person
keeps.

## Behaviour
### [g1] A checklist made with a title is kept
- [r1] When the person makes a checklist with a title, the checklists service shall keep the checklist.

### [g2] A checklist made without a title is refused
- [r2] If the person makes a checklist without a title, then the checklists service shall refuse the request and name the title.

### [g3] An entry added with a label is kept open
- [r3] When the person adds an entry to a checklist with a label, the checklists service shall keep the entry.

### [g4] An entry added without a label is refused
- [r4] If the person adds an entry to a checklist without a label, then the checklists service shall refuse the request and name the label.

### [g5] Ticking an entry sets its status to ticked
- [r5] When the person ticks an entry, the checklists service shall set the status of the entry to `ticked`.

### [g6] Listing the checklists returns every checklist
- [r6] When the person lists the checklists, the checklists service shall return every checklist.

### [g7] Showing a checklist returns every entry it holds
- [r7] When the person shows a checklist, the checklists service shall return every entry that the checklist holds.

## Dropped
