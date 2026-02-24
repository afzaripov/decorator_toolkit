from decorators import *

attempt_count = 0

@timer
@cache()
@validate_types
def heavy_sum(n: int):
    result = 0
    for i in range(n):
        result += i
    return result

@timer
@retry(max_attempts=3, delay=0.3, exceptions=(ConnectionError,))
def unstable_api():
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise ConnectionError("Simulated API error")
    return '{"status": "ok"}'



# [TIMER] heavy_sum took 0.289s
# 49999995000000
# [TIMER] heavy_sum took 0.000s
# 49999995000000
print(heavy_sum(10_000_000))
print(heavy_sum(10_000_000))


# [RETRY] Attempt 1 failed: Simulated API error. Retrying in 0.3s...
# [RETRY] Attempt 2 failed: Simulated API error. Retrying in 0.3s...
# [TIMER] unstable_api took 0.601s
# {"status": "ok"}
print(unstable_api())


# Argument n expected <class 'int'>, got <class 'str'>
try:
    print(heavy_sum("10_000_000"))
except TypeError as e:
    print(e)

