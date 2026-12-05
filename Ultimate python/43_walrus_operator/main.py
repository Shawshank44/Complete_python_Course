'''
The Walrus Operator (:=) in Python is an assignment expression introduced in Python 3.8.
It allows you to assign a value to a variable and use that value in the same expression.

Basic syntax:
( variable := expression )

'''
# Example without walrus operator
numbers = [1, 2, 3, 4, 5]
n = len(numbers)
if n > 3:
    print(f"List has {n} elements")

# Example with walrus operator
numbers = [1, 2, 3, 4, 5]
if (n := len(numbers)) > 3:
    print(f"List has {n} elements")

'''
Here:
- len(numbers) calculates the length.
- n := len(numbers) assigns the result to n.
- n > 3 checks the condition.

'''
# Using like variables
(w := "This is Walrus operator")
print(w)

# Common use cases
# In while loops :
while (data := input("Enter something: ")) != "quit":
    print(data)

# In list comprehensions
numbers = [1, 2, 3, 4, 5, 6]
result = [y for x in numbers if (y := x * 2) > 5]
print(result)

# Reading input or processing data
while (line := input("Enter text: ")) != "exit":
    print("You entered:", line)


'''
Difference between `=` and `:=` :

| Feature                              | `=`        | `:=`       |
| ------------------------------------ | ---------- | ---------- |
| Assignment                           | Yes        | Yes        |
| Returns assigned value in expression | No         | Yes        |
| Can be used inside conditions        | No         | Yes        |
| Introduced                           | Python 1.0 | Python 3.8 |

Important points
- It is called the Walrus Operator because := resembles the eyes and tusks of a walrus.
- Parentheses are often required when using it in conditions.
- It cannot replace normal assignment everywhere.
- It is useful for avoiding repeated calculations and making code concise.

'''
