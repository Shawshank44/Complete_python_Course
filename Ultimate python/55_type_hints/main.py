'''
Type Hints in Python
Type hints in Python allow you to specify the expected data types of variables, function parameters, and return values.
They make code easier to read, maintain, debug, and understand.
Python is dynamically typed, so type hints are optional and generally aren't enforced at runtime.

'''

from typing import Callable, Any

# 1. Basic type hints
name: str = "Alice"
age: int = 25
salary: float = 50000.50
is_active: bool = True



# Function type hints - You can specify the types of function arguments and return values.
def add(a: int, b: int) -> int:
    return a + b
result = add(10, 20)
print(result)

'''
Here:
- a: int means a should be an integer.
- b: int means b should be an integer.
- -> int means the function is expected to return an integer.

'''

# Collection type hints - Python supports type hints for collections.

# List
numbers: list[int] = [1, 2, 3]

# Tuple
person: tuple[str, int] = ("Alice", 25)

# Dictionary
users: dict[str, int] = {
    "Alice": 25,
    "Bob": 30
}

# Set
unique_numbers: set[int] = {1, 2, 3}


# Optional types - Sometimes a variable or function parameter can contain either a value or None.
# Use the | operator.
def get_name() -> str | None:
    return None

# Union types - A variable can accept multiple possible types.
def process(value: int | str) -> str:
    return value

# Here, value can be either an integer or a string.
print(process(12))
print(process("process"))


# Type hints with dictionaries and lists - You can also use type hints in more complex data structures.
def get_users() -> list[dict[str, str]]:
    return [
        {"name": "Alice", "city": "Bangalore"},
        {"name": "Bob", "city": "Mumbai"}
    ]

'''
The return type means:
- A list
- Containing dictionaries
- With string keys and string values.

'''

# Type aliases - If a type definition is lengthy, you can create an alias.
User = dict[str, str]
def get_user() -> User:
    return {
        "name": "Alice",
        "city": "Bangalore"
    }
print(get_user())


# Type hints with classes - You can specify custom classes as types.
class User:
    def __init__(self, name: str):
        self.name = name


def display_user(user: User) -> None:
    print(user.name)

user = User("john doe")
print(display_user(user))


# Callable type hints - You can specify that a parameter should be a function.
def calculate(
    a: int,
    b: int,
    operation: Callable[[int, int], int]
) -> int:
    return operation(a, b)

result = calculate(10, 20, lambda x, y: x + y)

# Type hints with Any - Sometimes you don't know what type of data a variable will contain.
def process_data(data: Any) -> Any:
    return data


'''
Quick reference :

| Syntax              | Meaning                                        |
| ------------------- | ---------------------------------------------- |
| `x: int`            | Integer                                        |
| `x: str`            | String                                         |
| `x: list[int]`      | List of integers                               |
| `x: dict[str, int]` | Dictionary with string keys and integer values |
| `x: int \\| str`    | Integer or string                              |
| `x: str \\| None`   | String or None                                 |
| `-> bool`           | Returns a boolean                              |
| `-> None`           | Returns nothing meaningful                     |
| `Any`               | Any type                                       |
| `Callable`          | Function type                                  |

Tools for checking type hints
Python doesn't enforce type hints automatically. You can use static type checkers:
- mypy – Checks whether your code follows its type annotations.
- Pyright – Fast static type checker.
- Pylance – Provides type checking and IntelliSense in VS Code.

Recommendation: Learn basic types, function annotations, collections, Optional, Union, and Callable first.
These cover most everyday Python development.

'''
