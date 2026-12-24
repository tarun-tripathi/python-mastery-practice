"""Section 17: Polymorphism."""
# Try the questions yourself before reading these answers.


# Q1. Override a method and demonstrate polymorphism.
def q01():
    class Animal:
        def sound(self):
            return "..."
    class Dog(Animal):
        def sound(self):
            return "Woof"
    class Cat(Animal):
        def sound(self):
            return "Meow"
    for animal in (Dog(), Cat()):
        print(animal.sound())


# Q2. Implement __str__ and __eq__.
def q02():
    class Point:
        def __init__(self, x, y):
            self.x, self.y = x, y
        def __str__(self):
            return f"({self.x}, {self.y})"
        def __eq__(self, other):
            return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)
    print(Point(1, 2), Point(1, 2) == Point(1, 2))


# Q3. Python has no traditional method overloading. Show what happens with two methods of
# one name, then imitate it.
def q03():
    class Adder:
        def add(self, a):
            return a
        def add(self, a, b):  # replaces the first definition
            return a + b
    try:
        Adder().add(1)
    except TypeError as error:
        print(error)
    class Flexible:
        def add(self, *numbers):
            return sum(numbers)
    print(Flexible().add(1), Flexible().add(1, 2, 3))


# Q4. Monkey patch a method of a class at runtime, then restore it.
def q04():
    class Greeter:
        def hello(self):
            return "Hello"
    original = Greeter.hello
    Greeter.hello = lambda self: "Namaste"
    print(Greeter().hello())
    Greeter.hello = original
    print(Greeter().hello())


# Q5. Overload +, <, and len() for a custom class.
def q05():
    class Bag:
        def __init__(self, items):
            self.items = items
        def __add__(self, other):
            return Bag(self.items + other.items)
        def __lt__(self, other):
            return len(self) < len(other)
        def __len__(self):
            return len(self.items)
    a, b = Bag([1]), Bag([2, 3])
    print(len(a + b), a < b)


# Q6. Show duck typing with two unrelated classes that share a method name.
def q06():
    class Duck:
        def speak(self):
            print("Quack")
    class Person:
        def speak(self):
            print("Hi")
    for thing in (Duck(), Person()):
        thing.speak()  # only the method matters, not the type


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
