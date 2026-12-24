"""Section 6: Looping Statements and Number Programs."""
# Try the questions yourself before reading these answers.


# Q1. Print numbers from 1 to N.
#
# Write `one_to_n(n)`. Return a list.
def one_to_n(n):
    return list(range(1, n + 1))


# Q2. Print numbers from N down to 1.
#
# Write `n_to_one(n)`. Return a list.
def n_to_one(n):
    return list(range(n, 0, -1))


# Q3. Print all even numbers from 1 to N.
#
# Write `evens_up_to(n)`. Return a list.
def evens_up_to(n):
    return list(range(2, n + 1, 2))


# Q4. Find the sum of the first N natural numbers.
#
# Write `natural_sum(n)`. Return the sum.
def natural_sum(n):
    return n * (n + 1) // 2


# Q5. Print the multiplication table of a number.
#
# Write `table(n)`. Return the 10 multiples as a list.
def table(n):
    return [n * i for i in range(1, 11)]


# Q6. Find the factorial of a number using a loop. Return None for negatives.
#
# Example:
# 5 -> 120, 0 -> 1
#
# Write `loop_factorial(n)`.
def loop_factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Q7. Return a list of all positive factors of n.
#
# Example:
# 28 -> [1, 2, 4, 7, 14, 28]
#
# Write `get_factors(n)`. n is positive.
def get_factors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


# Q8. Return the first n Fibonacci terms using a loop.
#
# Example:
# 7 -> [0, 1, 1, 2, 3, 5, 8]
#
# Write `fib_terms(n)`.
def fib_terms(n):
    terms, a, b = [], 0, 1
    for _ in range(n):
        terms.append(a)
        a, b = b, a + b
    return terms


# Q9. Find the power a^b without using  or pow().
#
# Write `power(a, b)`. b is 0 or more.
def power(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result


# Q10. Find the GCD of two numbers.
#
# Example:
# 6, 12 -> 6
#
# Write `gcd(a, b)`. Do not use math.gcd().
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# Q11. Find the LCM of two numbers.
#
# Example:
# 4, 6 -> 12
#
# Write `lcm(a, b)`. Both are positive.
def lcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    return a * b // x


# Q12. Count the number of digits in a number (handle 0 and negatives).
#
# Example:
# 0 -> 1
#
# Write `count_digits_of(n)`. Return the count.
def count_digits_of(n):
    n, count = abs(n), 1
    while n >= 10:
        n //= 10
        count += 1
    return count


# Q13. Find the sum of digits of a number.
#
# Write `digit_sum(n)`. Ignore the sign.
def digit_sum(n):
    n, total = abs(n), 0
    while n:
        total += n % 10
        n //= 10
    return total


# Q14. Find the product of digits of a number.
#
# Example:
# 105 -> 0
#
# Write `digit_product(n)`. Ignore the sign.
def digit_product(n):
    product = 1
    for ch in str(abs(n)):
        product *= int(ch)
    return product


# Q15. Reverse a number using arithmetic.
#
# Example:
# 1200 -> 21
#
# Write `reverse_number(n)`. n is 0 or more.
def reverse_number(n):
    reverse = 0
    while n:
        reverse = reverse * 10 + n % 10
        n //= 10
    return reverse


# Q16. Check whether a number is a palindrome.
#
# Example:
# 12321 -> True
#
# Write `is_palindrome_number(n)`. n is 0 or more. Return True or False.
def is_palindrome_number(n):
    original, reverse = n, 0
    while n:
        reverse = reverse * 10 + n % 10
        n //= 10
    return original == reverse


# Q17. Find the largest digit in a number.
#
# Write `largest_digit(n)`. Ignore the sign.
def largest_digit(n):
    largest = 0
    for ch in str(abs(n)):
        if int(ch) > largest:
            largest = int(ch)
    return largest


# Q18. Find the second largest distinct digit, or -1.
#
# Example:
# 52718 -> 7, 7777 -> -1
#
# Write `second_largest_digit(n)`. n is 0 or more.
def second_largest_digit(n):
    first = second = -1
    for ch in str(n):
        d = int(ch)
        if d > first:
            first, second = d, first
        elif second < d < first:
            second = d
    return second


# Q19. Count the even and odd digits in a number.
#
# Example:
# 1000 -> even 3, odd 1
#
# Write `even_odd_digits(n)`. Return (even_count, odd_count).
def even_odd_digits(n):
    even = odd = 0
    for ch in str(abs(n)):
        if int(ch) % 2 == 0:
            even += 1
        else:
            odd += 1
    return (even, odd)


# Q20. Convert a decimal number to binary without bin().
#
# Example:
# 13 -> "1101", 0 -> "0"
#
# Write `to_binary(n)`. n is 0 or more. Return a string.
def to_binary(n):
    bits = ""
    while n:
        bits = str(n % 2) + bits
        n //= 2
    return bits or "0"


# Q21. Convert a binary string back to decimal without int(x, 2).
#
# Example:
# "1101" -> 13
#
# Write `to_decimal(bits)`. Return an int.
def to_decimal(bits):
    value = 0
    for bit in bits:
        value = value * 2 + int(bit)
    return value


# Q22. Check whether a number is prime.
#
# Example:
# 1 -> False, 2 -> True, 97 -> True
#
# Write `is_prime(n)`. Return True or False.
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# Q23. Check whether a number is an Armstrong number (any number of digits).
#
# Example:
# 153 -> True, 9474 -> True
#
# Write `is_armstrong(n)`. n is 0 or more. Return True or False.
def is_armstrong(n):
    digits = str(n)
    return sum(int(d) ** len(digits) for d in digits) == n


# Q24. Check whether a number is a perfect number.
#
# Example:
# 6 -> True, 1 -> False
#
# Write `is_perfect(n)`. Return True or False.
def is_perfect(n):
    return n > 1 and sum(i for i in range(1, n) if n % i == 0) == n


# Q25. Check whether a number is a strong number (sum of digit factorials).
#
# Example:
# 145 -> True, 40585 -> True
#
# Write `is_strong(n)`. n is positive. Return True or False.
def is_strong(n):
    total = 0
    for ch in str(n):
        fact = 1
        for i in range(2, int(ch) + 1):
            fact *= i
        total += fact
    return total == n


# Q26. Check whether a number is automorphic (its square ends with the number).
#
# Example:
# 76 -> True
#
# Write `is_automorphic(n)`. n is 0 or more. Return True or False.
def is_automorphic(n):
    return str(n * n).endswith(str(n))


# Q27. Check whether a number is neon (digit sum of its square equals it).
#
# Example:
# 9 -> True
#
# Write `is_neon(n)`. n is 0 or more. Return True or False.
def is_neon(n):
    return sum(int(d) for d in str(n * n)) == n


# Q28. Check whether a number is a Harshad number (divisible by its digit sum).
#
# Example:
# 18 -> True, 19 -> False
#
# Write `is_harshad(n)`. n is positive. Return True or False.
def is_harshad(n):
    return n % sum(int(d) for d in str(n)) == 0


# Q29. Check whether a number is a happy number (repeatedly add squares of digits until 1).
#
# Example:
# 19 -> True, 2 -> False
#
# Write `is_happy(n)`. n is positive. Return True or False.
def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


# Q30. Find the first multiple of 7 in a range using break.
#
# Write `first_multiple_of_7(start, end)`. Both ends included. Return None if there is none.
def first_multiple_of_7(start, end):
    found = None
    for i in range(start, end + 1):
        if i % 7 == 0:
            found = i
            break
    return found


# Q31. Print 1 to 20 but skip multiples of 3 using continue.
#
# Write `skip_threes(n)`. Return the numbers 1 to n without multiples of 3, using continue.
def skip_threes(n):
    numbers = []
    for i in range(1, n + 1):
        if i % 3 == 0:
            continue
        numbers.append(i)
    return numbers


# Q32. Use pass as a placeholder and explain how it differs from continue.
def q32():
    for i in range(3):
        if i == 1:
            pass  # does nothing, so the print below still runs
        print(i)
    for i in range(3):
        if i == 1:
            continue  # skips the rest of this iteration
        print(i)


# Q33. Check whether a number is prime using for-else.
#
# Write `prime_for_else(n)`. Return True or False.
def prime_for_else(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            break
    else:
        return True
    return False


# Q34. Search a list using while-else. When does the else block run?
#
# Write `while_search(items, x)`. Return True or False.
def while_search(items, x):
    i = 0
    while i < len(items):
        if items[i] == x:
            break
        i += 1
    else:  # runs only when the loop ends without break
        return False
    return True


# Q35. Print the multiplication tables of 1 to 5 using nested for loops.
#
# Write `tables_1_to_5()`. Return a list of 5 lists, each with 10 multiples.
def tables_1_to_5():
    tables = []
    for i in range(1, 6):
        row = []
        for j in range(1, 11):
            row.append(i * j)
        tables.append(row)
    return tables


# Q36. Print a right triangle of stars using nested while loops.
#
# Write `while_triangle(n)`. Print n rows of * without spaces.
def while_triangle(n):
    row = 1
    while row <= n:
        col = 0
        while col < row:
            print("*", end="")
            col += 1
        print()
        row += 1


# Q37. Use range() with start, stop and a negative step.
#
# Write `countdown(start, stop, step)`. step is negative. Return list(range(...)).
def countdown(start, stop, step):
    return list(range(start, stop, step))


if __name__ == "__main__":
    q32()
