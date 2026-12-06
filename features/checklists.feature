# generated from spec/capabilities/checklists.md by features generate; do not edit
Feature: Checklists
  Narrator: the person

  @g1 @r1
  Scenario: A checklist made with a title is kept
    When the person makes a checklist c1 with a title
    Then the checklists service keeps the checklist c1

  @g2 @r2
  Scenario: A checklist made without a title is refused
    When the person makes a checklist c1 without a title
    Then the checklists service refuses this request
    And the checklists service names the title

  @g4 @r4
  Scenario: An entry added without a label is refused
    Given a checklist c1
    When the person adds an entry e1 to the checklist c1 without a label
    Then the checklists service refuses this request
    And the checklists service names the label

  @g6 @r6
  Scenario: Listing the checklists returns every checklist
    Given a checklist c1
    And a checklist c2
    When the person lists the checklists
    Then the checklists service returns the checklist c1
    And the checklists service returns the checklist c2

  @g9 @r9
  Scenario: A checklist that does not exist is not shown
    Given a checklist c1
    And the checklist c1 does not exist
    When the person shows the checklist c1
    Then the checklists service refuses this request
    And the checklists service names the checklist c1

  @g10 @r10
  Scenario: An entry is not added to a checklist that does not exist
    Given a checklist c1
    And the checklist c1 does not exist
    When the person adds an entry e1 to the checklist c1 with a label
    Then the checklists service refuses this request
    And the checklists service names the checklist c1

  @g13 @r13
  Scenario: Ticking an entry on its checklist sets its status to ticked
    Given an entry e1
    And a checklist c1
    When the person ticks the entry e1 on the checklist c1
    Then the checklists service sets the status of the entry e1 to `ticked`
    And the checklists service returns the entry e1

  @g14 @r14
  Scenario: An entry is ticked only on the checklist that holds it
    Given an entry e1
    And a checklist c1
    And the checklist c1 does not hold the entry e1
    When the person ticks the entry e1 on the checklist c1
    Then the checklists service refuses this request
    And the checklists service names the entry e1

  @g15 @r15
  Scenario: An entry is not ticked on a checklist that does not exist
    Given a checklist c1
    And the checklist c1 does not exist
    And an entry e1
    When the person ticks the entry e1 on the checklist c1
    Then the checklists service refuses this request
    And the checklists service names the checklist c1

  @g16 @r16
  Scenario: Showing a checklist names it and returns every entry it holds
    Given a checklist c1
    And an entry e1
    And the checklist c1 holds the entry e1
    And an entry e2
    And the checklist c1 holds the entry e2
    And an entry e3
    And the checklist c1 does not hold the entry e3
    When the person shows the checklist c1
    Then the checklists service returns the title of the checklist c1
    And the checklists service returns the entry e1
    And the checklists service returns the entry e2
    And the checklists service does not return the entry e3

  @g17 @r17
  Scenario: A checklist made with a title in use is refused
    Given a checklist c1
    And the checklist c1 exists
    When the person makes the checklist c1 with a title
    Then the checklists service refuses this request
    And the checklists service names the checklist c1

  @g18 @r18
  Scenario: An entry added with a label is kept, and its checklist named
    Given a checklist c1
    When the person adds an entry e1 to the checklist c1 with a label
    Then the checklists service keeps the entry e1
    And the checklists service returns the title of the checklist c1

  @g19 @r19
  Scenario: A checklist is found by its title
    Given a checklist c1
    When the person finds the checklist c1 with a title
    Then the checklists service returns the checklist c1

  @g20 @r20
  Scenario: A title that no checklist has finds nothing
    Given a checklist c1
    And the checklist c1 does not exist
    When the person finds the checklist c1 with a title
    Then the checklists service refuses this request
    And the checklists service names the checklist c1

  @g21 @r21
  Scenario: A title of several checklists is refused
    Given a checklist c1
    And a checklist c2
    And the checklist c1 duplicates the checklist c2
    When the person finds the checklist c1 with a title
    Then the checklists service refuses this request
    And the checklists service names the title

  @g22 @r22
  Scenario: A checklist made with a title of only whitespace is refused
    Given the checklist `c1` holds:
      """
      {"title": "\t\n \t"}
      """
    And a checklist c1
    And the checklist c1 does not conform to the checklist form
    When the person makes the checklist c1 with a title
    Then the checklists service refuses this request
    And the checklists service names the title

  @g23 @r23
  Scenario: An entry added with a label of only whitespace is refused
    Given the entry `e1` holds:
      """
      {"label": "\t\n \t"}
      """
    And an entry e1
    And the entry e1 does not conform to the entry form
    And a checklist c1
    When the person adds the entry e1 to the checklist c1 with a label
    Then the checklists service refuses this request
    And the checklists service names the label
