"""Tests for multiple-statements in match case blocks."""
# pylint: disable=missing-function-docstring


def using_match(x):
    match x:
        case 1: return 1  # [multiple-statements]
        case _:
            return 0


def guarded_match(x):
    match x:
        case 1 if True: return 1  # [multiple-statements]
        case _ if False: return 0  # [multiple-statements]
        case _:
            return 0
