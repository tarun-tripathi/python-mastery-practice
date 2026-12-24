"""Section 21: Comprehensions and Generator Expressions."""
# Try the questions yourself before reading these answers.


# Q1. Build squares of even numbers from 1 to 20 with a list comprehension.
#
# Write `comp_even_squares(limit)`. Even numbers from 1 to limit.
def comp_even_squares(limit):
    return [x * x for x in range(1, limit + 1) if x % 2 == 0]


# Q2. Label numbers "even" or "odd" using a conditional comprehension.
#
# Write `label_parity(numbers)`. Return a list of labels.
def label_parity(numbers):
    return ["even" if x % 2 == 0 else "odd" for x in numbers]


# Q3. Flatten a 2D list with one comprehension.
#
# Write `comp_flatten(grid)`.
def comp_flatten(grid):
    return [x for row in grid for x in row]


# Q4. Build a list of squares with a basic list comprehension.
#
# Write `comp_squares(n)`. Squares of 1 to n.
def comp_squares(n):
    return [i * i for i in range(1, n + 1)]


# Q5. Build all (i, j) pairs using a nested loop comprehension.
#
# Write `index_pairs(m, n)`. i in range(m), j in range(n).
def index_pairs(m, n):
    return [(i, j) for i in range(m) for j in range(n)]


# Q6. Build pairs from two lists where the two values differ.
#
# Write `different_pairs(a, b)`.
def different_pairs(a, b):
    return [(x, y) for x in a for y in b if x != y]


# Q7. In a nested comprehension, label each product "even" or "odd" using if-else.
#
# Write `product_labels(a, b)`. Return a flat list: "even"/"odd" for every x*y.
def product_labels(a, b):
    return ["even" if x * y % 2 == 0 else "odd" for x in a for y in b]


# Q8. Build a set of unique word lengths with a set comprehension.
#
# Write `unique_lengths(words)`. Return a set.
def unique_lengths(words):
    return {len(w) for w in words}


# Q9. Build a set of multiples of 3 or 5 with a conditional set comprehension.
#
# Write `multiples_3_or_5(n)`. Return a set, 1 to n.
def multiples_3_or_5(n):
    return {i for i in range(1, n + 1) if i % 3 == 0 or i % 5 == 0}


# Q10. Build a set of all characters from a list of words with a nested set comprehension.
#
# Write `all_chars(words)`. Return a set.
def all_chars(words):
    return {ch for word in words for ch in word}


# Q11. Build {word: length} with a dictionary comprehension.
#
# Write `comp_word_lengths(words)`.
def comp_word_lengths(words):
    return {w: len(w) for w in words}


# Q12. Invert a dictionary with a comprehension, keeping only values above a limit.
#
# Write `invert_above(d, limit)`. Return {value: key} for values above limit.
def invert_above(d, limit):
    return {v: k for k, v in d.items() if v > limit}


# Q13. Build a multiplication table as a nested dictionary comprehension.
#
# Write `nested_table(n)`. Return {i: {j: i*j}} for i in 1..n and j in 1..10.
def nested_table(n):
    return {i: {j: i * j for j in range(1, 11)} for i in range(1, n + 1)}


# Q14. Sum squares using a generator expression and compare its size with a list using
# sys.getsizeof().
#
# Write `sum_squares(n)`. 1 to n, using a generator expression.
def sum_squares(n):
    import sys
    squares_list = [i * i for i in range(1, n + 1)]
    squares_gen = (i * i for i in range(1, n + 1))
    assert sys.getsizeof(squares_gen) > 0 and sys.getsizeof(squares_list) > 0
    return sum(squares_gen)


# Q15. Use a generator expression with a condition.
#
# Write `first_even_above(numbers, limit)`. Return the first even number above limit, or
# None.
def first_even_above(numbers, limit):
    return next((x for x in numbers if x % 2 == 0 and x > limit), None)


# Q16. Use a nested generator expression to flatten a 2D list.
#
# Write `gen_flatten(grid)`. Return a list.
def gen_flatten(grid):
    return list(x for x in (y for row in grid for y in row))
