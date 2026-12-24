"""Section 15: User-Defined Functions and Recursion."""
# Try the questions yourself before reading these answers.


# Q1. Write a function without arguments and without a return value.
def q01():
    def greet():
        print("Hello")
    greet()


# Q2. Write a function without arguments that returns a value.
def q02():
    def get_pi():
        return 3.14159
    print(get_pi())


# Q3. Write a function with arguments and no return value. What does calling it give back?
def q03():
    def greet(name):
        print("Hello", name)
    print(greet("Asha"))  # a function without return gives None


# Q4. Write a function with arguments and a return value.
def q04():
    def add(a, b):
        return a + b
    print(add(2, 3))


# Q5. Write a function with a default argument and call it both ways.
def q05():
    def power(base, exponent=2):
        return base ** exponent
    print(power(3), power(3, 3))


# Q6. Call one function using positional and then keyword arguments.
def q06():
    def introduce(name, age):
        print(name, age)
    introduce("Asha", 22)
    introduce(age=22, name="Asha")


# Q7. Write add_all(*args) that returns the total.
#
# Write `add_all(*args)`.
def add_all(*args):
    return sum(args)


# Q8. Write show_profile(kwargs) that prints each key and value.
def q08():
    def show_profile(**kwargs):
        for key, value in kwargs.items():
            print(key, value)
    show_profile(name="Asha", city="Pune")


# Q9. Return the sum, difference and product from one function.
#
# Write `sum_diff_product(a, b)`. Return (a+b, a-b, a*b).
def sum_diff_product(a, b):
    return a + b, a - b, a * b


# Q10. Show positional-only (/) and keyword-only (*) parameters.
def q10():
    def demo(a, b, /, c, *, d):
        print(a, b, c, d)
    demo(1, 2, 3, d=4)


# Q11. Unpack a list into a function call with * and a dictionary with .
def q11():
    def show(a, b, c):
        print(a, b, c)
    show(*[1, 2, 3])
    show(**{"a": 1, "b": 2, "c": 3})


# Q12. Show the bug caused by def f(x, items=[]), then fix it.
def q12():
    def buggy(x, items=[]):  # one default list is shared by all calls
        items.append(x)
        return items
    print(buggy(1), buggy(2))
    def fixed(x, items=None):
        items = [] if items is None else items
        items.append(x)
        return items
    print(fixed(1), fixed(2))


# Q13. Show local and global scope, including the global keyword.
count = 0

def q13():
    local_value = 10
    global count
    count += 1
    print(local_value, count)


# Q14. Change an outer function's variable using nonlocal.
def q14():
    def outer():
        value = 1
        def inner():
            nonlocal value
            value += 1
        inner()
        return value
    print(outer())


# Q16. Write a closure make_multiplier(n).
#
# Example:
# make_multiplier(3)(5) -> 15
#
# Write `make_multiplier(n)`.
def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply


# Q17. Find a factorial using recursion. Return None for negatives.
#
# Write `rec_factorial(n)`.
def rec_factorial(n):
    if n < 0:
        return None
    return 1 if n < 2 else n * rec_factorial(n - 1)


# Q18. Find the nth Fibonacci number with recursion and use it to build the first n terms.
#
# Write `rec_fib_series(n)`. Return the first n terms.
def rec_fib(n):
    return n if n < 2 else rec_fib(n - 1) + rec_fib(n - 2)

def rec_fib_series(n):
    return [rec_fib(i) for i in range(n)]


# Q19. Find the sum of digits using recursion.
#
# Write `rec_digit_sum(n)`. n is 0 or more.
def rec_digit_sum(n):
    return n if n < 10 else n % 10 + rec_digit_sum(n // 10)


# Q20. Reverse a string using recursion.
#
# Write `rec_reverse(text)`.
def rec_reverse(text):
    return text if len(text) < 2 else rec_reverse(text[1:]) + text[0]


# Q21. Check a palindrome using recursion.
#
# Write `rec_is_palindrome(text)`. Return True or False.
def rec_is_palindrome(text):
    if len(text) < 2:
        return True
    return text[0] == text[-1] and rec_is_palindrome(text[1:-1])


# Q22. Calculate a^b using fast recursion (halve the power each time).
#
# Write `fast_power(a, b)`. b is 0 or more.
def fast_power(a, b):
    if b == 0:
        return 1
    half = fast_power(a, b // 2)
    return half * half if b % 2 == 0 else half * half * a


# Q23. Flatten a nested list of any depth.
#
# Example:
# [1,[2,[3,4]],5] -> [1,2,3,4,5]
#
# Write `flatten(items)`.
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


# Q24. Speed up recursive Fibonacci with memoization.
#
# Example:
# fib(50) -> 12586269025
#
# Write `memo_fib(n)`. fib(0)=0, fib(1)=1.
def memo_fib(n, memo=None):
    memo = {} if memo is None else memo
    if n < 2:
        return n
    if n not in memo:
        memo[n] = memo_fib(n - 1, memo) + memo_fib(n - 2, memo)
    return memo[n]


# Q25. Write a recursive function without a base condition mentally: what error occurs and
# why?
def q25():
    def endless(n):
        return endless(n + 1)
    try:
        endless(0)
    except RecursionError as error:
        print("RecursionError:", error)  # without a base case the call stack overflows


# Q26. Print 1 to n and then n to 1 using recursion.
#
# Write `up_and_down(n)`. Return a list: 1..n then n..1.
def up_and_down(n):
    if n == 0:
        return []
    def inner(i):
        return [i, i] if i == n else [i] + inner(i + 1) + [i]
    return inner(1)


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
    q08()
    q10()
    q11()
    q12()
    q13()
    q14()
    q25()
