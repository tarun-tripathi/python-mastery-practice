"""Section 20: Functional Programming and Lambda."""
# Try the questions yourself before reading these answers.


# Q1. Write a lambda to find the cube of a number.
#
# Assign your lambda to `cube`.
cube = lambda x: x ** 3


# Q2. Write a lambda returning positive, negative or zero.
#
# Assign your lambda to `sign_of`. Return "positive", "negative" or "zero".
sign_of = lambda n: "positive" if n > 0 else "negative" if n < 0 else "zero"


# Q3. Write a lambda to find the smaller of two numbers.
#
# Assign your lambda to `smaller`. Return the value.
smaller = lambda a, b: a if a <= b else b


# Q4. Write a lambda for the area of a rectangle.
#
# Assign your lambda to `rect_area`. (length, breadth)
rect_area = lambda length, breadth: length * breadth


# Q5. Write a lambda for simple interest.
#
# Assign your lambda to `simple_interest`. (p, r, t)
simple_interest = lambda p, r, t: p * r * t / 100


# Q6. Write a lambda to check whether a string starts with a vowel.
#
# Assign your lambda to `starts_vowel`. Return True or False.
starts_vowel = lambda text: text[:1].lower() in tuple("aeiou")


# Q7. Sort (name, marks) tuples by marks using sorted() with a lambda key.
#
# Assign your lambda to `sort_by_marks`. Return the sorted list of (name, marks).
sort_by_marks = lambda records: sorted(records, key=lambda r: r[1])


# Q8. Use map() and filter() with lambdas to square only the even numbers.
#
# Assign your lambda to `even_squares_fn`. Takes a list.
even_squares_fn = lambda numbers: list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers)))


# Q9. Convert a list of Celsius values to Fahrenheit using map().
#
# Assign your lambda to `to_fahrenheit`. Takes a list of Celsius values.
to_fahrenheit = lambda values: list(map(lambda c: c * 9 / 5 + 32, values))


# Q10. Keep only the names longer than 4 letters using filter().
#
# Assign your lambda to `long_names`. Takes a list.
long_names = lambda names: list(filter(lambda n: len(n) > 4, names))


# Q11. Find the sum, product and largest value using reduce().
#
# Assign your lambda to `reduce_stats`. Non-empty list. Return (sum, product, largest).
from functools import reduce
reduce_stats = lambda numbers: (
    reduce(lambda a, b: a + b, numbers),
    reduce(lambda a, b: a * b, numbers),
    reduce(lambda a, b: a if a > b else b, numbers),
)


# Q12. Use map() with two lists.
#
# Assign your lambda to `add_pairs`. Takes two equal-length lists.
add_pairs = lambda a, b: list(map(lambda x, y: x + y, a, b))
