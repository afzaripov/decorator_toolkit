from functools import wraps
import time

def retry(max_attempts : int, delay: float, exceptions: tuple):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    result = func(*args, **kwargs)
                    return result
                except exceptions as e:
                    if attempt == max_attempts:
                        print(f"[RETRY] All {max_attempts} attempts failed for {func.__name__}")
                        raise e
                    print(f"[RETRY] Attempt {attempt} failed: {e}. Retrying in {delay}s...")
                    time.sleep(delay)
        return wrapper
    return decorator



        