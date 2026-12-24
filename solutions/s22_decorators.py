"""Section 22: Decorators."""
# Try the questions yourself before reading these answers.


# Q1. Store functions in a list and a dictionary, then call them.
def q01():
    functions = [len, max]
    actions = {"upper": str.upper, "lower": str.lower}
    for f in functions:
        print(f("abc"))
    print(actions["upper"]("abc"))


# Q2. Write a higher-order function that returns another function.
def q02():
    def power_of(n):
        def raise_to(x):
            return x ** n
        return raise_to
    print(power_of(2)(5))


# Q3. Write apply(func, numbers) that applies any function to each number.
def q03():
    def apply(func, numbers):
        return [func(n) for n in numbers]
    print(apply(abs, [-1, 2, -3]))


# Q4. Write a decorator that prints a function's name before running it.
def q04():
    def announce(func):
        def wrapper(*args, **kwargs):
            print("Running", func.__name__)
            return func(*args, **kwargs)
        return wrapper
    @announce
    def hello():
        print("Hello")
    hello()


# Q5. Write a decorator that measures running time.
def q05():
    import time
    def timed(func):
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            print(f"{func.__name__}: {time.perf_counter() - start:.6f}s")
            return result
        return wrapper
    @timed
    def total(n):
        return sum(range(n))
    print(total(100000))


# Q6. Write a decorator that works with any arguments and keeps the return value.
def q06():
    def logged(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            print(args, kwargs, "->", result)
            return result
        return wrapper
    @logged
    def add(a, b=0):
        return a + b
    add(1, b=2)


# Q7. Write a repeat(n) decorator that takes an argument.
def q07():
    def repeat(n):
        def decorator(func):
            def wrapper(*args, **kwargs):
                result = None
                for _ in range(n):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator
    @repeat(3)
    def hi():
        print("Hi")
    hi()


# Q8. Stack two decorators and explain the order.
def q08():
    def bold(func):
        return lambda: "<b>" + func() + "</b>"
    def italic(func):
        return lambda: "<i>" + func() + "</i>"
    @bold
    @italic
    def text():
        return "x"
    print(text())  # <b><i>x</i></b>: the nearest decorator applies first


# Q9. Use functools.wraps and show what changes without it.
def q09():
    from functools import wraps
    def plain(func):
        def wrapper():
            return func()
        return wrapper
    def kept(func):
        @wraps(func)
        def wrapper():
            return func()
        return wrapper
    @plain
    def a():
        pass
    @kept
    def b():
        pass
    print(a.__name__, b.__name__)  # wrapper b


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
