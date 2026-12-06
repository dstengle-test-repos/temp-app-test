---
id: record/dstengle-test-repos.github.io/temp-app-test/temp-app-test/2026-12-06-temp-app-test-batch-6-analysis
kind: analysis
about: bounded-context/dstengle-test-repos.github.io/temp-app-test/temp-app-test
date: 2026-12-06
---

# temp-app-test, batch-6: analysis

# temp-app-test, batch-6: analysis

Plugin 0.57.0. 2026-12-06, 20:14 to merge (wall time 38 minutes 43 seconds). Measurement: .shop/records/measurements/2026-12-06-batch-6.md. Compared with: .shop/records/measurements/2026-12-02-batch-5.md.

## The delivery

```
totals
total             | value
------------------+----------------------
wall time         | 38 minutes 43 seconds
session time      | 14 minutes 18 seconds
waiting for merge | 29 minutes 43 seconds
output tokens     | 44491
new input tokens  | 374328
cache-read tokens | 2286142
cost              | 2.14
test runs         | 6
test time         | 52 seconds
opening time      | 5 seconds

opening phases
phase                             | duration
----------------------------------+----------
pick and readiness checks         | 0 seconds
line parse                        | 0 seconds
worktree and commit               | 3 seconds
apply                             | 0 seconds
features and corpus written again | 0 seconds
catalogues and Composition        | 0 seconds
item check                        | 1 second
applied scenarios run             | 0 seconds

cost by role
role         | sessions | session time         | output tokens | new input tokens | cache-read tokens | cost
-------------+----------+----------------------+---------------+------------------+-------------------+-----
planning     | 12       | 6 minutes 23 seconds | 10348         | 213938           | 1026593           | 0.40
implementing | 7        | 6 minutes 26 seconds | 27491         | 108423           | 1043997           | 1.30
review       | 2        | 46 seconds           | 4325          | 43012            | 135352            | 0.33
fixing       | 1        | 43 seconds           | 2327          | 8955             | 80200             | 0.11

start-up and digressions
work     | session                              | requests | session time        | cost
---------+--------------------------------------+----------+---------------------+-----
start-up | f196cc4b-9a57-463e-b93a-dc5b3ae5cac3 | 3        | 4 minutes 6 seconds | 0.08

review waits
review | wait
-------+----------
1      | 5 seconds
2      | 7 seconds

review findings by grade
grade     | findings
----------+---------
Critical  | 0
Important | 1
Minor     | 1

defects
item     | review | after merge
---------+--------+------------
b8       | 1      | 0
per item | 0.25   |

knobs
knob          | value
--------------+-----------
batch_size    | 4
items         | 4
changed_lines | 370
size_limit    | 1000
reviews       | 2
readiness_bar | mechanical

sessions
session                                                | agent type                  | role         | started                          | requests | session time        | output tokens | new input tokens | cache-read tokens | cost
-------------------------------------------------------+-----------------------------+--------------+----------------------------------+----------+---------------------+---------------+------------------+-------------------+-----
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3                   |                             | planning     | 2026-12-06T20:14:30.421000+00:00 | 3        | 4 minutes 6 seconds | 871           | 1082             | 257138            | 0.08
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a0638c4ebb99ae327 | workflow-subagent           | planning     | 2026-12-06T20:14:32.183000+00:00 | 2        | 4 seconds           | 1011          | 30469            | 27256             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a06126607afae2350 | shopfloor:batch-implementer | implementing | 2026-12-06T20:14:39.848000+00:00 | 15       | 1 minute 15 seconds | 5564          | 23186            | 313071            | 0.29
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/aa7c40ca7b66d9131 | shopfloor:batch-implementer | implementing | 2026-12-06T20:14:41.068000+00:00 | 10       | 1 minute 11 seconds | 5192          | 21544            | 193245            | 0.25
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/adc4216dce90f35a2 | shopfloor:batch-implementer | implementing | 2026-12-06T20:15:54.764000+00:00 | 7        | 44 seconds          | 3617          | 18460            | 112975            | 0.19
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a5a368fdc52389f8b | shopfloor:batch-implementer | implementing | 2026-12-06T20:15:56.509000+00:00 | 8        | 51 seconds          | 4065          | 14540            | 114391            | 0.18
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a5024fd7424831473 | workflow-subagent           | planning     | 2026-12-06T20:16:49.374000+00:00 | 2        | 13 seconds          | 682           | 15902            | 41618             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a16254ccb971c8445 | shopfloor:batch-implementer | implementing | 2026-12-06T20:17:05.215000+00:00 | 7        | 36 seconds          | 2332          | 8426             | 78275             | 0.10
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a1b1eb5294dcf9891 | workflow-subagent           | planning     | 2026-12-06T20:17:42.964000+00:00 | 2        | 12 seconds          | 769           | 15908            | 41625             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/ab4b2ef5a4cc40750 | shopfloor:batch-implementer | implementing | 2026-12-06T20:17:58.515000+00:00 | 11       | 1 minute 13 seconds | 4027          | 12072            | 150275            | 0.17
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/ad974901ced275a62 | workflow-subagent           | planning     | 2026-12-06T20:19:12.980000+00:00 | 2        | 12 seconds          | 751           | 15954            | 41633             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a8c48d9100e850135 | shopfloor:batch-implementer | implementing | 2026-12-06T20:19:27.848000+00:00 | 7        | 36 seconds          | 2694          | 10195            | 81765             | 0.12
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a20a7fa7c79582cc0 | workflow-subagent           | planning     | 2026-12-06T20:20:05.655000+00:00 | 2        | 11 seconds          | 710           | 15883            | 41643             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a63bd98aa3e3ae931 | workflow-subagent           | planning     | 2026-12-06T20:20:19.601000+00:00 | 10       | 49 seconds          | 2388          | 36833            | 307436            | 0.29
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a907a4245309d7aca | workflow-subagent           | planning     | 2026-12-06T20:21:09.755000+00:00 | 2        | 3 seconds           | 620           | 15820            | 41606             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/ab6bef5a3e5b1fa72 | shopfloor:pr-reviewer       | review       | 2026-12-06T20:21:16.087000+00:00 | 5        | 35 seconds          | 3249          | 34156            | 79179             | 0.25
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a6d7a3e5752882989 | workflow-subagent           | planning     | 2026-12-06T20:21:52.587000+00:00 | 3        | 6 seconds           | 758           | 30856            | 58078             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a1e7db48b731697dc | workflow-subagent           | planning     | 2026-12-06T20:22:00.050000+00:00 | 2        | 2 seconds           | 480           | 15806            | 41615             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/adc58e863ea6e8939 | shopfloor:batch-implementer | fixing       | 2026-12-06T20:22:04.537000+00:00 | 7        | 43 seconds          | 2327          | 8955             | 80200             | 0.11
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a1be129cd6d8da6a5 | workflow-subagent           | planning     | 2026-12-06T20:22:48.988000+00:00 | 2        | 17 seconds          | 584           | 2952             | 54506             | 0.00
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/ae5eee04d3de3ceea | shopfloor:pr-reviewer       | review       | 2026-12-06T20:23:08.679000+00:00 | 5        | 11 seconds          | 1076          | 8856             | 56173             | 0.08
f196cc4b-9a57-463e-b93a-dc5b3ae5cac3/a7db7667d57858d7a | workflow-subagent           | planning     | 2026-12-06T20:23:21.418000+00:00 | 3        | 8 seconds           | 724           | 16473            | 72439             | 0.00
```

## Against batch-5

```
total              | batch-5                     | batch-6               | ratio
-------------------+-----------------------------+-----------------------+------
wall time          | 2 hours 1 minute 33 seconds | 38 minutes 43 seconds | 0.32
session time       | 8 minutes 23 seconds        | 14 minutes 18 seconds | 1.71
test time          | 1 minute 2 seconds          | 52 seconds            | 0.84
opening time       | 6 seconds                   | 5 seconds             | 0.83
output tokens      | 31845                       | 44491                 | 1.4
new input tokens   | 156630                      | 374328                | 2.39
cache-read tokens  | 2589171                     | 2286142               | 0.88
cost               | 1.94                        | 2.14                  | 1.1
defects per item   | 0.33                        | 0.25                  | 0.75
planning cost      | 1.06                        | 0.40                  | 0.38
implementing cost  | 0.57                        | 1.30                  | 2.29
review cost        | 0.26                        | 0.33                  | 1.24
fixing cost        | 0.05                        | 0.11                  | 2.1
start-up cost      |                             | 0.08                  | -
digressions cost   |                             | 0                     | -
review wait        |                             | 12 seconds            | -
Critical findings  | 0                           | 0                     | -
Important findings | 1                           | 1                     | 1
Minor findings     | 2                           | 1                     | 0.5
items              | 3                           | 4                     | 1.33
changed lines      | 286                         | 370                   | 1.29
reviews            | 2                           | 2                     | 1
```

## Findings and defects

| finding or defect | grade | item | earliest it could have been caught | cited |
|---|---|---|---|---|
| f1 checklists.py goes over the 300-line limit (305) | Important | b8 | Shaping, or the merge in `work batch review`. checklists.py had 287 lines at the base (`git show 15692fa:checklists.py`), so 13 to spare. b7, b8 and b9 all add to the same `save`, and each task alone stayed under 300, so no `done` could see it; only the merged branch went over. The shaping saw the overlap ("best done by one task or in order") but the three still ran as parallel tasks. | .shop/batches/6/review-1.md f1; .shop/backlog/b8.md:18 |

No defect after the merge (measurement: defects, after merge 0).

## Items parked

none

## Observations

- Implementing cost 2.29 times batch-5's ($1.30 against $0.57) for 1.33 times the items and 1.29 times the changed lines. (compare: implementing cost, items, changed lines)
- Implementing ran 7 sessions for 4 tasks. The 3 sessions after the first 4 (started 20:17:05, 20:17:58, 20:19:27) follow the three `done` refusals of t2, t3 and t4 for `layout path __file__` in a context's tests/. They cost $0.10 + $0.17 + $0.12 = $0.39, 30% of implementing's $1.30. (sessions table; workflow log rounds 2-4)
- That refusal led the implementers to a cwd-relative path, which the review then raised as f2, an observation. (.shop/batches/6/review-1.md f2; https://github.com/dstengle/shopfloor/issues/2)
- Planning cost 0.38 times batch-5's ($0.40 against $1.06), across 12 sessions, 11 of them workflow subagents. One of those, started 20:20:19, cost $0.29 of the $0.40. (compare: planning cost; sessions table)
- New input tokens were 2.39 times batch-5's (374328 against 156630), while cache-read tokens fell to 0.88 (2286142 against 2589171). (compare)
- Wall time was 0.32 times batch-5's. Of its 38 minutes 43 seconds, 29 minutes 43 seconds was the wait for merge. (totals; compare)

## Candidates

- Try: have `work batch done` skip the layout rule for a context's own tests/, or accept `__file__` there (filed as dstengle/shopfloor#2). Rests on: the 3 extra implementing sessions and f2. It worked if: implementing sessions equal the task count, and implementing cost falls by about the $0.39 those sessions cost.
- Try: build the chore items that change one function (here `save` in checklists.py) as one task, or in order, when the shaping says they overlap. Rests on: f1, which only the merged branch could show. It worked if: Important findings and fixing cost fall to 0 for such a batch.
- Try: run the review's size check on the merged branch in `work batch review`, before the pull request's review. Rests on: f1 passed every `done` and failed only at review 1. It worked if: reviews falls from 2 to 1 and fixing cost falls to 0 when the only finding is a size one.

## Not counted

- No unpriced requests (the measurement's `unpriced` is empty). Several workflow-subagent sessions round to $0.00 in the table; they are priced, and their exact costs are in the measurement.
- I did not open transcripts to check what the workflow subagent started at 20:20:19 ($0.29) was doing. From the workflow's log, round 5's instruction was `fix task`, but the measurement does not name the step a session served.
