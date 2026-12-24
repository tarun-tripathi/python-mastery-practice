"""Section 19: Abstraction."""
# Try the questions yourself before reading these answers.


# Q1. Create an abstract Shape class with Circle and Rectangle.
def q01():
    from abc import ABC, abstractmethod
    class Shape(ABC):
        @abstractmethod
        def area(self):
            pass
    class Circle(Shape):
        def __init__(self, r):
            self.r = r
        def area(self):
            return 3.14159 * self.r ** 2
    class Rectangle(Shape):
        def __init__(self, a, b):
            self.a, self.b = a, b
        def area(self):
            return self.a * self.b
    print(Circle(1).area(), Rectangle(2, 3).area())


# Q2. Try to create an object of an abstract class and explain the error.
def q02():
    from abc import ABC, abstractmethod
    class Base(ABC):
        @abstractmethod
        def run(self):
            pass
    try:
        Base()
    except TypeError as error:
        print(error)  # abstract methods must be implemented first


# Q3. Create an abstract Payment class with two concrete classes.
def q03():
    from abc import ABC, abstractmethod
    class Payment(ABC):
        @abstractmethod
        def pay(self, amount):
            pass
    class Card(Payment):
        def pay(self, amount):
            return f"Card paid {amount}"
    class UPI(Payment):
        def pay(self, amount):
            return f"UPI paid {amount}"
    for method in (Card(), UPI()):
        print(method.pay(100))


if __name__ == "__main__":
    q01()
    q02()
    q03()
