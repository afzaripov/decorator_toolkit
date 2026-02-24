from functools import wraps
from collections import OrderedDict


def cache(max_size: int = 128):
    def decorator(func):
        hits = 0
        misses = 0
        storage = OrderedDict()
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            if key in storage:
                nonlocal hits
                hits += 1
                return storage[key]
            result = func(*args, **kwargs)
            nonlocal misses
            misses += 1
            if len(storage) == max_size:
                storage.popitem(last=False)
            storage[key] = result
            return result
        
        def cache_info():
            return {'hits': hits, 'misses': misses, 'size': len(storage), 'max_size': max_size}

        wrapper.cache_info = cache_info

        return wrapper
    return decorator