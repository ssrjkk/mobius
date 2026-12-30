"""Shell argument validators reject malformed trailing characters."""

import pytest

from mobius.utils.shell_safety import checked_package, checked_phone


@pytest.mark.unit
@pytest.mark.parametrize("package", ["com.example.app\n", "com.example.app\r", "com.example.app "])
def test_checked_package_rejects_trailing_whitespace(package: str) -> None:
    with pytest.raises(ValueError):
        checked_package(package, caller="test")


@pytest.mark.unit
@pytest.mark.parametrize("phone", ["+12345\n", "+12345\r", "+12345 "])
def test_checked_phone_rejects_trailing_whitespace(phone: str) -> None:
    with pytest.raises(ValueError):
        checked_phone(phone, caller="test")


@pytest.mark.unit
def test_valid_literals_are_unchanged() -> None:
    assert checked_package("com.example.app", caller="test") == "com.example.app"
    assert checked_phone("+12345", caller="test") == "+12345"
