"""Section 3: Operators."""
# Try the questions yourself before reading these answers.


# Q1. Take two numbers and show all arithmetic operators, including // and %.
def q01():
    a, b = 17, 5
    print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)


# Q2. Predict then check: -7 // 2, -7 % 2, 2  3  2, 10 / 5.
def q02():
    print(-7 // 2)      # -4 (rounds down)
    print(-7 % 2)       # 1
    print(2 ** 3 ** 2)  # 512 (right to left)
    print(10 / 5)       # 2.0


# Q3. Show every relational operator, then try a chained comparison such as 1 < x < 10.
def q03():
    a, b, x = 3, 5, 7
    print(a == b, a != b, a > b, a < b, a >= b, a <= b, 1 < x < 10)


# Q4. Predict then check: 0 or "a", 5 and 0, not [], "" or None. Explain short-circuiting.
def q04():
    print(0 or "a", 5 and 0, not [], repr("" or None))
    # `or` returns the first truthy value, `and` the first falsy one; the rest is not evaluated


# Q5. Show &, |, ^, ~, << and >> on 10 and 4, with their binary values.
def q05():
    a, b = 10, 4
    for label, value in (("&", a & b), ("|", a | b), ("^", a ^ b), ("~", ~a), ("<<", a << 1), (">>", a >> 1)):
        print(label, value, bin(value))


# Q6. Check whether a number is even using a bitwise operator.
def q06():
    for n in (4, 7):
        print(n, (n & 1) == 0)


# Q7. Swap two numbers using XOR.
def q07():
    a, b = 5, 9
    a ^= b
    b ^= a
    a ^= b
    print(a, b)


# Q8. Check whether a positive number is a power of 2 using &.
def q08():
    for n in (1, 8, 12):
        print(n, n > 0 and n & (n - 1) == 0)


# Q9. Use in and not in on a string, list and dictionary.
def q09():
    print("a" in "cat", 4 not in [1, 2], "name" in {"name": "A"})  # dict checks keys


# Q11. Start with x = 10 and apply every augmented assignment operator in turn.
def q11():
    x = 10
    x += 5; print(x)
    x -= 3; print(x)
    x *= 2; print(x)
    x //= 5; print(x)
    x **= 3; print(x)
    x %= 50; print(x)
    x /= 2; print(x)
    x = int(x)
    x &= 5; print(x)
    x |= 10; print(x)
    x ^= 3; print(x)
    x <<= 2; print(x)
    x >>= 1; print(x)


# Q12. Evaluate 10 + 3 * 2  2 > 20 and not 5 == 5, then explain precedence.
def q12():
    print(10 + 3 * 2 ** 2 > 20 and not 5 == 5)  # False
    # order: ** then * then + then comparisons then not then and


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
    q07()
    q08()
    q09()
    q11()
    q12()
