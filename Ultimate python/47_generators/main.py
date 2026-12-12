'''
Generators in Python
A generator in Python is a special type of function that allows you to generate values one at a time instead of returning all values at once.
Generators are memory-efficient because they produce values only when needed (lazy evaluation).

'''

# Normal function
def non_generator():
	l = list()
	for i in range(51):
		l.append(i)
	return l

print(non_generator())


# Generator function – uses yield
def generator():
	for i in range(10):
		yield i

# next() with generators - The next() function retrieves the next value from a generator.
gen = generator()
print(next(gen))
print(next(gen))
print(next(gen))

'''
What is yield?
- yield returns a value from a generator.
- It pauses the function execution.
- It remembers the function's state.
- When called again, execution resumes from where it stopped.

'''

# Generator expression - Similar to list comprehension, but uses parentheses instead of square brackets.
gen = (x*x for x in range(5))
print(list(gen))


# Real-world example - Imagine generating numbers from 1 to 1 million.
def get_numbers():
    for x in range(1000000):
        yield x

for num in get_numbers(): # Numbers are generated one at a time, making this more memory-efficient.
    print(num)


'''
Generator vs List :

| Feature     | List                       | Generator                  |
| ----------- | -------------------------- | -------------------------- |
| Memory      | Stores all values          | Generates values on demand |
| Keyword     | Not required               | `yield`                    |
| Execution   | Eager                      | Lazy                       |
| Access      | Indexing supported         | No direct indexing         |
| Reusability | Can iterate multiple times | Usually one-time iteration |

'''
