---
id: capability/dstengle-test-repos.github.io/temp-app-test/temp-app-test/checklists
kind: capability
title: Checklists
narrator: the person
group: service
module: checklists
specifies: service checklists
language: codified-2
rests_on: []
retired: [g5, r5, g8, r8, g3, r3, g7, r7, g11, r11, g12, r12]
unbuilt: [r22, r23]
---

# Checklists

## Purpose

Making checklists, adding entries to them, ticking entries off, and listing and showing the checklists the person
keeps.

## Behaviour
### [g1] A checklist made with a title is kept
serves: keep-checklists
- [r1] When the person makes a checklist with a title, the checklists service shall keep the checklist.

### [g2] A checklist made without a title is refused
serves: keep-checklists
- [r2] If the person makes a checklist without a title, then the checklists service shall refuse the request and name the title.

### [g4] An entry added without a label is refused
serves: keep-checklists
- [r4] If the person adds an entry to a checklist without a label, then the checklists service shall refuse the request and name the label.

### [g6] Listing the checklists returns every checklist
serves: find-checklists
- [r6] When the person lists the checklists, the checklists service shall return every checklist.

### [g9] A checklist that does not exist is not shown
serves: track-progress
- [r9] If the person shows a checklist that does not exist, then the checklists service shall refuse the request and name the checklist.

### [g10] An entry is not added to a checklist that does not exist
serves: keep-checklists
- [r10] If the person adds an entry to a checklist that does not exist with a label, then the checklists service shall refuse the request and name the checklist.

### [g13] Ticking an entry on its checklist sets its status to ticked
serves: track-progress
- [r13] When the person ticks an entry on a checklist, the checklists service shall set the status of the entry to `ticked` and return the entry.

### [g14] An entry is ticked only on the checklist that holds it
serves: track-progress
- [r14] If the person ticks an entry on a checklist that does not hold the entry, then the checklists service shall refuse the request and name the entry.

### [g15] An entry is not ticked on a checklist that does not exist
serves: track-progress
- [r15] If the person ticks an entry on a checklist that does not exist, then the checklists service shall refuse the request and name the checklist.

### [g17] A checklist made with a title in use is refused
serves: keep-checklists
- [r17] If the person makes a checklist that exists with a title, then the checklists service shall refuse the request and name the checklist.

### [g18] An entry added with a label is kept, and its checklist named
serves: keep-checklists
- [r18] When the person adds an entry to a checklist with a label, the checklists service shall keep the entry and return the title of the checklist.

### [g16] Showing a checklist names it and returns every entry it holds
serves: track-progress
- [r16] When the person shows a checklist, the checklists service shall return the title of the checklist and return every entry that the checklist holds.

### [g19] A checklist is found by its title
serves: find-checklists
- [r19] When the person finds a checklist with a title, the checklists service shall return the checklist.

### [g20] A title that no checklist has finds nothing
serves: find-checklists
- [r20] If the person finds a checklist that does not exist with a title, then the checklists service shall refuse the request and name the checklist.

### [g21] A title of several checklists is refused
serves: find-checklists
- [r21] If the person finds a checklist that duplicates a checklist with a title, then the checklists service shall refuse the request and name the title.

### [g22] A checklist made with a title of only whitespace is refused
serves: keep-checklists
- [r22] If the person makes a checklist that does not conform to the checklist form with a title, then the checklists service shall refuse the request and name the title.

```given
the checklist `c1` holds:
  {"title": "\t\n \t"}
```

### [g23] An entry added with a label of only whitespace is refused
serves: keep-checklists
- [r23] If the person adds an entry that does not conform to the entry form to a checklist with a label, then the checklists service shall refuse the request and name the label.

```given
the entry `e1` holds:
  {"label": "\t\n \t"}
```

