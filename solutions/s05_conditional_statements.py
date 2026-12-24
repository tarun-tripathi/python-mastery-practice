"""Section 5: Conditional Statements."""
# Try the questions yourself before reading these answers.


# Q1. Check if a number is positive.
#
# Write `is_positive(num)`. Return True or False.
def is_positive(num):
    return num > 0


# Q2. Check if a number is even.
#
# Write `is_even(num)`. Return True or False.
def is_even(num):
    return num % 2 == 0


# Q3. Check if a person is eligible to vote (age >= 18).
#
# Write `can_vote(age)`. Return True or False.
def can_vote(age):
    return age >= 18


# Q4. Print "Pass" if marks are 35 or more.
#
# Write `has_passed(marks)`. Return "Pass", or None otherwise.
def has_passed(marks):
    if marks >= 35:
        return "Pass"


# Q5. Check if a number is divisible by 5.
#
# Write `is_divisible_by_5(num)`. Return True or False.
def is_divisible_by_5(num):
    return num % 5 == 0


# Q6. Check if a character is a vowel.
#
# Write `is_vowel(ch)`. Return True or False. Upper and lower case both count.
def is_vowel(ch):
    return len(ch) == 1 and ch.lower() in "aeiou"


# Q7. Print the absolute value of a number using only if.
#
# Write `absolute(num)`. Return the absolute value. Do not use abs().
def absolute(num):
    if num < 0:
        num = -num
    return num


# Q8. Print "Leap year" if a given year is a leap year.
#
# Write `is_leap_year(year)`. Return True or False.
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# Q9. Check if a string is empty.
#
# Write `is_empty(text)`. Return True or False.
def is_empty(text):
    return text == ""


# Q10. Print "Hot day" if the temperature is above 30.
#
# Write `is_hot(temp)`. Return "Hot day", or None otherwise.
def is_hot(temp):
    if temp > 30:
        return "Hot day"


# Q11. Check if a number is greater than 100.
#
# Write `greater_than_100(num)`. Return True or False.
def greater_than_100(num):
    return num > 100


# Q12. Check if a given number is present among three given numbers.
#
# Write `in_three(x, a, b, c)`. Return True or False.
def in_three(x, a, b, c):
    return x == a or x == b or x == c


# Q13. Check if a number is a multiple of both 3 and 7.
#
# Write `multiple_of_3_and_7(num)`. Return True or False.
def multiple_of_3_and_7(num):
    return num % 3 == 0 and num % 7 == 0


# Q14. Apply a 10% discount if the purchase amount is more than 1000.
#
# Write `discounted(amount)`. Return the amount to pay.
def discounted(amount):
    if amount > 1000:
        return amount * 0.9
    return amount


# Q15. Print "Access granted" if the entered PIN matches the stored PIN.
#
# Write `check_pin(pin)`. The stored PIN is 1254. Return "Access granted", or None
# otherwise.
def check_pin(pin):
    if pin == 1254:
        return "Access granted"


# Q16. Check if two numbers are equal.
#
# Write `are_equal(a, b)`. Return True or False.
def are_equal(a, b):
    return a == b


# Q17. Check if a character is the letter 'A' or 'a'.
#
# Write `is_letter_a(ch)`. Return True or False.
def is_letter_a(ch):
    return ch == "a" or ch == "A"


# Q18. Print "Weekend" if the day is Saturday or Sunday.
#
# Write `weekend(day)`. Any letter case. Return "Weekend", or None otherwise.
def weekend(day):
    if day.lower() in ("saturday", "sunday"):
        return "Weekend"


# Q19. If a number is negative, print its square.
#
# Write `square_if_negative(num)`. Return the square if negative, otherwise None.
def square_if_negative(num):
    if num < 0:
        return num * num


# Q20. If the username is "admin", print a welcome message.
#
# Write `welcome(username)`. Return "Welcome admin" for "admin" (exact case), otherwise
# None.
def welcome(username):
    if username == "admin":
        return "Welcome admin"


# Q21. Check whether a number is a multiple of 3 and also divisible by 5.
#
# Write `multiple_of_3_and_5(num)`. Return True or False.
def multiple_of_3_and_5(num):
    return num % 15 == 0


# Q22. Check whether a number is negative.
#
# Write `is_negative(num)`. Return True or False.
def is_negative(num):
    return num < 0


# Q23. Check whether a given character is present in a string.
#
# Write `has_char(text, ch)`. Return True or False.
def has_char(text, ch):
    return ch in text


# Q24. Check whether a given value is present in a list or tuple.
#
# Write `has_value(items, x)`. items is a list or tuple. Return True or False.
def has_value(items, x):
    return x in items


# Q25. Check whether a given key is present in a dictionary.
#
# Write `has_key(d, key)`. Return True or False.
def has_key(d, key):
    return key in d


# Q26. Check whether a given value is present in a dictionary.
#
# Write `has_dict_value(d, value)`. Return True or False.
def has_dict_value(d, value):
    return value in d.values()


# Q27. Check whether a number is even or odd.
#
# Write `even_or_odd(num)`. Return "Even" or "Odd".
def even_or_odd(num):
    return "Even" if num % 2 == 0 else "Odd"


# Q28. Check whether a number is positive or negative (decide what happens for 0).
#
# Write `sign(num)`. Return "Positive" or "Negative". Treat 0 as "Positive".
def sign(num):
    return "Positive" if num >= 0 else "Negative"


# Q29. Find the larger of two numbers (handle equal numbers).
#
# Write `larger(a, b)`. Return the larger value (either one if equal).
def larger(a, b):
    return a if a >= b else b


# Q30. Check whether a person is eligible to vote or not (reject negative ages).
#
# Write `voting_status(age)`. Return "Invalid", "Eligible" or "Not eligible".
def voting_status(age):
    if age < 0:
        return "Invalid"
    return "Eligible" if age >= 18 else "Not eligible"


# Q31. Print Pass or Fail based on marks (pass mark 35).
#
# Write `result(marks)`. Return "Pass" or "Fail".
def result(marks):
    return "Pass" if marks >= 35 else "Fail"


# Q32. Check whether a year is a leap year or not.
#
# Write `is_leap(year)`. Return True or False.
def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# Q33. Check whether a character is a vowel or consonant.
#
# Write `vowel_or_consonant(ch)`. ch is one letter. Return "Vowel" or "Consonant".
def vowel_or_consonant(ch):
    return "Vowel" if ch.lower() in "aeiou" else "Consonant"


# Q34. Check whether a number is divisible by 3 or not.
#
# Write `is_divisible_by_3(num)`. Return True or False.
def is_divisible_by_3(num):
    return num % 3 == 0


# Q35. Check whether a 3-digit number is a palindrome or not.
#
# Write `is_three_digit_palindrome(num)`. Return True or False. Ignore the sign.
def is_three_digit_palindrome(num):
    num = abs(num)
    return 100 <= num <= 999 and num // 100 == num % 10


# Q36. Check whether a character is uppercase or lowercase using comparisons such as 'A' <=
# ch <= 'Z'.
#
# Write `letter_case(ch)`. ch is one letter. Return "uppercase" or "lowercase".
def letter_case(ch):
    return "uppercase" if "A" <= ch <= "Z" else "lowercase"


# Q37. Check login: correct username and password gives "Login successful", else "Invalid
# credentials".
#
# Write `login(username, password)`. Correct: "abc" and 123. Return "Login successful" or
# "Invalid credentials".
def login(username, password):
    if username == "abc" and password == 123:
        return "Login successful"
    return "Invalid credentials"


# Q38. Check whether a number is a 3-digit number or not.
#
# Write `is_three_digit(num)`. Return True or False. Ignore the sign.
def is_three_digit(num):
    return 100 <= abs(num) <= 999


# Q39. Check whether a number is a two-digit number or not.
#
# Write `is_two_digit(num)`. Return True or False. Ignore the sign.
def is_two_digit(num):
    return 10 <= abs(num) <= 99


# Q40. Find profit or loss from cost price and selling price, and print the amount (also
# handle no profit, no loss).
#
# Write `profit_or_loss(cp, sp)`. Return ("Profit", amount), ("Loss", amount) or ("No profit
# no loss", 0).
def profit_or_loss(cp, sp):
    if sp > cp:
        return ("Profit", sp - cp)
    if sp < cp:
        return ("Loss", cp - sp)
    return ("No profit no loss", 0)


# Q41. Check whether a character is a digit or not using '0' <= ch <= '9'.
#
# Write `is_digit_char(ch)`. ch is one character. Return True or False.
def is_digit_char(ch):
    return "0" <= ch <= "9"


# Q42. Check whether a triangle is valid based on its three angles (every angle must be
# above 0).
#
# Write `valid_angles(a, b, c)`. Return True or False.
def valid_angles(a, b, c):
    return a > 0 and b > 0 and c > 0 and a + b + c == 180


# Q43. Check whether a year is a century year or not.
#
# Write `is_century(year)`. Return True or False.
def is_century(year):
    return year % 100 == 0


# Q44. Check whether a number is a multiple of 10 or not.
#
# Write `multiple_of_10(num)`. Return True or False.
def multiple_of_10(num):
    return num % 10 == 0


# Q45. Electricity bill: if units <= 100 charge Rs 5 per unit, else Rs 7 per unit.
#
# Write `bill(units)`. Return the bill amount.
def bill(units):
    return units * 5 if units <= 100 else units * 7


# Q46. Check whether a number lies between 1 and 50 (inclusive) or not.
#
# Write `in_range_1_50(num)`. Return True or False.
def in_range_1_50(num):
    return 1 <= num <= 50


# Q47. Check whether a string is "python".
#
# Write `is_python(text)`. Return True or False. Exact match.
def is_python(text):
    return text == "python"


# Q48. Check whether the first character of a string is 'A' (handle an empty string).
#
# Write `starts_with_A(text)`. Return True or False.
def starts_with_A(text):
    return text != "" and text[0] == "A"


# Q49. Check whether the last character of a string is '@' (handle an empty string).
#
# Write `ends_with_at(text)`. Return True or False.
def ends_with_at(text):
    return text != "" and text[-1] == "@"


# Q50. Check whether two input strings are equal.
#
# Write `same_text(a, b)`. Return True or False.
def same_text(a, b):
    return a == b


# Q51. Given a list of numbers, check whether 30 is present.
#
# Write `has_30(numbers)`. Return True or False.
def has_30(numbers):
    return 30 in numbers


# Q52. Given a list of numbers, check whether the first element is greater than 25.
#
# Write `first_above_25(numbers)`. Return True or False. Empty list gives False.
def first_above_25(numbers):
    return len(numbers) > 0 and numbers[0] > 25


# Q53. Given a list of numbers, check whether the last element equals 50.
#
# Write `last_is_50(numbers)`. Return True or False. Empty list gives False.
def last_is_50(numbers):
    return len(numbers) > 0 and numbers[-1] == 50


# Q54. Given a list of names, check whether 'Priya' is present.
#
# Write `has_priya(names)`. Return True or False.
def has_priya(names):
    return "Priya" in names


# Q55. Check whether a list contains exactly 3 elements.
#
# Write `has_three(items)`. Return True or False.
def has_three(items):
    return len(items) == 3


# Q56. Given a mixed list, check whether its second element is "python".
#
# Write `second_is_python(items)`. Return True or False. Short lists give False.
def second_is_python(items):
    return len(items) > 1 and items[1] == "python"


# Q57. Given a student details dictionary, check whether the key 'name' exists.
#
# Write `has_name_key(student)`. Return True or False.
def has_name_key(student):
    return "name" in student


# Q58. Given a student dictionary, check whether the marks are at least 40.
#
# Write `marks_ok(student)`. student has the key "marks". Return True or False.
def marks_ok(student):
    return student["marks"] >= 40


# Q59. Given a product dictionary, check whether the price is below 1000.
#
# Write `is_affordable(product)`. product has the key "price". Return True or False.
def is_affordable(product):
    return product["price"] < 1000


# Q60. Given an employee dictionary, check whether the employee is in the 'Python'
# department.
#
# Write `in_python_dept(emp)`. emp has the key "department". Return True or False.
def in_python_dept(emp):
    return emp["department"] == "Python"


# Q61. Given a user dictionary, check whether username is "admin" and role is "trainer".
#
# Write `is_admin_trainer(user)`. user has "username" and "role". Return True or False.
def is_admin_trainer(user):
    return user["username"] == "admin" and user["role"] == "trainer"


# Q62. Print grade from marks: 90+ A, 75+ B, 60+ C, 35+ D, else F. Reject marks outside
# 0-100.
#
# Write `grade(marks)`. Return "A", "B", "C", "D", "F" or "Invalid".
def grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid"
    elif marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 35:
        return "D"
    return "F"


# Q63. Check whether a number is positive, negative or zero.
#
# Write `number_type(num)`. Return "Positive", "Negative" or "Zero".
def number_type(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    return "Zero"


# Q64. Find the largest of three numbers.
#
# Write `largest_of_three(a, b, c)`. Do not use max().
def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    return c


# Q65. Convert a day number (1-7) to the day name.
#
# Write `day_name(n)`. 1 is "Sunday". Return the day name, or "Invalid".
def day_name(n):
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    return days[n - 1] if 1 <= n <= 7 else "Invalid"


# Q66. Build a calculator for +, -, *, / using a choice variable. Handle division by zero
# and invalid choices.
#
# Write `calculate(a, b, choice)`. choice is "+", "-", "*" or "/". Errors: "Cannot divide by
# zero", "Invalid choice".
def calculate(a, b, choice):
    if choice == "+":
        return a + b
    elif choice == "-":
        return a - b
    elif choice == "*":
        return a * b
    elif choice == "/":
        return a / b if b != 0 else "Cannot divide by zero"
    return "Invalid choice"


# Q67. Check whether a character is uppercase, lowercase, digit or special character.
#
# Write `char_type(ch)`. Return "uppercase", "lowercase", "digit" or "special".
def char_type(ch):
    if "A" <= ch <= "Z":
        return "uppercase"
    elif "a" <= ch <= "z":
        return "lowercase"
    elif "0" <= ch <= "9":
        return "digit"
    return "special"


# Q68. Find the triangle type from its sides: equilateral, isosceles or scalene.
#
# Write `triangle_type(a, b, c)`. The sides form a valid triangle. Return "Equilateral",
# "Isosceles" or "Scalene".
def triangle_type(a, b, c):
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    return "Scalene"


# Q69. Find BMI category: underweight, normal, overweight, obese. Leave no gaps between
# ranges.
#
# Write `bmi_category(weight, height)`. BMI below 18.5 "underweight", below 25 "normal",
# below 30 "overweight", else "obese".
def bmi_category(weight, height):
    bmi = weight / height ** 2
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    elif bmi < 30:
        return "overweight"
    return "obese"


# Q70. Find the age group: child, teenager, adult, senior citizen. Ranges must not overlap.
#
# Write `age_group(age)`. 0-12 "child", 13-19 "teenager", 20-59 "adult", 60-120 "senior
# citizen", else "invalid".
def age_group(age):
    if age < 0 or age > 120:
        return "invalid"
    elif age <= 12:
        return "child"
    elif age <= 19:
        return "teenager"
    elif age <= 59:
        return "adult"
    return "senior citizen"


# Q71. Print the number of days in a month from the month number (1-12).
#
# Write `days_in_month(month)`. Return 28 for February. Return None for an invalid month.
def days_in_month(month):
    if month == 2:
        return 28
    elif month in (4, 6, 9, 11):
        return 30
    elif 1 <= month <= 12:
        return 31
    return None


# Q72. Slab-wise electricity bill: first 100 units Rs 3, next 100 Rs 5, above 200 Rs 8.
#
# Write `slab_bill(units)`. Return the bill amount.
def slab_bill(units):
    if units <= 100:
        return units * 3
    elif units <= 200:
        return 300 + (units - 100) * 5
    return 800 + (units - 200) * 8


# Q73. Calculate income tax using simple practice slabs: up to 2.5L 0%, up to 5L 5%, up to
# 10L 10%, above 10L 20% (slab-wise).
#
# Write `income_tax(income)`. Income is in rupees. Return the tax.
def income_tax(income):
    if income <= 250000:
        return 0
    elif income <= 500000:
        return (income - 250000) * 0.05
    elif income <= 1000000:
        return 12500 + (income - 500000) * 0.10
    return 62500 + (income - 1000000) * 0.20


# Q74. Describe a temperature as freezing, cold, warm or hot (choose your own limits).
#
# Write `describe_temp(t)`. Up to 0 "freezing", up to 15 "cold", up to 30 "warm", above that
# "hot".
def describe_temp(t):
    if t <= 0:
        return "freezing"
    elif t <= 15:
        return "cold"
    elif t <= 30:
        return "warm"
    return "hot"


# Q75. Traffic light: red -> stop, yellow -> wait, green -> go, else invalid.
#
# Write `traffic(colour)`. Return "stop", "wait", "go" or "invalid". Colours are lowercase.
def traffic(colour):
    if colour == "red":
        return "stop"
    elif colour == "yellow":
        return "wait"
    elif colour == "green":
        return "go"
    return "invalid"


# Q76. Find the quadrant of a point (x, y), or whether it lies on an axis or the origin.
#
# Write `quadrant(x, y)`. Return "Q1" to "Q4", "x-axis", "y-axis" or "origin".
def quadrant(x, y):
    if x == 0 and y == 0:
        return "origin"
    elif x == 0:
        return "y-axis"
    elif y == 0:
        return "x-axis"
    elif x > 0:
        return "Q1" if y > 0 else "Q4"
    return "Q2" if y > 0 else "Q3"


# Q77. Find the season from the month number.
#
# Write `season(month)`. 12,1,2 "winter"; 3-5 "summer"; 6-9 "rainy"; 10,11 "autumn"; else
# "invalid".
def season(month):
    if month in (12, 1, 2):
        return "winter"
    elif month in (3, 4, 5):
        return "summer"
    elif month in (6, 7, 8, 9):
        return "rainy"
    elif month in (10, 11):
        return "autumn"
    return "invalid"


# Q78. Speed check: within limit, warning, fine, licence suspended (choose your own limits).
#
# Write `speed_check(speed)`. Up to 60 "within limit", up to 80 "warning", up to 100 "fine",
# above "licence suspended".
def speed_check(speed):
    if speed <= 60:
        return "within limit"
    elif speed <= 80:
        return "warning"
    elif speed <= 100:
        return "fine"
    return "licence suspended"


# Q79. Convert a percentage to distinction, first class, second class, third class or fail.
#
# Write `division(percent)`. 75+ "distinction", 60+ "first class", 50+ "second class", 35+
# "third class", else "fail"; outside 0-100 "invalid".
def division(percent):
    if percent < 0 or percent > 100:
        return "invalid"
    elif percent >= 75:
        return "distinction"
    elif percent >= 60:
        return "first class"
    elif percent >= 50:
        return "second class"
    elif percent >= 35:
        return "third class"
    return "fail"


# Q80. Count digits of a positive number (1, 2, 3 or more than 3) using comparisons, not
# len().
#
# Write `count_digits(num)`. num is positive. Return 1, 2, 3 or "more than 3".
def count_digits(num):
    if num < 10:
        return 1
    elif num < 100:
        return 2
    elif num < 1000:
        return 3
    return "more than 3"


# Q81. Menu-driven area calculator: circle, rectangle, triangle.
#
# Write `area(shape, a, b=0)`. "circle" (a = radius, pi = 3.14), "rectangle", "triangle" (a
# = base, b = height). Unknown shape gives None.
def area(shape, a, b=0):
    if shape == "circle":
        return 3.14 * a * a
    elif shape == "rectangle":
        return a * b
    elif shape == "triangle":
        return 0.5 * a * b
    return None


# Q82. Given a student dictionary with marks, print distinction, first class, pass or fail.
#
# Write `student_result(student)`. student has "marks". 75+ "distinction", 60+ "first
# class", 35+ "pass", else "fail".
def student_result(student):
    marks = student["marks"]
    if marks >= 75:
        return "distinction"
    elif marks >= 60:
        return "first class"
    elif marks >= 35:
        return "pass"
    return "fail"


# Q83. Find the largest of three numbers using nested if.
#
# Write `nested_largest(a, b, c)`. Use nested if.
def nested_largest(a, b, c):
    if a >= b:
        if a >= c:
            return a
        return c
    if b >= c:
        return b
    return c


# Q84. Find the smallest of three numbers using nested if.
#
# Write `nested_smallest(a, b, c)`. Use nested if.
def nested_smallest(a, b, c):
    if a <= b:
        if a <= c:
            return a
        return c
    if b <= c:
        return b
    return c


# Q85. If a number is positive, check whether it is even or odd.
#
# Write `positive_parity(num)`. Return "Even", "Odd" or "Not positive".
def positive_parity(num):
    if num > 0:
        if num % 2 == 0:
            return "Even"
        return "Odd"
    return "Not positive"


# Q86. Check a leap year using nested if (divisible by 4, then 100, then 400).
#
# Write `nested_leap(year)`. Return True or False.
def nested_leap(year):
    if year % 4 == 0:
        if year % 100 == 0:
            return year % 400 == 0
        return True
    return False


# Q87. Login: first check the username, then the password.
#
# Write `nested_login(username, password)`. Correct: "abc" and 123. Return "Wrong username",
# "Wrong password" or "Login successful".
def nested_login(username, password):
    if username == "abc":
        if password == 123:
            return "Login successful"
        return "Wrong password"
    return "Wrong username"


# Q88. Voting: first check age, then citizenship.
#
# Write `voting_check(age, citizen)`. Return "Underage", "Not a citizen" or "Eligible".
# citizen is True or False.
def voting_check(age, citizen):
    if age >= 18:
        if citizen:
            return "Eligible"
        return "Not a citizen"
    return "Underage"


# Q89. College admission: check maths, physics and chemistry marks in nested conditions.
#
# Write `admission(maths, physics, chemistry)`. Need maths 60+, physics 50+, chemistry 50+.
# Return "Admitted" or "Not admitted".
def admission(maths, physics, chemistry):
    if maths >= 60:
        if physics >= 50:
            if chemistry >= 50:
                return "Admitted"
    return "Not admitted"


# Q90. ATM withdrawal: check PIN, then balance, then whether the amount is a multiple of
# 100.
#
# Write `atm(pin, balance, amount)`. PIN is 1234. Check in order: "Invalid PIN",
# "Insufficient balance", "Invalid amount" (not a positive multiple of 100), else "Success".
def atm(pin, balance, amount):
    if pin != 1234:
        return "Invalid PIN"
    if amount > balance:
        return "Insufficient balance"
    if amount <= 0 or amount % 100 != 0:
        return "Invalid amount"
    return "Success"


# Q91. If a number is positive, check whether it is divisible by 3, by 5, or both.
#
# Write `divisibility(num)`. Return "Both", "Only 3", "Only 5", "Neither" or "Not positive".
def divisibility(num):
    if num <= 0:
        return "Not positive"
    if num % 3 == 0:
        return "Both" if num % 5 == 0 else "Only 3"
    return "Only 5" if num % 5 == 0 else "Neither"


# Q92. If a student passed, check whether they got distinction (75+).
#
# Write `distinction_check(marks)`. Pass mark 35. Return "Fail", "Pass" or "Distinction"
# (75+).
def distinction_check(marks):
    if marks >= 35:
        if marks >= 75:
            return "Distinction"
        return "Pass"
    return "Fail"


# Q93. If a character is an alphabet, check whether it is a vowel or consonant.
#
# Write `alpha_check(ch)`. Return "Vowel", "Consonant" or "Not an alphabet".
def alpha_check(ch):
    if ch.isalpha():
        if ch.lower() in "aeiou":
            return "Vowel"
        return "Consonant"
    return "Not an alphabet"


# Q94. Quadratic equation: if a != 0, use the discriminant to find the type of roots.
#
# Write `roots(a, b, c)`. Return "Not quadratic", "real and distinct", "real and equal" or
# "imaginary".
def roots(a, b, c):
    if a == 0:
        return "Not quadratic"
    d = b * b - 4 * a * c
    if d > 0:
        return "real and distinct"
    elif d == 0:
        return "real and equal"
    return "imaginary"


# Q95. Loan eligibility: check salary, then credit score.
#
# Write `loan(salary, credit_score)`. Need salary 30000+, then score 700+. Return
# "Approved", "Low salary" or "Low credit score".
def loan(salary, credit_score):
    if salary >= 30000:
        if credit_score >= 700:
            return "Approved"
        return "Low credit score"
    return "Low salary"


# Q96. Shopping discount: members get discounts based on bill amount; non-members get a
# smaller one.
#
# Write `final_amount(is_member, bill)`. Members: 5000+ 20% off, 2000+ 10%, else 5%. Non-
# members: 2%. Return the amount to pay.
def final_amount(is_member, bill):
    if not is_member:
        return bill * 0.98
    if bill >= 5000:
        return bill * 0.80
    elif bill >= 2000:
        return bill * 0.90
    return bill * 0.95


# Q97. If a triangle is valid by sides, find its type.
#
# Write `checked_triangle(a, b, c)`. Return "Invalid", "Equilateral", "Isosceles" or
# "Scalene".
def checked_triangle(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return "Invalid"
    if a == b == c:
        return "Equilateral"
    return "Isosceles" if a == b or b == c or a == c else "Scalene"


# Q98. Driving licence: check age, then whether the driving test was passed.
#
# Write `licence(age, passed_test)`. Return "Underage" (below 18), "Test failed" or "Licence
# granted".
def licence(age, passed_test):
    if age >= 18:
        return "Licence granted" if passed_test else "Test failed"
    return "Underage"


# Q99. Exam result: if attendance >= 75%, check pass or fail; else "Not allowed".
#
# Write `exam_result(attendance, marks)`. Below 75% attendance "Not allowed"; else pass mark
# 35: "Pass" or "Fail".
def exam_result(attendance, marks):
    if attendance >= 75:
        return "Pass" if marks >= 35 else "Fail"
    return "Not allowed"


# Q100. If a number is between 1 and 100, check whether it is even or odd.
#
# Write `range_parity(num)`. For 1 to 100 return "Even" or "Odd", else "Out of range".
def range_parity(num):
    if 1 <= num <= 100:
        return "Even" if num % 2 == 0 else "Odd"
    return "Out of range"


# Q101. Movie ticket price: check age group, then weekday or weekend pricing.
#
# Write `ticket_price(age, is_weekend)`. Below 12: 100; 12-59: 200; 60+: 150. Weekend adds
# 50.
def ticket_price(age, is_weekend):
    if age < 12:
        price = 100
    elif age < 60:
        price = 200
    else:
        price = 150
    return price + 50 if is_weekend else price


# Q102. Job eligibility: check degree, then experience, then age limit.
#
# Write `job_eligible(has_degree, experience, age)`. Check in order: "No degree", "Not
# enough experience" (below 2 years), "Over age limit" (above 30), else "Eligible".
def job_eligible(has_degree, experience, age):
    if not has_degree:
        return "No degree"
    if experience < 2:
        return "Not enough experience"
    if age > 30:
        return "Over age limit"
    return "Eligible"
