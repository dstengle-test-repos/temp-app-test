---
id: bounded-context/dstengle-test-repos.github.io/temp-app-test/temp-app-test
kind: bounded-context
title: temp-app-test
language: codified-2
imports: [request]
---

# temp-app-test

## Purpose

A simple app to make and store checklists: the person makes a checklist with a title, adds entries to it,
ticks entries off, and lists and shows the checklists they keep.

## Composition

| module | kind | capabilities |
|---|---|---|
| checklists | module | checklists |
