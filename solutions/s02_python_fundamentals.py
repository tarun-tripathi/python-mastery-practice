"""Section 2: Python Fundamentals."""
# Try the questions yourself before reading these answers.


# Q1. Create variables of type int, float, complex and bool, then print each value and
# type().
def q01():
    for value in (10, 2.5, 3 + 4j, True):
        print(value, type(value).__name__)


# Q2. Use id() to check two variables holding the same value. Explain what you see.
def q02():
    a = 100
    b = 100
    print(id(a), id(b), a is b)  # usually True: CPython caches small integers, so never rely on it


# Q3. Create several variables in one line, then assign one value to several variables.
def q03():
    a, b, c = 1, 2, 3
    x = y = z = 0
    print(a, b, c, x, y, z)


# Q6. Check whether a string is a valid identifier and not a keyword.
#
# Example:
# "for" -> False
def q06():
    import keyword
    def is_valid_name(text):
        return text.isidentifier() and not keyword.iskeyword(text)
    for text in ("total_1", "for", "2name", "my-var"):
        print(text, is_valid_name(text))


# Q7. Show the result of bool() for 0, 1, "", " ", [], [0], None and 0.0.
def q07():
    for value in (0, 1, "", " ", [], [0], None, 0.0):
        print(repr(value), bool(value))  # empty, zero and None are False


# Q8. Convert between int, float, str, list, tuple and set. Note one conversion that fails.
def q08():
    print(int("42"), float("2.5"), str(99))
    print(list("abc"), tuple([1, 2]), set([1, 1, 2]))
    try:
        int("2.5")  # fails: use int(float("2.5"))
    except ValueError as error:
        print(error)


# Q9. Create a complex number and print its real part, imaginary part and conjugate.
def q09():
    z = 3 + 4j
    print(z.real, z.imag, z.conjugate())


# Q11. Print the first, last and middle character of a string using positive and negative
# indexes.
def q11():
    s = "Python"
    print(s[0], s[-1], s[len(s) // 2])


# Q12. Predict then check for s = "PythonProgramming": s[0:6], s[6:], s[::2], s[::-1],
# s[-4:-1], s[5:2].
def q12():
    s = "PythonProgramming"
    print(s[0:6], s[6:], s[::2], s[::-1], s[-4:-1], repr(s[5:2]), sep="\n")


# Q13. Apply indexing and slicing to a list and a tuple. Which of the five data types cannot
# be indexed?
def q13():
    items = [1, 2, 3, 4]
    pair = (1, 2, 3, 4)
    print(items[0], items[1:3], pair[-1], pair[::-1])
    # sets and dictionaries do not support positional indexing or slicing


# Q14. Replace a part of a list using slice assignment.
def q14():
    items = [1, 2, 3, 4, 5]
    items[1:3] = [20, 30, 35]
    print(items)


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q06()
    q07()
    q08()
    q09()
    q11()
    q12()
    q13()
    q14()
