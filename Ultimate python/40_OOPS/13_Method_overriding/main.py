'''
Method Overriding in Python
Method Overriding is an important concept in Python Object-Oriented Programming (OOP).
Method overriding occurs when a child class (derived class) defines a method that already exists in its parent class (base class) with the same method name.
The child class provides its own implementation of that method.
It is used to achieve Runtime Polymorphism in Python.

'''
# 1. Basic Syntax
class Parent:
    def show(self):
        print("This is the Parent class")


class Child(Parent):
    def show(self):
        print("This is the Child class")

obj = Child()
obj.show()


'''
Explanation:
- Parent is the parent class.
- Child is the child class that inherits from Parent.
- Both classes have a method named show().
- When we call obj.show(), the child class method is executed instead of the parent class method.

'''

# Method Overriding Using super() - The super() function is used to call the parent class method from the child class.
class Parent:
    def display(self):
        print("Parent class method")


class Child(Parent):
    def display(self):
        super().display()
        print("Child class method")

obj = Child()
obj.display()


# Method Overriding with Constructors - Constructors (__init__) can also be overridden in Python.
class Parent:
    def __init__(self):
        print("Parent constructor")


class Child(Parent):
    def __init__(self):
        super().__init__() # To execute both constructors
        print("Child constructor")

obj = Child()

'''
Advantages of Method Overriding
1. Runtime Polymorphism: Allows different classes to provide different implementations of the same method.
2. Code Reusability: Child classes can reuse parent class functionality using super().
3. Flexibility: Allows child classes to customize inherited methods.
4. Extensibility: Makes it easier to extend existing classes without modifying parent classes.

'''
# Best Example :
class Shape :
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def area(self):
        return self.x * self.y

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        super().__init__(radius, radius)
    def area(self):
        return 3.14 * super().area()

# rec = Shape(3,4)
# print(rec.area())

c = Circle(5)
print(c.area())
