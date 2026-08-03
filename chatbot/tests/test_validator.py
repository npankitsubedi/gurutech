"""Unit tests for contact field validators."""

import pytest

from app.handoff.validator import validate_email, validate_phone


class TestValidateEmail:
    """Tests for email validation."""

    def test_valid_simple_email(self):
        assert validate_email("user@example.com") is True

    def test_valid_email_with_subdomain(self):
        assert validate_email("user@mail.example.com") is True

    def test_valid_email_with_plus_in_local(self):
        assert validate_email("user+tag@example.com") is True

    def test_valid_email_with_dots_in_local(self):
        assert validate_email("first.last@example.com") is True

    def test_valid_email_with_hyphens_in_domain(self):
        assert validate_email("user@my-domain.com") is True

    def test_invalid_empty_string(self):
        assert validate_email("") is False

    def test_invalid_no_at_symbol(self):
        assert validate_email("userexample.com") is False

    def test_invalid_multiple_at_symbols(self):
        assert validate_email("user@@example.com") is False
        assert validate_email("user@name@example.com") is False

    def test_invalid_empty_local_part(self):
        assert validate_email("@example.com") is False

    def test_invalid_empty_domain_part(self):
        assert validate_email("user@") is False

    def test_invalid_no_dot_in_domain(self):
        assert validate_email("user@localhost") is False

    def test_invalid_domain_starts_with_dot(self):
        assert validate_email("user@.example.com") is False

    def test_invalid_domain_ends_with_dot(self):
        assert validate_email("user@example.") is False

    def test_invalid_consecutive_dots_in_domain(self):
        assert validate_email("user@example..com") is False

    def test_invalid_none_input(self):
        # Type safety: should handle non-string gracefully
        assert validate_email(None) is False  # type: ignore

    def test_valid_numeric_local_part(self):
        assert validate_email("123@example.com") is True

    def test_valid_short_tld(self):
        assert validate_email("user@example.io") is True


class TestValidatePhone:
    """Tests for phone validation."""

    def test_valid_digits_only(self):
        assert validate_phone("1234567890") is True

    def test_valid_with_leading_plus(self):
        assert validate_phone("+1234567890") is True

    def test_valid_with_spaces(self):
        assert validate_phone("123 456 7890") is True

    def test_valid_with_hyphens(self):
        assert validate_phone("123-456-7890") is True

    def test_valid_with_parentheses(self):
        assert validate_phone("(123) 456-7890") is True

    def test_valid_international_format(self):
        assert validate_phone("+977-1-4567890") is True

    def test_valid_with_all_allowed_chars(self):
        assert validate_phone("+1 (555) 123-4567") is True

    def test_invalid_empty_string(self):
        assert validate_phone("") is False

    def test_invalid_only_plus(self):
        assert validate_phone("+") is False

    def test_invalid_letters(self):
        assert validate_phone("123abc456") is False

    def test_invalid_special_chars(self):
        assert validate_phone("123.456.7890") is False
        assert validate_phone("123/456/7890") is False

    def test_invalid_no_digits(self):
        assert validate_phone("---") is False
        assert validate_phone("( ) -") is False

    def test_invalid_none_input(self):
        assert validate_phone(None) is False  # type: ignore

    def test_valid_single_digit(self):
        assert validate_phone("5") is True

    def test_valid_leading_plus_with_spaces_and_parens(self):
        assert validate_phone("+(44) 20-7946-0958") is True

    def test_invalid_plus_not_at_start(self):
        assert validate_phone("123+456") is False

    def test_invalid_at_symbol(self):
        assert validate_phone("123@456") is False
