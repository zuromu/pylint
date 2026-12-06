"""Tests for used-before-assignment when a variable is assigned and used in a
try block before being accessed in an except or finally block.

See https://github.com/pylint-dev/pylint/issues/9941
"""


def used_in_try_and_except():
    """Variable used in try should still be reported in except (once)."""
    try:
        value = 1 / 0
        print(value)
        print(value)
    except ZeroDivisionError:
        print(value)  # [used-before-assignment]
        print(value)


def used_in_try_and_finally():
    """Variable used in try should still be reported in finally."""
    try:
        value = 1 / 0
        print(value)
    finally:
        print(value)  # [used-before-assignment]


def used_in_else_and_finally():
    """Variable used in else should still be reported in finally."""
    try:
        value = 1 / 0
    except ZeroDivisionError:
        pass
    else:
        print(value)
    finally:
        print(value)  # [used-before-assignment]


def safe_defined_in_except_and_finally():
    """No warning when except also defines the variable before finally."""
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        value = 2
    finally:
        print(value)


def safe_defined_before_try():
    """No warning when the variable is already defined before the try block."""
    value = 0
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        print(value)


def safe_only_defined_before_try():
    """No warning when the variable is defined only outside the try block."""
    value = 0
    try:
        print(value)
    except ZeroDivisionError:
        print(value)


def safe_used_only_in_try():
    """No unused-variable or used-before-assignment when only used in try."""
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        pass


def conditional_before_try(cond):
    """Variable conditionally defined before try is possibly-used-before-assignment."""
    if cond:
        value = 1
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        print(value)  # [possibly-used-before-assignment]


def class_defined_in_try():
    """Class defined and used in try is still uncertain in except."""
    try:
        class Local:  # pylint: disable=too-few-public-methods
            """Local class."""

        print(Local)
    except ZeroDivisionError:
        print(Local)  # [used-before-assignment]


def nested_try_in_except():
    """Use inside an except handler nested in the outer except is reported."""
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        try:
            pass
        except ValueError:
            print(value)  # [used-before-assignment]


def nested_try_in_try():
    """Use in an inner except is safe, but use in the outer except is reported."""
    try:
        value = 1 / 0
        print(value)
        try:
            pass
        except ValueError:
            print(value)
    except ZeroDivisionError:
        print(value)  # [used-before-assignment]


def used_in_try_defined_in_except_before_use():
    """No warning when the except block assigns the variable before using it."""
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        value = 2
        print(value)


def used_in_try_defined_after_try():
    """Variable defined after try/except is still reported with HIGH confidence."""
    try:
        value = 1 / 0
        print(value)
    except ZeroDivisionError:
        print(value)  # [used-before-assignment]
    value = 2
    return value


def used_in_try_reused_in_else_without_finally():
    """Variable used in else when there is no finally block."""
    try:
        value = 1 / 0
    except ZeroDivisionError:
        pass
    else:
        print(value)
