"""Section 4: Input and Output."""
# Try the questions yourself before reading these answers.


# Q1. Read a name and age with input() and print them in one sentence. What type does
# input() return?
def q01():
    name = input("Name: ")
    age = input("Age: ")
    print(f"{name} is {age} years old")
    print(type(age).__name__)  # str


# Q2. Read two numbers on separate lines and print their sum.
def q02():
    a = float(input("First: "))
    b = float(input("Second: "))
    print(a + b)


# Q3. Read several space-separated integers in one line and store them in a list.
def q03():
    numbers = [int(x) for x in input("Numbers: ").split()]
    print(numbers)


# Q4. Read a list using eval(). Why is eval() risky on user input?
def q04():
    items = eval(input("List: "))  # eval runs ANY code typed by the user; prefer ast.literal_eval
    print(items)


# Q5. Use print() with sep, end and more than one value.
def q05():
    print(1, 2, 3, sep="-", end=" done\n")


# Q6. Print values using %, format() and f-strings.
def q06():
    name, score = "Asha", 91.456
    print("%s scored %.2f" % (name, score))
    print("{} scored {:.2f}".format(name, score))
    print(f"{name} scored {score:.2f}")


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
