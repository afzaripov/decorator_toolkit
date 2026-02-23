import pytest

from unittest.mock import patch
from decorators import retry



def test_retry_success_first_attempt():
        @retry(max_attempts=1, delay=1.0, exceptions=(ValueError,))
        def successed():
            return True

        assert successed() == True


def test_retry_success_after_failures():
    with patch("decorators.retry.time.sleep") as mock_sleep:
        attempts = 0
        
        @retry(max_attempts=3, delay=1.0, exceptions=(ValueError,))
        def unstable():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("not yet")
            return "success"
        
        assert unstable()=='success'

def test_retry_raises_after_all_attempts(capsys):
    with patch("decorators.retry.time.sleep") as mock_sleep:
        attempts = 0

        @retry(max_attempts=2, delay=1.0, exceptions=(ValueError,))
        def unstable():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("not yet")
            return "success"
        
        with pytest.raises(ValueError):
            unstable()
        
        captured = capsys.readouterr()
        assert "All 2 attempts failed" in captured.out
        
def test_retry_preserves_function_name():
    @retry(max_attempts=1, delay=0.1, exceptions=(ValueError,))
    def my_func():
        pass
    
    assert my_func.__name__ == "my_func"