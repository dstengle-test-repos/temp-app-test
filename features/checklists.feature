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

  @g3 @r3
  Scenario: An entry added with a label is kept open
    Given a checklist c1
    When the person adds an entry e1 to the checklist c1 with a label
    Then the checklists service keeps the entry e1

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

  @g7 @r7
  Scenario: Showing a checklist returns every entry it holds
    Given a checklist c1
    And an entry e1
    And the checklist c1 holds the entry e1
    And an entry e2
    And the checklist c1 holds the entry e2
    And an entry e3
    And the checklist c1 does not hold the entry e3
    When the person shows the checklist c1
    Then the checklists service returns the entry e1
    And the checklists service returns the entry e2
    And the checklists service does not return the entry e3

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

  @g11 @r11
  Scenario: A checklist made with a blank title is refused
    Given a checklist c1
    And the checklist c1 does not conform to the checklist form
    When the person makes the checklist c1 with a title
    Then the checklists service refuses this request
    And the checklists service names the title

  @g12 @r12
  Scenario: An entry added with a blank label is refused
    Given an entry e1
    And the entry e1 does not conform to the entry form
    And a checklist c1
    When the person adds the entry e1 to the checklist c1 with a label
    Then the checklists service refuses this request
    And the checklists service names the label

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
