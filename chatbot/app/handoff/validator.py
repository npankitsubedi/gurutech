"""Contact field validators for the handoff flow.

Provides validation for email and phone number formats collected
during the human handoff process.

Email validation rules:
- Must contain exactly one @ symbol
- Must have a non-empty local part (before @)
- Must have a valid domain part (after @) with at least one dot
- Domain parts must be non-empty

Phone validation rules:
- May optionally start with a leading +
- After that, must contain only: digits (0-9), spaces, hyphens (-), parentheses ()
- Must contain at least one digit
- Must not be empty
"""

import re


def validate_email(email: str) -> bool:
    """Validate that a string follows a valid email format.

    Args:
        email: The string to validate as an email address.

    Returns:
        True if the string is a valid email format, False otherwise.
    """
    if not email or not isinstance(email, str):
        return False

    # Must contain exactly one @ symbol
    if email.count("@") != 1:
        return False

    local_part, domain_part = email.split("@")

    # Local part must be non-empty
    if not local_part:
        return False

    # Domain part must be non-empty
    if not domain_part:
        return False

    # Domain must have at least one dot
    if "." not in domain_part:
        return False

    # All domain parts (split by dot) must be non-empty
    domain_labels = domain_part.split(".")
    for label in domain_labels:
        if not label:
            return False

    return True


def validate_phone(phone: str) -> bool:
    """Validate that a string follows a valid phone number format.

    Args:
        phone: The string to validate as a phone number.

    Returns:
        True if the string is a valid phone format, False otherwise.
    """
    if not phone or not isinstance(phone, str):
        return False

    # Strip the optional leading +
    remaining = phone
    if remaining.startswith("+"):
        remaining = remaining[1:]

    # After stripping the leading +, must not be empty
    if not remaining:
        return False

    # Only allowed characters: digits, spaces, hyphens, parentheses
    allowed_pattern = re.compile(r'^[\d\s\-\(\)]+$')
    if not allowed_pattern.match(remaining):
        return False

    # Must contain at least one digit
    if not any(c.isdigit() for c in remaining):
        return False

    return True
