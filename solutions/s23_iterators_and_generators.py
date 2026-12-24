"""Section 23: Iterators and Generators."""
# Try the questions yourself before reading these answers.


# Q2. Step through a list manually using iter() and next().
def q02():
    it = iter([1, 2])
    print(next(it), next(it), next(it, "end"))


# Q3. Imitate a for loop with while, iter(), next() and StopIteration.
def q03():
    it = iter("abc")
    while True:
        try:
            ch = next(it)
        except StopIteration:
            break
        print(ch)


# Q4. Create a custom iterator class using __iter__() and __next__().
def q04():
    class CountDown:
        def __init__(self, start):
            self.current = start
        def __iter__(self):
            return self
        def __next__(self):
            if self.current <= 0:
                raise StopIteration
            self.current -= 1
            return self.current + 1
    print(list(CountDown(3)))


# Q5. Write a generator that yields squares up to n.
#
# Write the generator `squares_up_to(n)`. Generator of squares that are <= n.
def squares_up_to(n):
    i = 1
    while i * i <= n:
        yield i * i
        i += 1


# Q6. Trace a generator with prints to show when each yield runs.
def q06():
    def steps():
        print("start")
        yield 1
        print("resumed")
        yield 2
        print("finished")
    for value in steps():
        print("got", value)


# Q7. Write an infinite Fibonacci generator and take the first 10 values.
#
# Write `fib_forever()`. Infinite generator with no arguments.
def fib_forever():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# Q8. Compare a normal function and a generator for producing a million numbers.
def q08():
    import sys
    def numbers_list(n):
        return [i for i in range(n)]
    def numbers_gen(n):
        for i in range(n):
            yield i
    print(sys.getsizeof(numbers_list(1_000_000)), sys.getsizeof(numbers_gen(1_000_000)))


if __name__ == "__main__":
    q02()
    q03()
    q04()
    q06()
    q08()
