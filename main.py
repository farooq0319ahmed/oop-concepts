# Object-Oriented Programming (OOP) Concepts in Python assignments
# 1. Using self
# Assignment:
# Create a class Student with attributes name and marks. Use the self keyword to initialize these values via a constructor. Add a method display() that prints student details.

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def display(self):
        return (f'Name: {self.name}, Marks: {self.marks}')

student1:Student = Student("Farooq Ahmed",95)
student2:Student = Student("Ali Khan",85)
print("Student 1 Details:",student1.display())
print(student1.name,student1.marks)
print("Student 2 Details:",student2.display())

# 2. Using cls
# Assignment:
# Create a class Counter that keeps track of how many objects have been created. Use a class variable and a class method with cls to manage and display the count.

class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1

    @classmethod
    def display_count(cls):
        return f'Total objects created: {cls.count}'
    
obj1 : Counter = Counter()
obj2 : Counter = Counter()
obj3 : Counter = Counter()
print(Counter.display_count())

# 3. Public Variables and Methods
# Assignment:
# Create a class Car with a public variable brand and a public method start(). Instantiate the class and access both from outside the class.

class Car:
    def __init__(self,brand):
        self.brand = brand
    def start(self):
        return f'{self.brand} is starting.'
    
car:Car = Car("Toyota")
print(car.brand)
print(car.start())

# 4. Class Variables and Class Methods
# Assignment:
# Create a class Bank with a class variable bank_name. Add a class method change_bank_name(cls, name) that allows changing the bank name. Show that it affects all instances.

class Bank:
    bank_name = "ABC Bank"

    @classmethod
    def change_bank_name(cls,name):
        cls.bank_name = name

b1:Bank = Bank()
print(b1.bank_name)
b2:Bank = Bank()
print(b2.bank_name)
Bank.change_bank_name("XYZ Bank")
print(b1.bank_name)
print(b2.bank_name)


# 5. Static Variables and Static Methods
# Assignment:
# Create a class MathUtils with a static method add(a, b) that returns the sum. No class or instance variables should be used.

class Mathutils:
    @staticmethod
    def add(a,b):
        return a + b
    
print(Mathutils.add(5,10))

# 6. Constructors and Destructors
# Assignment:
# Create a class Logger that prints a message when an object is created (constructor) and another message when it is destroyed (destructor).

class Logger:
    def __init__(self):
        print("Logger object created.")

    # def __del__(self):
    #    print("Logger object destroyed.")

log:Logger = Logger()
del log


# 7. Access Modifiers: Public, Private, and Protected
# Assignment:
# Create a class Employee with:

# a public variable name,

# a protected variable _salary, and

# a private variable __ssn.

# Try accessing all three variables from an object of the class and document what happens.

class Employee:
    def __init__(self,name,salary,ssn):
        self.name = name
        self._salary = salary
        self.__ssn = ssn

emp1 : Employee = Employee("Farooq Ahmed",50000,"123-45-6789")
print(emp1.name)
print(emp1._salary)
# print(emp1.__ssn)
print(emp1._Employee__ssn)

# 8. The super() Function
# Assignment:
# Create a class Person with a constructor that sets the name. Inherit a class Teacher from it, add a subject field, and use super() to call the base class constructor.

class Person:
    def __init__(self,name):
        self.name = name

class Teacher(Person):
    def __init__(self,name,subject):
        super().__init__(name)
        self.subject = subject

teacher: Teacher = Teacher("Farooq Ahmed","Mathematics")
print(f'Name: {teacher.name}, Subject: {teacher.subject}')

# 9. Abstract Classes and Methods
# Assignment:
# Use the abc module to create an abstract class Shape with an abstract method area(). Inherit a class Rectangle that implements area().

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self,height,width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width
    
rect1 :Rectangle = Rectangle(5.8,10.6)
print(f'Area of Rectangle: {rect1.area()}')

# 10. Instance Methods
# Assignment:
# Create a class Dog with instance variables name and breed. Add an instance method bark() that prints a message including the dog's name.

class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed
    def bark(self):
        return(f'{self.name} says wooofff!')
    
dog :Dog = Dog("Tommy","Labrador")
print(dog.bark())
