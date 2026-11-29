'''
Operator Overloading in Python
1. What is Operator Overloading?
Operator overloading in Python is a feature that allows us to define how operators such as +, -, *, /, ==, <, etc., behave when applied to objects of a user-defined class.

In simple words, operator overloading allows us to use operators with objects just like we use them with built-in data types.


How does operator overloading work?
Python uses special methods, also called magic methods or dunder methods, to implement operator overloading.

These methods begin and end with double underscores (__).

For example:
Operator	Special method	Purpose
+ - __add__() - Addition
- - __sub__() - Subtraction
* - __mul__() - Multiplication
/ - __truediv__() - Division
// - __floordiv__() - Floor division
% - __mod__() - Modulus
** - __pow__() - Power
== - __eq__() - Equal to
!= - __ne__() - Not equal to
<  - __lt__() - Less than
> - __gt__() - Greater than
<= - __le__() - Less than or equal to
>= - __ge__() - Greater than or equal to
+= - __iadd__() - Add and assign
-= - __isub__() - Subtract and assign

'''

# Example of operator overloading :
class Vector:
	def __init__(self, i, j, k):
		self.i = i
		self.j = j
		self.k = k
	def __str__(self):
		return f"{self.i}i + {self.j}j + {self.k}k"
	def __add__(self, x):
		return Vector(self.i + x.i, self.j + x.j, self.k + x.j)

v1 = Vector(3, 5, 6)
print(v1)

v2 = Vector(1, 2, 9)
print(v2)

print(v1 + v2)


# Complete example of operator overloading - The following program demonstrates multiple operators in a single class.
class Calculator:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Calculator(self.value + other.value)

    def __sub__(self, other):
        return Calculator(self.value - other.value)

    def __mul__(self, other):
        return Calculator(self.value * other.value)

    def __truediv__(self, other):
        return Calculator(self.value / other.value)

    def display(self):
        print("Result:", self.value)


a = Calculator(20)
b = Calculator(10)

c = a + b
c.display()
d = a - b
d.display()
e = a * b
e.display()
f = a / b
f.display()

'''
Advantages of operator overloading
1. Code readability: Makes code easier to understand.
2. Code reusability: Allows operators to work with user-defined objects.
3. Simplicity: Reduces the need to call separate methods for operations.
4. Flexibility: We can define the behaviour of operators according to our requirements.
5. Improved programming: Makes user-defined classes behave more like built-in data types.

Operator overloading in Python is achieved using special methods (magic methods).
For example, __add__() overloads +, __sub__() overloads -, and __mul__() overloads *.
These methods allow operators to work with user-defined class objects.

'''
