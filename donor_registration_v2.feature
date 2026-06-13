# BDD scenarios written BEFORE full implementation.
# These scenarios define what the system must do in plain English.
# A non-technical charity manager can read and sign off on this file.

Feature: Donor Registration
  As a charity administrator,
  I want to register new donors in the system,
  So that the organisation can track supporters and process future donations.

  # ── Normal case ──────────────────────────────────────────────────────────
  Scenario: Successfully registering a new donor
    Given the donor registry is empty
    When I register a donor with name "Jane Smith" and email "jane@example.com"
    Then the registration should succeed
    And the registry should contain a donor with email "jane@example.com"

  # ── Edge case: duplicate email ────────────────────────────────────────────
  Scenario: Attempting to register a donor with an email already in use
    Given a donor with email "jane@example.com" is already registered
    When I register a donor with name "Jane Smith" and email "jane@example.com"
    Then the registration should fail
    And the error should mention "already registered"

  # ── Edge case: invalid email ──────────────────────────────────────────────
  Scenario: Attempting to register a donor with an invalid email address
    Given the donor registry is empty
    When I register a donor with name "Bob Jones" and email "not-an-email"
    Then the registration should fail
    And the error should mention "Invalid email"
