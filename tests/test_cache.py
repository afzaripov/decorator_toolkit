from decorators import cache


def test_cache_returns_correct_value():
    @cache()
    def my_func(a, b):
        return a + b

    assert my_func(2, 3) == 5


def test_cache_info_returns_dict():
    @cache()
    def my_func(a, b):
        return a + b

    my_func(2, 3)
    assert isinstance(my_func.cache_info(), dict)


def test_cache_same_args_returns_cached():
    @cache()
    def my_func(a, b):
        return a + b

    my_func(2, 3)
    my_func(2, 3)

    assert my_func.cache_info()["hits"] == 1
    assert my_func.cache_info()["misses"] == 1


def test_cache_different_args_computed():
    @cache()
    def my_func(a, b):
        return a + b

    my_func(2, 3)
    my_func(2, 4)

    assert my_func.cache_info()["hits"] == 0
    assert my_func.cache_info()["misses"] == 2


def test_cache_evicts_oldest_when_full():
    @cache(max_size=2)
    def my_func(a, b):
        return a + b

    my_func(2, 3)
    my_func(2, 4)
    my_func(2, 5)

    assert my_func.cache_info()["misses"] == 3
    assert my_func.cache_info()["size"] == 2


def test_cache_preserves_function_name():
    @cache(max_size=2)
    def my_func(a, b):
        return a + b

    my_func(2, 3)

    assert my_func.__name__ == 'my_func'   