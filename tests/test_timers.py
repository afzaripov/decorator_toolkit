import pytest
from decorators import timer

def test_timer_returns_correct_value():
    @timer
    def add(a, b):
        return a + b
    
    assert add(2, 3) == 5


def test_timer_preserves_name():
    @timer
    def my_func():
        pass
    
    assert my_func.__name__ == "my_func"


def test_timer_prints_output(capsys):
    @timer
    def my_func():
        pass
    
    my_func()
    output = capsys.readouterr().out
    assert "my_func" in output
    assert "took" in output