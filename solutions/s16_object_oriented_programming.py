"""Section 16: Object-Oriented Programming."""
# Try the questions yourself before reading these answers.


# Q1. Create a Student class with a constructor and a display method.
def q01():
    class Student:
        def __init__(self, name, marks):
            self.name, self.marks = name, marks
        def display(self):
            print(self.name, self.marks)
    Student("Asha", 88).display()


# Q2. Create a class Car with attributes and create two objects from it.
def q02():
    class Car:
        def __init__(self, brand, speed):
            self.brand, self.speed = brand, speed
    a, b = Car("Tata", 160), Car("Honda", 180)
    print(a.brand, b.speed)


# Q3. Add, change and delete an attribute of one object. Compare the __dict__ of both
# objects.
def q03():
    class Car:
        def __init__(self):
            self.brand = "Tata"
    a, b = Car(), Car()
    a.colour = "red"
    a.brand = "Kia"
    print(a.__dict__, b.__dict__)
    del a.colour
    print(a.__dict__)


# Q4. Write a constructor with default values.
def q04():
    class Account:
        def __init__(self, owner="Guest", balance=0):
            self.owner, self.balance = owner, balance
    print(Account().owner, Account("Asha", 500).balance)


# Q5. Show the difference between class and instance variables.
def q05():
    class Student:
        school = "ABC"  # shared by all objects
        def __init__(self, name):
            self.name = name  # separate for each object
    a, b = Student("A"), Student("B")
    Student.school = "XYZ"
    print(a.school, b.school, a.name, b.name)


# Q6. Count how many objects of a class were created.
def q06():
    class Item:
        count = 0
        def __init__(self):
            Item.count += 1
    Item(); Item()
    print(Item.count)


# Q7. Use @classmethod and @staticmethod.
def q07():
    class Date:
        def __init__(self, year):
            self.year = year
        @classmethod
        def from_text(cls, text):
            return cls(int(text[:4]))
        @staticmethod
        def is_leap(year):
            return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    print(Date.from_text("2026-01-01").year, Date.is_leap(2024))


# Q8. Build a class that allows method chaining.
#
# Example:
# Calc().add(5).mul(2).value -> 10
#
# Create class Calc with add(), mul() and a value attribute, starting at 0.
class Calc:
    def __init__(self):
        self.value = 0
    def add(self, n):
        self.value += n
        return self
    def mul(self, n):
        self.value *= n
        return self


# Q9. Show single inheritance.
def q09():
    class Animal:
        def eat(self):
            print("eating")
    class Dog(Animal):
        pass
    Dog().eat()


# Q10. Show multilevel inheritance.
def q10():
    class A:
        def a(self):
            print("A")
    class B(A):
        pass
    class C(B):
        pass
    C().a()


# Q11. Show multiple inheritance with the same method in both parents, then print the MRO.
def q11():
    class Father:
        def skill(self):
            print("driving")
    class Mother:
        def skill(self):
            print("cooking")
    class Child(Father, Mother):
        pass
    Child().skill()  # first parent wins
    print([c.__name__ for c in Child.__mro__])


# Q12. Show hierarchical inheritance.
def q12():
    class Shape:
        def name(self):
            print(type(self).__name__)
    class Circle(Shape):
        pass
    class Square(Shape):
        pass
    Circle().name(); Square().name()


# Q13. Show hybrid inheritance (diamond shape) and explain which method runs.
def q13():
    class A:
        def who(self):
            print("A")
    class B(A):
        def who(self):
            print("B")
    class C(A):
        def who(self):
            print("C")
    class D(B, C):
        pass
    D().who()  # B, because the MRO is D, B, C, A


# Q14. Inherit Manager from Employee and use super().
def q14():
    class Employee:
        def __init__(self, name, salary):
            self.name, self.salary = name, salary
    class Manager(Employee):
        def __init__(self, name, salary, team):
            super().__init__(name, salary)
            self.team = team
    print(Manager("Asha", 90000, 5).__dict__)


# Q15. Chain constructors across three levels using super().
def q15():
    class A:
        def __init__(self):
            print("A")
    class B(A):
        def __init__(self):
            super().__init__()
            print("B")
    class C(B):
        def __init__(self):
            super().__init__()
            print("C")
    C()


# Q16. Use isinstance() and issubclass().
def q16():
    class A:
        pass
    class B(A):
        pass
    print(isinstance(B(), A), issubclass(B, A), issubclass(A, B))


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
    q07()
    q09()
    q10()
    q11()
    q12()
    q13()
    q14()
    q15()
    q16()
