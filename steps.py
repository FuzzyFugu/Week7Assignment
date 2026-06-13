import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from behave import given, when, then
from donor_registry import DonorRegistry, RegistrationError


# ── Given ────────────────────────────────────────────────────────────────────

@given("the donor registry is empty")
def step_empty_registry(context):
    context.registry = DonorRegistry()
    context.last_error = None
    context.last_result = None


@given("a donor with email \"{email}\" is already registered")
def step_donor_already_exists(context, email):
    context.registry = DonorRegistry()
    context.last_error = None
    context.last_result = None
    context.registry.register_donor("Existing Donor", email)


# ── When ─────────────────────────────────────────────────────────────────────

@when("I register a donor with name \"{name}\" and email \"{email}\"")
def step_register_donor(context, name, email):
    try:
        context.last_result = context.registry.register_donor(name, email)
        context.last_error = None
    except RegistrationError as e:
        context.last_error = str(e)
        context.last_result = None


# ── Then ─────────────────────────────────────────────────────────────────────

@then("the registration should succeed")
def step_registration_succeeded(context):
    assert context.last_result is not None, (
        f"Expected success but got error: {context.last_error}"
    )


@then("the registry should contain a donor with email \"{email}\"")
def step_registry_contains(context, email):
    assert context.registry.get_donor(email) is not None, (
        f"No donor found with email '{email}'"
    )


@then("the registration should fail")
def step_registration_failed(context):
    assert context.last_error is not None, (
        "Expected a RegistrationError but registration succeeded."
    )


@then("the error should mention \"{keyword}\"")
def step_error_mentions(context, keyword):
    assert keyword in context.last_error, (
        f"Expected error to mention '{keyword}', got: '{context.last_error}'"
    )