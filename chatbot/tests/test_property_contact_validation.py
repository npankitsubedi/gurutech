"""Property-based test for contact field validation.

Property 13: Contact Field Validation
Validates: Requirements 7.4, 7.5

For any string, the email validator SHALL accept it if and only if it matches
a valid email format (contains @, non-empty local, domain with at least one dot,
non-empty domain labels).

For any string, the phone validator SHALL accept it if and only if it contains
only digits, spaces, hyphens, parentheses, or a leading plus sign, and has at
least one digit.
"""

import re

from hypothesis import given, settings, HealthCheck, assume
from hypothesis import strategies as st

from app.handoff.validator import validate_email, validate_phone


# --- Email validation strategies ---

# Strategy: generate strings that are valid emails
# Format: local@domain.tld where local is non-empty, domain has at least one dot,
# and all domain labels are non-empty.
_local_part = st.text(
    alphabet=st.characters(whitelist_categories=("L", "N"), whitelist_characters="._+-"),
    min_size=1,
    max_size=30,
)

_domain_label = st.text(
    alphabet=st.characters(whitelist_categories=("L", "N"), whitelist_characters="-"),
    min_size=1,
    max_size=15,
)

_valid_email = st.builds(
    lambda local, labels: f"{local}@{'.'.join(labels)}",
    local=_local_part,
    labels=st.lists(_domain_label, min_size=2, max_size=4),
)

# Strategy: generate strings missing @ entirely
_no_at_string = st.text(
    alphabet=st.characters(blacklist_characters="@"),
    min_size=1,
    max_size=50,
)

# Strategy: generate strings with empty local part (starts with @)
_empty_local = st.builds(
    lambda domain: f"@{domain}",
    domain=st.text(min_size=1, max_size=30),
)

# Strategy: generate strings with empty domain part (ends with @)
_empty_domain = st.builds(
    lambda local: f"{local}@",
    local=st.text(min_size=1, max_size=30),
)

# Strategy: generate strings with @ but no dot in domain
_no_dot_domain = st.builds(
    lambda local, domain: f"{local}@{domain}",
    local=st.text(
        alphabet=st.characters(whitelist_categories=("L", "N"), whitelist_characters="._+-"),
        min_size=1,
        max_size=20,
    ),
    domain=st.text(
        alphabet=st.characters(whitelist_categories=("L", "N"), whitelist_characters="-"),
        min_size=1,
        max_size=20,
    ),
)


# --- Phone validation strategies ---

# Characters allowed in phone (after optional leading +)
# The validator uses \s in its regex, which matches all whitespace (space, tab, \r, \n, etc.)
_phone_chars = "0123456789 \t\r\n-()"

# Strategy: generate valid phone strings
# Optional leading +, then only digits/whitespace/hyphens/parens, with at least one digit
_valid_phone_body = st.text(
    alphabet=st.sampled_from(list(_phone_chars)),
    min_size=1,
    max_size=20,
).filter(lambda s: any(c.isdigit() for c in s))

_valid_phone = st.builds(
    lambda prefix, body: prefix + body,
    prefix=st.sampled_from(["", "+"]),
    body=_valid_phone_body,
)

# Strategy: generate characters that are NOT valid in phone numbers
# Must exclude: digits (0-9), all whitespace, hyphens, parentheses, and +
_invalid_phone_char = st.characters(
    blacklist_categories=("Nd", "Zs", "Cc", "Zl", "Zp"),
    blacklist_characters="0123456789 \t\r\n\f\v-()+"
).filter(lambda c: not c.isspace() and not c.isdigit())


# --- Email property tests ---


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(email=_valid_email)
def test_valid_email_format_accepted(email: str):
    """**Validates: Requirements 7.4**

    For any string with valid email format (contains exactly one @, non-empty
    local part, valid domain with at least one dot, and all non-empty domain
    labels), validate_email returns True.
    """
    assert validate_email(email) is True, (
        f"Expected valid email to be accepted: {email!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(text=_no_at_string)
def test_email_without_at_rejected(text: str):
    """**Validates: Requirements 7.4**

    For any string that does not contain an @ character,
    validate_email returns False.
    """
    assert validate_email(text) is False, (
        f"Expected string without @ to be rejected: {text!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(email=_empty_local)
def test_email_with_empty_local_rejected(email: str):
    """**Validates: Requirements 7.4**

    For any string with @ but empty local part,
    validate_email returns False.
    """
    assert validate_email(email) is False, (
        f"Expected email with empty local part to be rejected: {email!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(email=_empty_domain)
def test_email_with_empty_domain_rejected(email: str):
    """**Validates: Requirements 7.4**

    For any string with @ but empty domain part,
    validate_email returns False.
    """
    assert validate_email(email) is False, (
        f"Expected email with empty domain part to be rejected: {email!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(email=_no_dot_domain)
def test_email_without_dot_in_domain_rejected(email: str):
    """**Validates: Requirements 7.4**

    For any string with @ but no dot in the domain part,
    validate_email returns False.
    """
    assert validate_email(email) is False, (
        f"Expected email without dot in domain to be rejected: {email!r}"
    )


# --- Phone property tests ---


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(phone=_valid_phone)
def test_valid_phone_format_accepted(phone: str):
    """**Validates: Requirements 7.5**

    For any string containing only digits/spaces/hyphens/parens (with optional
    leading +) and at least one digit, validate_phone returns True.
    """
    assert validate_phone(phone) is True, (
        f"Expected valid phone to be accepted: {phone!r}"
    )


@settings(max_examples=50, suppress_health_check=[HealthCheck.too_slow])
@given(
    prefix=st.sampled_from(["", "+"]),
    invalid_char=_invalid_phone_char,
    padding=st.text(
        alphabet=st.sampled_from(list(_phone_chars)),
        min_size=0,
        max_size=10,
    ),
)
def test_phone_with_invalid_characters_rejected(
    prefix: str, invalid_char: str, padding: str
):
    """**Validates: Requirements 7.5**

    For any string that contains characters outside the allowed set
    (digits, spaces, hyphens, parentheses, optional leading +),
    validate_phone returns False.
    """
    # Construct a phone string that includes at least one invalid character
    phone = prefix + padding + invalid_char + padding
    assert validate_phone(phone) is False, (
        f"Expected phone with invalid characters to be rejected: {phone!r}"
    )
