# pylint: disable=missing-docstring,too-few-public-methods,redefined-outer-name

def baz():  # [disallowed-name]
    pass

class foo():  # [disallowed-name]
    pass

foo = {}.keys()  # Should raise disallowed-name once _check_name() is refactored.
foo = 42  # [disallowed-name]
aaa = 42  # [invalid-name]

def test(foo, /):  # [disallowed-name]
    foo += 1


squares = list(map(lambda foo: foo ** 2, [1, 2, 3]))  # [disallowed-name]

doubled = list(map(lambda value: value * 2, [1, 2]))

lambda_arguments = (
    lambda bar, /: bar,  # [disallowed-name]
    lambda *baz: baz,  # [disallowed-name]
    lambda *, toto: toto,  # [disallowed-name]
    lambda **tutu: tutu,  # [disallowed-name]
)
