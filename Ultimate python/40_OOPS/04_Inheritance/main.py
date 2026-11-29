'''
Complete Inheritance in Python
Inheritance is an important concept of Object-Oriented Programming (OOP) in Python.
It allows one class (child/derived class) to acquire the properties and methods of another class (parent/base class).

Inheritance promotes code reusability, extensibility, and maintainability.
Types of Inheritance in Python
Python supports five main types of inheritance:
1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance

'''

# Inheritance syntax :
class Parent:
    # Parent class properties and methods
    pass

class Child(Parent):
    # Child class properties and methods
    pass


'''
Here:
- Parent → Base class / Superclass
- Child → Derived class / Subclass
- Child(Parent) → Inheritance syntax

'''

# Single inheritance - One child class inherits from one parent class.
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d = Dog()
d.eat()
d.bark()

# Multilevel inheritance - A class inherits from a class that itself inherits from another class.
class Grandparent:
    def house(self):
        print("Grandparent owns a house")

class Parent(Grandparent):
    def car(self):
        print("Parent owns a car")

class Child(Parent):
    def bike(self):
        print("Child owns a bike")

obj = Child()
obj.house()
obj.car()
obj.bike()

# Multiple inheritance - One child class inherits from two or more parent classes.
class Father:
    def skills(self):
        print("Father: Gardening")

class Mother:
    def talents(self):
        print("Mother: Cooking")

class Child(Father, Mother):
    def own_skill(self):
        print("Child: Programming")

obj = Child()
obj.skills()
obj.talents()
obj.own_skill()


# Hierarchical inheritance - Multiple child classes inherit from the same parent class.
class Animal:
    def eat(self):
        print("Animals eat food")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Cat(Animal):
    def meow(self):
        print("Cat meows")

d = Dog()
c = Cat()
d.eat()
d.bark()
c.eat()
c.meow()


# Hybrid inheritance
# Hybrid inheritance is a combination of different inheritance types.
# Example: Combination of hierarchical and multiple inheritance.
class A:
    def method_a(self):
        print("Class A")

class B(A):
    def method_b(self):
        print("Class B")

class C(A):
    def method_c(self):
        print("Class C")

class D(B, C):
    def method_d(self):
        print("Class D")

obj = D()
obj.method_a()
obj.method_b()
obj.method_c()
obj.method_d()


# Constructor inheritance (__init__)
# The __init__() method initializes object attributes.
# If a child class does not define its own constructor, it can use the parent's constructor.
class Parent:
    def __init__(self):
        self.name = "Rahul"

class Child(Parent):
    def display(self):
        print(self.name)

obj = Child()
obj.display()


# super() keyword - super() is used to call a parent class's methods, especially its constructor.
class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")

obj = Child()

# super() constructor with parameters
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll No:", self.roll_no)

s = Student("Rahul", 20, 101)
s.display()


# Accessing parent attributes - A child class can access the parent's public attributes and methods.
class Parent:
    def __init__(self):
        self.x = 10

class Child(Parent):
    def display(self):
        print(self.x)

obj = Child()
obj.display()


# isinstance() and issubclass() - These are useful for checking inheritance relationships.
class Animal:
    pass

class Dog(Animal):
    pass

d = Dog()

# isinstance()
print(isinstance(d, Dog))
print(isinstance(d, Animal))
# issubclass()
print(issubclass(Dog,Animal))
print(issubclass(Animal, Dog))


# Method Resolution Order (MRO)
# In multiple inheritance, Python needs to determine which class's method should be called first.
class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(A):
    def show(self):
        print("C")

class D(B, C):
    pass

obj = D()
obj.show()
print(D.mro())

'''
Since D inherits from B first and C second, Python searches the method in this order:
D → B → C → A → object

'''


'''
Advantages of inheritance
1. Code reusability - write common code once.
2. Less duplication - avoid repeating methods and attributes.
3. Easy maintenance - update shared behavior in the parent class.
4. Extensibility - add new child classes easily.
5. Polymorphism - different child classes can implement the same method differently.
6. Logical organization - creates a relationship between related classes.

Disadvantages of inheritance
- Too many levels can make code difficult to understand.
- Changes in a parent class may affect child classes.
- Multiple inheritance can make method resolution confusing.
- Inheritance can create tight coupling between classes.
- It should not be used when classes don't have a meaningful "is-a" relationship.

Try these yourself to master inheritance:
1. Create a Vehicle parent class with a start() method. Create Car and Bike child classes.
2. Create a Person class with name and age. Inherit it into Student, adding marks.
3. Demonstrate method overriding using Animal, Dog, and Cat.
4. Demonstrate multiple inheritance using Father, Mother, and Child.
5. Create a multilevel inheritance example using Grandparent → Parent → Child.
6. Create an employee program using super() and constructors.
7. What is the difference between super() and self?
8. What is the difference between method overriding and method overloading?

Quick revision
Concept - Meaning
Inheritance - Child gets functionality from parent
class Child(Parent) - Inheritance syntax
super() - Access parent implementation through MRO
Overriding - Child redefines inherited method
Single - One parent, one child
Multilevel - Inheritance chain
Multiple - Multiple parents, one child
Hierarchical - One parent, multiple children
Hybrid - Combination of inheritance types
MRO	Order Python follows to find methods

Best way to learn: Practice each type by writing the code yourself, then modify the constructors and methods and observe the output.

'''
