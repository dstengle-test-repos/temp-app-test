---
id: record/dstengle-test-repos.github.io/temp-app-test/temp-app-test/2026-11-30-temp-app-test-batch-4-analysis
kind: analysis
about: bounded-context/dstengle-test-repos.github.io/temp-app-test/temp-app-test
date: 2026-11-30
---

# temp-app-test, batch-4: analysis

# temp-app-test, batch-4: analysis

Plugin 0.45.0. 2026-11-30 20:52:57 to 21:08:07 (about). Measurement: .shop/records/measurements/2026-11-30-batch-4.md. Compared with: .shop/records/measurements/2026-11-30-batch-3.md.

## The delivery

```text
totals
total             | value
------------------+----------------------
wall time         | 15 minutes 16 seconds
session time      | 33 minutes 38 seconds
waiting for merge | 42 seconds
output tokens     | 74804
new input tokens  | 393395
cache-read tokens | 6186556
cost              | 4.75
test runs         | 4
test time         | 30 seconds
opening time      | 3 seconds

opening phases
phase                             | duration
----------------------------------+----------
pick and readiness checks         | 1 second
line parse                        | 0 seconds
worktree and commit               | 1 second
apply                             | 0 seconds
features and corpus written again | 0 seconds
catalogues and Composition        | 0 seconds
item check                        | 0 seconds
applied scenarios run             | 0 seconds

cost by role
role         | sessions | session time          | output tokens | new input tokens | cache-read tokens | cost
-------------+----------+-----------------------+---------------+------------------+-------------------+-----
planning     | 2        | 21 minutes 49 seconds | 23629         | 126387           | 4749443           | 2.11
implementing | 2        | 10 minutes 3 seconds  | 39654         | 126269           | 1203485           | 1.67
review       | 2        | 1 minute 12 seconds   | 9025          | 120920           | 155416            | 0.82
fixing       | 2        | 34 seconds            | 2496          | 19819            | 78212             | 0.16

review findings by grade
grade     | findings
----------+---------
Critical  | 0
Important | 0
Minor     | 6

defects
item     | review | after merge
---------+--------+------------
b11      | 1      | 0
b12      | 1      | 0
per item | 1.00   |

knobs
knob          | value
--------------+-----------
batch_size    | 4
items         | 2
changed_lines | 710
size_limit    | 1000
reviews       | 2
readiness_bar | mechanical

sessions
session                                                | agent type                       | role         | started                          | requests | session time          | output tokens | new input tokens | cache-read tokens | cost
-------------------------------------------------------+----------------------------------+--------------+----------------------------------+----------+-----------------------+---------------+------------------+-------------------+-----
38ad71d2-c89c-4f3e-9110-14250a343941                   |                                  | planning     | 2026-11-30T20:52:57.980000+00:00 | 11       | 7 minutes             | 7748          | 17279            | 2533722           | 0.80
38ad71d2-c89c-4f3e-9110-14250a343941/ab53b5c81d2f7bdf8 | general-purpose                  | planning     | 2026-11-30T20:53:00.311000+00:00 | 31       | 14 minutes 49 seconds | 15881         | 109108           | 2215721           | 1.31
38ad71d2-c89c-4f3e-9110-14250a343941/a2c6458298b70832d | shopsystem-bdd:batch-implementer | implementing | 2026-11-30T20:53:22.013000+00:00 | 9        | 2 minutes 18 seconds  | 11805         | 42531            | 241815            | 0.50
38ad71d2-c89c-4f3e-9110-14250a343941/a36b3a2487167607f | shopsystem-bdd:batch-implementer | implementing | 2026-11-30T20:53:28.467000+00:00 | 20       | 7 minutes 45 seconds  | 27849         | 83738            | 961670            | 1.17
38ad71d2-c89c-4f3e-9110-14250a343941/aab5efe30a1ff64bd | shopsystem-bdd:pr-reviewer       | review       | 2026-11-30T21:01:39.240000+00:00 | 5        | 1 minute 1 second     | 7641          | 105327           | 110432            | 0.70
38ad71d2-c89c-4f3e-9110-14250a343941/add96ff920f9e7b1a | shopsystem-bdd:batch-implementer | fixing       | 2026-11-30T21:04:40.615000+00:00 | 4        | 16 seconds            | 1361          | 9123             | 37606             | 0.08
38ad71d2-c89c-4f3e-9110-14250a343941/a543160901ae993e2 | shopsystem-bdd:batch-implementer | fixing       | 2026-11-30T21:04:44.509000+00:00 | 4        | 18 seconds            | 1135          | 10696            | 40606             | 0.08
38ad71d2-c89c-4f3e-9110-14250a343941/a7a8baa4d0ad1c085 | shopsystem-bdd:pr-reviewer       | review       | 2026-11-30T21:05:28.015000+00:00 | 4        | 11 seconds            | 1384          | 15593            | 44984             | 0.11
```

## Against batch-3

```text
total              | batch-3              | batch-4               | ratio
-------------------+----------------------+-----------------------+------
wall time          | 5 minutes 46 seconds | 15 minutes 16 seconds | 2.65
session time       | 13 minutes 1 second  | 33 minutes 38 seconds | 2.58
test time          | 15 seconds           | 30 seconds            | 2
opening time       | 4 seconds            | 3 seconds             | 0.75
output tokens      | 44486                | 74804                 | 1.68
new input tokens   | 272670               | 393395                | 1.44
cache-read tokens  | 2724827              | 6186556               | 2.27
cost               | 2.80                 | 4.75                  | 1.69
defects per item   | 0.33                 | 1.00                  | 3
planning cost      | 1.14                 | 2.11                  | 1.84
implementing cost  | 0.94                 | 1.67                  | 1.77
review cost        | 0.58                 | 0.82                  | 1.41
fixing cost        | 0.14                 | 0.16                  | 1.14
Critical findings  | 0                    | 0                     | -
Important findings | 0                    | 0                     | -
Minor findings     | 7                    | 6                     | 0.86
items              | 3                    | 2                     | 0.67
changed lines      | 423                  | 710                   | 1.68
reviews            | 2                    | 2                     | 1
```

Sizes: batch-3 had 3 items and 423 changed lines, batch-4 2 items and 710. Cost per changed line is 2.80 / 423 = $0.0066 and 4.75 / 710 = $0.0067; cost per item is 2.80 / 3 = $0.93 and 4.75 / 2 = $2.38.

## Findings and defects

| finding or defect | grade | item | earliest it could have been caught | cited |
|---|---|---|---|---|
| f1 ruff RUF012 in the entry-number tests | Minor, fix now | b11 | its task: `shop tools check` named it at the head, and it runs on the task's branch as well as in review | .shop/batches/4/review-1.md, f1 |
| f2 ruff RUF012 in the name tests | Minor, fix now | b12 | its task, the same check | .shop/batches/4/review-1.md, f2 |

## Items parked

none

## Observations

- Planning is the largest cost, $2.11 of $4.75, above implementing at $1.67. (cost by role)
- The session that started the batch cost $0.80 in 11 requests with 2,533,722 cache-read tokens, 230,338 a request. (sessions, row 1)
- The driver cost $1.31, more than either implementer. (sessions, row 2)
- b12's lines were amended at 20:55:47, after its first lines were built (20:54:31 to 20:54:57); its task was done at 20:58:52, 2 min 50 s after b11's at 20:56:02. (git log 4a05cb0, b375909, e9507b7)
- b11 and b12 conflicted on the merge: from b12's done (20:58:52) to the published review (21:01:22) took 2 min 30 s. (git log b375909, 4d6828e, 77417cc, 58b052b)
- The two lint findings cost a second review round: 21:04:31 to 21:07:29, 2 min 58 s, with fixing at $0.16 and the second reviewer at $0.11. (git log 13d95f1, 51e67c6; sessions, rows 6 to 8)
- The reviewers worked 1 min 1 s and 11 s of the 6 min 7 s review time. (sessions, rows 5 and 8)
- Test time was 30 seconds of the 15 min 16 s wall time, in 4 counted runs. (totals)

## Candidates

- Try: shape items that change the same functions as one item, or build them in separate batches. Rests on: the 2 min 30 s conflict. It worked if: implementing and planning cost per item fall in a comparable batch.
- Try: run the repository's `shop tools check` on each task's branch before the task is done. Rests on: the two lint findings and their review round. It worked if: reviews falls from 2 to 1 and fixing cost to 0.
- Try: start and attend a batch from a fresh session, with its lines settled before the start. Rests on: the $0.80 starting session and the amendment. It worked if: planning cost and cache-read tokens fall.

## Not counted

- The shaping before the batch started (20:51:11 to 20:52:50 in git) and the conversation with the person: outside the batch's window.
- Test runs the implementers made themselves: only those of `done` and `review` are counted.
- What passed between each reviewer's end and `reviewed` (about 1 min 50 s each time): the measurement gives no row for it.
- What part of b12's building was rework from the amendment: not separable.
- How the suite grew, measured outside the script with pytest on main: 7 tests in 1.2 s, 26 in 3.7 s, 58 in 8.2 s, about 0.15 s a test each time; a run of `checklists.py` takes about 54 ms and collection 0.8 s.
