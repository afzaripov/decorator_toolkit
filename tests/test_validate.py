import pytest
from decorators import validate_types


def test_validate_correct_types_pass():
    @validate_types
    def add(a: int, b: int) -> int:
        return a + b

    assert add(1, 2) == 3


def test_validate_wrong_arg_type_raises():
    @validate_types
    def add(a: int, b: int) -> int:
        return a + b

    with pytest.raises(
        TypeError, match="Argument a expected <class 'int'>, got <class 'str'"
    ):
        add("1", 2)


def test_validate_wrong_return_type_raises():
    @validate_types
    def add(a: int, b: int) -> int:
        return "a+b"

    with pytest.raises(
        TypeError, match="Return value expected <class 'int'>, got <class 'str'>"
    ):
        add(1, 2)


def test_validate_no_annotation_skips():
    @validate_types
    def add(a: int, b) -> int:
        return 3

    assert add(1, "2") == 3


def test_validate_no_annotations_at_all():
    @validate_types
    def add(a, b):
        return a + b

    assert add(1, 2) == 3

def test_validate_preserves_function_name():
    @validate_types
    def add(a, b):
        return a + b

    assert add.__name__ == "add" 