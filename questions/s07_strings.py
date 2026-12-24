"""Section 7: Strings."""
# Write your code below each question. Answers: solutions/s07_strings.py


# Q1. Print each character of a string on a new line.
#
# Write `chars(text)`. Return a list of characters.
def chars(text):
    pass  # write your code here


# Q2. Print each character along with its index.
#
# Write `with_index(text)`. Return a list of (index, character) tuples.
def with_index(text):
    pass  # write your code here


# Q3. Print the characters at even index positions.
#
# Write `even_positions(text)`. Return a string.
def even_positions(text):
    pass  # write your code here


# Q4. Print the characters at odd index positions.
#
# Write `odd_positions(text)`. Return a string.
def odd_positions(text):
    pass  # write your code here


# Q5. Print the ASCII value of each character.
#
# Write `ascii_values(text)`. Return a list.
def ascii_values(text):
    pass  # write your code here


# Q6. Count the characters in a string without len().
#
# Write `str_length(text)`. Do not use len().
def str_length(text):
    pass  # write your code here


# Q7. Find the index of the first occurrence of a given character (-1 if absent).
#
# Write `first_index(text, ch)`.
def first_index(text, ch):
    pass  # write your code here


# Q8. Find the index of the last occurrence of a given character (-1 if absent).
#
# Write `last_index(text, ch)`.
def last_index(text, ch):
    pass  # write your code here


# Q9. Print all substrings of a string.
#
# Write `substrings(text)`. Return a list, ordered by start index then length.
def substrings(text):
    pass  # write your code here


# Q10. Count vowels and consonants (letters only).
#
# Example:
# "Hello World!" -> (3, 7)
#
# Write `count_vc(text)`. Return (vowels, consonants).
def count_vc(text):
    pass  # write your code here


# Q11. Count uppercase and lowercase letters.
#
# Write `count_case(text)`. Return (uppercase, lowercase).
def count_case(text):
    pass  # write your code here


# Q12. Count alphabets, digits, spaces and special characters.
#
# Write `count_types(text)`. Return (alphabets, digits, spaces, special).
def count_types(text):
    pass  # write your code here


# Q13. Count the number of spaces.
#
# Write `count_spaces(text)`.
def count_spaces(text):
    pass  # write your code here


# Q14. Count the number of words in a sentence (handle extra spaces).
#
# Example:
# "  I   love  Python " -> 3
#
# Write `count_words(text)`.
def count_words(text):
    pass  # write your code here


# Q15. Count how many times a given character appears.
#
# Write `count_char(text, ch)`.
def count_char(text, ch):
    pass  # write your code here


# Q16. Count the words that start with a vowel.
#
# Write `vowel_words(text)`. Either case.
def vowel_words(text):
    pass  # write your code here


# Q17. Find the sum of all digits in a string.
#
# Example:
# "a1b2c3" -> 6
#
# Write `string_digit_sum(text)`.
def string_digit_sum(text):
    pass  # write your code here


# Q18. Count the distinct characters common to two strings.
#
# Write `common_count(a, b)`. Case matters.
def common_count(a, b):
    pass  # write your code here


# Q19. Reverse a string without slicing or reversed().
#
# Example:
# "hello" -> "olleh"
#
# Write `reverse_string(text)`.
def reverse_string(text):
    pass  # write your code here


# Q20. Reverse each word but keep the word order, without split() or join().
#
# Example:
# "I love Python" -> "I evol nohtyP"
#
# Write `reverse_each_word(text)`. Words are separated by single spaces.
def reverse_each_word(text):
    pass  # write your code here


# Q21. Convert a string to uppercase using ord() and chr().
#
# Write `to_upper(text)`.
def to_upper(text):
    pass  # write your code here


# Q22. Convert a string to lowercase using ord() and chr().
#
# Write `to_lower(text)`.
def to_lower(text):
    pass  # write your code here


# Q23. Toggle the case of each character.
#
# Write `toggle_case(text)`.
def toggle_case(text):
    pass  # write your code here


# Q24. Capitalize the first letter of each word.
#
# Write `capitalize_words(text)`. Only change the first letter of each word.
def capitalize_words(text):
    pass  # write your code here


# Q25. Print a string in alternating case.
#
# Example:
# "python" -> "PyThOn"
#
# Write `alternate_case(text)`. Even indexes upper, odd indexes unchanged.
def alternate_case(text):
    pass  # write your code here


# Q26. Remove all vowels.
#
# Write `remove_vowels(text)`.
def remove_vowels(text):
    pass  # write your code here


# Q27. Remove all spaces.
#
# Write `remove_spaces(text)`.
def remove_spaces(text):
    pass  # write your code here


# Q28. Remove all digits.
#
# Write `remove_digits(text)`.
def remove_digits(text):
    pass  # write your code here


# Q29. Remove all special characters (keep letters, digits and spaces).
#
# Write `remove_special(text)`.
def remove_special(text):
    pass  # write your code here


# Q30. Extract all digits into a new string.
#
# Write `extract_digits(text)`. Return a string.
def extract_digits(text):
    pass  # write your code here


# Q31. Replace all spaces with '-'.
#
# Write `spaces_to_hyphen(text)`.
def spaces_to_hyphen(text):
    pass  # write your code here


# Q32. Duplicate each character.
#
# Example:
# "abc" -> "aabbcc"
#
# Write `double_chars(text)`.
def double_chars(text):
    pass  # write your code here


# Q33. Insert '*' between characters (none at the end).
#
# Example:
# "abc" -> "a*b*c"
#
# Write `insert_stars(text)`.
def insert_stars(text):
    pass  # write your code here


# Q34. Swap the first and last characters (handle length 0 and 1).
#
# Write `swap_ends(text)`.
def swap_ends(text):
    pass  # write your code here


# Q35. Convert a digit string into an integer without int().
#
# Example:
# "45678" -> 45678
#
# Write `str_to_int(digits)`. Return an int. digits has only 0-9.
def str_to_int(digits):
    pass  # write your code here


# Q36. Encrypt using a Caesar cipher with shift 3, wrapping around.
#
# Example:
# "xyz" -> "abc"
#
# Write `caesar(text)`. Keep case. Leave non-letters unchanged.
def caesar(text):
    pass  # write your code here


# Q37. Reverse the order of words without split().
#
# Example:
# "I love Python" -> "Python love I"
#
# Write `reverse_words(text)`. Join with single spaces.
def reverse_words(text):
    pass  # write your code here


# Q38. Check whether a string is a palindrome using two pointers.
#
# Write `is_pal_string(text)`. Exact comparison. Return True or False.
def is_pal_string(text):
    pass  # write your code here


# Q39. Check whether a string contains only digits.
#
# Write `only_digits(text)`. Empty string gives False. Return True or False.
def only_digits(text):
    pass  # write your code here


# Q40. Check whether two strings are equal by comparing character by character.
#
# Write `equal_by_char(a, b)`. Return True or False.
def equal_by_char(a, b):
    pass  # write your code here


# Q41. Check whether a string starts with a given prefix (character by character).
#
# Write `has_prefix(text, prefix)`. Return True or False.
def has_prefix(text, prefix):
    pass  # write your code here


# Q42. Check whether a string ends with a given suffix (character by character).
#
# Write `has_suffix(text, suffix)`. Return True or False.
def has_suffix(text, suffix):
    pass  # write your code here


# Q43. Check whether two strings are anagrams, ignoring case and spaces, without sorted() or
# lower().
#
# Example:
# "Dormitory", "dirty room" -> True
#
# Write `is_anagram(a, b)`. Return True or False.
def is_anagram(a, b):
    pass  # write your code here


# Q44. Find the first non-repeating character, or None.
#
# Example:
# "swiss" -> "w"
#
# Write `first_unique(text)`.
def first_unique(text):
    pass  # write your code here


# Q45. Find the first repeating character, or None.
#
# Example:
# "abcdbae" -> "b"
#
# Write `first_repeat(text)`. The first character seen a second time.
def first_repeat(text):
    pass  # write your code here


# Q46. Remove duplicate characters, keeping first appearance.
#
# Example:
# "programming" -> "progamin"
#
# Write `unique_chars(text)`.
def unique_chars(text):
    pass  # write your code here


# Q47. Compress consecutive repeats.
#
# Example:
# "aaabbcdddd" -> "a3b2c1d4"
#
# Write `compress(text)`. Always write the count.
def compress(text):
    pass  # write your code here


# Q48. Count total frequency of each character and build a string (class question).
#
# Example:
# "aabbabcabc" -> "a4b4c2"
#
# Write `total_frequency(text)`. Keep first-appearance order.
def total_frequency(text):
    pass  # write your code here


# Q49. Find the longest word in a sentence.
#
# Write `longest_word(text)`. First one if tied.
def longest_word(text):
    pass  # write your code here


# Q50. Return the longest and shortest word without split().
#
# Example:
# "I love programming in Python" -> ("programming", "I")
#
# Write `longest_shortest(text)`. Return (longest, shortest); first one if tied.
def longest_shortest(text):
    pass  # write your code here


# Q51. Check whether one string is a rotation of another.
#
# Example:
# "abcd", "cdab" -> True
#
# Write `is_string_rotation(a, b)`. Return True or False.
def is_string_rotation(a, b):
    pass  # write your code here
