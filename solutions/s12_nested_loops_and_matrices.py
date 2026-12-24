"""Section 12: Nested Loops and Matrices."""
# Try the questions yourself before reading these answers.


# Q1. Print all prime numbers from 1 to N by counting divisors.
#
# Write `primes_up_to(n)`. Return a list.
def primes_up_to(n):
    result = []
    for i in range(2, n + 1):
        count = 0
        for j in range(1, i + 1):
            if i % j == 0:
                count += 1
        if count == 2:
            result.append(i)
    return result


# Q2. Print all perfect numbers from 1 to N.
#
# Write `perfects_up_to(n)`. Return a list.
def perfects_up_to(n):
    result = []
    for i in range(2, n + 1):
        total = 0
        for j in range(1, i):
            if i % j == 0:
                total += j
        if total == i:
            result.append(i)
    return result


# Q3. Print the factorial of every number from 1 to N.
#
# Write `factorials_up_to(n)`. Return a list for 1 to n.
def factorials_up_to(n):
    result = []
    for i in range(1, n + 1):
        fact = 1
        for j in range(2, i + 1):
            fact *= j
        result.append(fact)
    return result


# Q4. Print every number from 1 to N with all its divisors.
#
# Write `divisor_map(n)`. Return {number: [divisors]}.
def divisor_map(n):
    return {i: [j for j in range(1, i + 1) if i % j == 0] for i in range(1, n + 1)}


# Q5. Print all pairs (i, j) from 1 to N whose sum equals N.
#
# Write `sum_pairs(n)`. Return (i, j) tuples with i <= j.
def sum_pairs(n):
    return [(i, j) for i in range(1, n + 1) for j in range(i, n + 1) if i + j == n]


# Q6. Print each character of a string with how many times it appears, using nested loops.
#
# Write `nested_char_count(text)`. Return a dictionary. No dict methods like count().
def nested_char_count(text):
    result = {}
    for ch in text:
        if ch not in result:
            count = 0
            for other in text:
                if other == ch:
                    count += 1
            result[ch] = count
    return result


# Q7. Add two matrices.
#
# Write `add_matrices(a, b)`. Same shape.
def add_matrices(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


# Q8. Find the transpose of a matrix.
#
# Write `transpose(m)`.
def transpose(m):
    return [[m[i][j] for i in range(len(m))] for j in range(len(m[0]))]


# Q9. Multiply two matrices (check that the sizes are compatible).
#
# Write `multiply_matrices(a, b)`. Return None if the sizes do not match.
def multiply_matrices(a, b):
    if len(a[0]) != len(b):
        return None
    result = [[0] * len(b[0]) for _ in a]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result


# Q10. Find the sum of each row and each column.
#
# Write `row_col_sums(m)`. Return (row_sums, column_sums).
def row_col_sums(m):
    rows = [sum(row) for row in m]
    cols = [sum(row[j] for row in m) for j in range(len(m[0]))]
    return (rows, cols)


# Q11. Find the largest element in a matrix.
#
# Write `matrix_max(m)`.
def matrix_max(m):
    best = m[0][0]
    for row in m:
        for value in row:
            if value > best:
                best = value
    return best


# Q12. Find the sum of both diagonals of a square matrix (count the centre once).
#
# Write `diagonal_sum(m)`. Square matrix.
def diagonal_sum(m):
    n, total = len(m), 0
    for i in range(n):
        total += m[i][i]
        if i != n - 1 - i:
            total += m[i][n - 1 - i]
    return total


# Q13. Rotate a square matrix 90 degrees clockwise.
#
# Write `rotate_matrix(m)`. Return a new matrix.
def rotate_matrix(m):
    n = len(m)
    return [[m[n - 1 - i][j] for i in range(n)] for j in range(n)]


# Q14. Print a matrix in spiral order.
#
# Example:
# [[1,2,3],[4,5,6],[7,8,9]] -> 1 2 3 6 9 8 7 4 5
#
# Write `spiral(m)`. Return a list.
def spiral(m):
    result = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        result += [m[top][j] for j in range(left, right + 1)]
        result += [m[i][right] for i in range(top + 1, bottom + 1)]
        if top < bottom:
            result += [m[bottom][j] for j in range(right - 1, left - 1, -1)]
        if left < right:
            result += [m[i][left] for i in range(bottom - 1, top, -1)]
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return result
