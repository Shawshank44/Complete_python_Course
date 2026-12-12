'''
Function caching in Python is a technique where you store the result of a function call so that when the function is called again with the same arguments,
Python returns the cached result instead of executing the function again.
This improves performance, especially for expensive computations, database queries, and recursive functions.

'''
import functools
import time

# Using functools.lru_cache - Python provides a built-in decorator called lru_cache in the functools module.
@functools.lru_cache(maxsize=300) # "None" if you do not want to set cache limits
def fx(n):
	time.sleep(5)
	return n*5


print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")

print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")
print(fx(61))
print("done for 61")


# Using @cache (Python 3.9+) - If you don't need to limit the cache size, use @cache.
@functools.cache
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(40))

# How to check cache statistics - Python provides a useful method called cache_info().
print(fx.cache_info())
print(fibonacci.cache_info())


# Clearing cache :
fx.cache_clear()
fibonacci.cache_clear()
print("cache cleared")


# Creating your own function cache - You can implement caching using a Python dictionary.
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args in cache:
            print("Fetching from cache")
            return cache[args]

        print("Computing result")
        result = func(*args)
        cache[args] = result

        return result

    return wrapper


@memoize
def multiply(a, b):
    return a * b

print(multiply(5, 10))
print(multiply(5, 10))


'''
Important differences

| Feature         | `@cache`   | `@lru_cache` |
| --------------- | ---------- | ------------ |
| Cache size      | Unlimited  | Configurable |
| LRU eviction    | No         | Yes          |
| Available since | Python 3.9 | Python 3.2   |
| Performance     | Excellent  | Excellent    |
| Clear cache     | Yes        | Yes          |

Important things to remember
1. Function arguments must be hashable when using cache or lru_cache.
2. Cached functions should ideally be pure functions (same input produces same output).
3. Avoid caching functions that depend on changing external state, such as current time or database contents, without a suitable invalidation strategy.
4. Cached results remain in memory until cleared or evicted.
5. lru_cache is thread-safe, but concurrent calls for the same uncached arguments can still execute more than once.

When should you use each approach?
- @cache: Recursive algorithms and computations where you want unlimited caching.
- @lru_cache: Database lookups, repeated computations, and situations where memory usage should be limited.
- Custom caching: When you need expiration (TTL), custom invalidation, or more control over cache behavior.

Understand the difference between memoization, caching, and LRU eviction. These are commonly discussed in Python developer interviews.

'''
