"""Section 13: Pattern Programming."""
# Try the questions yourself before reading these answers.


# Q1. Solid square of stars (n x n).
#
# Write `solid_square(n)`. Print it. No spaces between stars.
def solid_square(n):
    for _ in range(n):
        print("*" * n)


# Q2. Hollow square.
#
# Example:
# n=4: , *  *, *  *,
#
# Write `hollow_square(n)`. Print it. No spaces between stars.
def hollow_square(n):
    for i in range(n):
        print("*" * n if i in (0, n - 1) else "*" + " " * (n - 2) + "*")


# Q3. Left-aligned filled right triangle.
#
# Write `left_triangle(n)`. Print it. No spaces between stars.
def left_triangle(n):
    for i in range(1, n + 1):
        print("*" * i)


# Q4. Inverted filled right triangle.
#
# Write `inverted_triangle(n)`. Print it. No spaces between stars.
def inverted_triangle(n):
    for i in range(n, 0, -1):
        print("*" * i)


# Q5. Hollow right triangle.
#
# Write `hollow_triangle(n)`. Print it. Left-aligned.
def hollow_triangle(n):
    for i in range(1, n + 1):
        print("*" * i if i <= 2 or i == n else "*" + " " * (i - 2) + "*")


# Q6. Right-aligned star triangle.
#
# Write `right_aligned(n)`. Print it.
def right_aligned(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)


# Q7. Centred filled pyramid.
#
# Write `pyramid(n)`. Print it. Row i has 2i-1 stars.
def pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))


# Q8. Inverted centred pyramid.
#
# Write `inverted_pyramid(n)`. Print it. Centred.
def inverted_pyramid(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))


# Q9. Diamond with n rows in the upper half.
#
# Write `diamond(n)`. Print it. Centred.
def diamond(n):
    for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
        print(" " * (n - i) + "*" * (2 * i - 1))


# Q10. Hollow pyramid.
#
# Write `hollow_pyramid(n)`. Print it. Last row is solid.
def hollow_pyramid(n):
    for i in range(1, n + 1):
        if i in (1, n):
            row = "*" * (2 * i - 1)
        else:
            row = "*" + " " * (2 * i - 3) + "*"
        print(" " * (n - i) + row)


# Q11. Butterfly star pattern.
#
# Write `butterfly(n)`. Print it. 2n rows of width 2n.
def butterfly(n):
    for i in list(range(1, n + 1)) + list(range(n, 0, -1)):
        print("*" * i + " " * (2 * (n - i)) + "*" * i)


# Q12. Symbol pattern: an X shape and a plus shape in an n x n grid.
#
# Write `x_and_plus(n)`. Print it. n is odd. Print the X, one blank line, then the plus.
def x_and_plus(n):
    for i in range(n):
        print("".join("*" if j == i or j == n - 1 - i else " " for j in range(n)))
    print()
    for i in range(n):
        print("".join("*" if i == n // 2 or j == n // 2 else " " for j in range(n)))


# Q13. Number triangle: 1, then 1 2, then 1 2 3.
#
# Write `number_triangle(n)`. Print it. One space between numbers.
def number_triangle(n):
    for i in range(1, n + 1):
        print(*range(1, i + 1))


# Q14. Floyd's triangle: 1, then 2 3, then 4 5 6.
#
# Write `floyd(n)`. Print it. One space between numbers.
def floyd(n):
    value = 1
    for i in range(1, n + 1):
        print(*range(value, value + i))
        value += i


# Q15. Number pattern: 1, then 22, then 333.
#
# Write `repeat_numbers(n)`. Print it. n is at most 9.
def repeat_numbers(n):
    for i in range(1, n + 1):
        print(str(i) * i)


# Q16. Number pattern: 54321, then 5432, and so on down to 5.
#
# Write `falling_numbers(n)`. Print it. No spaces. n is at most 9.
def falling_numbers(n):
    for length in range(n, 0, -1):
        for value in range(n, n - length, -1):
            print(value, end="")
        print()


# Q17. 0-1 triangle: 1, then 0 1, then 1 0 1.
#
# Write `zero_one(n)`. Print it. One space between digits.
def zero_one(n):
    for i in range(n):
        print(*[(i + j + 1) % 2 for j in range(i + 1)])


# Q18. Pascal's triangle with n rows.
#
# Write `pascal(n)`. Print it. Centred: n-i leading spaces on row i, one space between
# numbers.
def pascal(n):
    row = [1]
    for i in range(n):
        print(" " * (n - i - 1) + " ".join(map(str, row)))
        row = [a + b for a, b in zip([0] + row, row + [0])]


# Q19. Number palindrome pyramid: 1, then 121, then 12321 (centred).
#
# Write `number_palindrome(n)`. Print it. Centred, no spaces between digits. n is at most 9.
def number_palindrome(n):
    for i in range(1, n + 1):
        numbers = list(range(1, i + 1)) + list(range(i - 1, 0, -1))
        print(" " * (n - i) + "".join(map(str, numbers)))


# Q20. Alphabet triangle: A, then A B, then A B C.
#
# Write `alphabet_triangle(n)`. Print it. One space between letters.
def alphabet_triangle(n):
    for i in range(1, n + 1):
        print(" ".join(chr(65 + j) for j in range(i)))


# Q21. Character pattern: A, then BB, then CCC.
#
# Write `repeat_letters(n)`. Print it.
def repeat_letters(n):
    for i in range(n):
        print(chr(65 + i) * (i + 1))


# Q22. Character pyramid: A, then ABA, then ABCBA (centred).
#
# Write `letter_pyramid(n)`. Print it. Centred, no spaces between letters.
def letter_pyramid(n):
    for i in range(n):
        left = "".join(chr(65 + j) for j in range(i + 1))
        print(" " * (n - i - 1) + left + left[-2::-1])
