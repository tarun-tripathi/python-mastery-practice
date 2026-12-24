"""Section 18: Encapsulation."""
# Try the questions yourself before reading these answers.


# Q1. Build a BankAccount with private balance, deposit and withdraw.
def q01():
    class BankAccount:
        def __init__(self, balance=0):
            self.__balance = balance
        def deposit(self, amount):
            if amount <= 0:
                raise ValueError("amount must be positive")
            self.__balance += amount
        def withdraw(self, amount):
            if not 0 < amount <= self.__balance:
                raise ValueError("invalid amount")
            self.__balance -= amount
        def get_balance(self):
            return self.__balance
    account = BankAccount(100)
    account.deposit(50)
    account.withdraw(30)
    print(account.get_balance())


# Q2. Add a @property with validation.
def q02():
    class Student:
        def __init__(self, marks):
            self.marks = marks
        @property
        def marks(self):
            return self._marks
        @marks.setter
        def marks(self, value):
            if not 0 <= value <= 100:
                raise ValueError("marks must be 0 to 100")
            self._marks = value
    print(Student(75).marks)


# Q3. Show public, protected and private members and try to access each from outside.
def q03():
    class Demo:
        def __init__(self):
            self.public = 1
            self._protected = 2  # convention only
            self.__private = 3   # name mangled
    d = Demo()
    print(d.public, d._protected)
    try:
        print(d.__private)
    except AttributeError as error:
        print(error)


# Q4. Access a private member using its mangled name.
def q04():
    class Demo:
        def __init__(self):
            self.__secret = 42
    print(Demo()._Demo__secret)


# Q5. Write getter and setter methods with validation.
def q05():
    class Person:
        def __init__(self):
            self._age = 0
        def get_age(self):
            return self._age
        def set_age(self, age):
            if age < 0:
                raise ValueError("age cannot be negative")
            self._age = age
    p = Person()
    p.set_age(22)
    print(p.get_age())


# Q6. Create the same property using property() without the decorator.
def q06():
    class Person:
        def __init__(self):
            self._name = ""
        def get_name(self):
            return self._name
        def set_name(self, value):
            self._name = value.strip()
        name = property(get_name, set_name)
    p = Person()
    p.name = "  Asha "
    print(p.name)


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
