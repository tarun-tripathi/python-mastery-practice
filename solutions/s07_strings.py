"""Section 7: Strings."""
# Try the questions yourself before reading these answers.


# Q1. Print each character of a string on a new line.
#
# Write `chars(text)`. Return a list of characters.
def chars(text):
    return [ch for ch in text]


# Q2. Print each character along with its index.
#
# Write `with_index(text)`. Return a list of (index, character) tuples.
def with_index(text):
    return list(enumerate(text))


# Q3. Print the characters at even index positions.
#
# Write `even_positions(text)`. Return a string.
def even_positions(text):
    return text[0::2]


# Q4. Print the characters at odd index positions.
#
# Write `odd_positions(text)`. Return a string.
def odd_positions(text):
    return text[1::2]


# Q5. Print the ASCII value of each character.
#
# Write `ascii_values(text)`. Return a list.
def ascii_values(text):
    return [ord(ch) for ch in text]


# Q6. Count the characters in a string without len().
#
# Write `str_length(text)`. Do not use len().
def str_length(text):
    count = 0
    for _ in text:
        count += 1
    return count


# Q7. Find the index of the first occurrence of a given character (-1 if absent).
#
# Write `first_index(text, ch)`.
def first_index(text, ch):
    for i, c in enumerate(text):
        if c == ch:
            return i
    return -1


# Q8. Find the index of the last occurrence of a given character (-1 if absent).
#
# Write `last_index(text, ch)`.
def last_index(text, ch):
    for i in range(len(text) - 1, -1, -1):
        if text[i] == ch:
            return i
    return -1


# Q9. Print all substrings of a string.
#
# Write `substrings(text)`. Return a list, ordered by start index then length.
def substrings(text):
    result = []
    for i in range(len(text)):
        for j in range(i + 1, len(text) + 1):
            result.append(text[i:j])
    return result


# Q10. Count vowels and consonants (letters only).
#
# Example:
# "Hello World!" -> (3, 7)
#
# Write `count_vc(text)`. Return (vowels, consonants).
def count_vc(text):
    vowels = consonants = 0
    for ch in text:
        if ch.isalpha():
            if ch.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
    return (vowels, consonants)


# Q11. Count uppercase and lowercase letters.
#
# Write `count_case(text)`. Return (uppercase, lowercase).
def count_case(text):
    return (sum(c.isupper() for c in text), sum(c.islower() for c in text))


# Q12. Count alphabets, digits, spaces and special characters.
#
# Write `count_types(text)`. Return (alphabets, digits, spaces, special).
def count_types(text):
    alpha = digit = space = special = 0
    for ch in text:
        if ch.isalpha():
            alpha += 1
        elif ch.isdigit():
            digit += 1
        elif ch == " ":
            space += 1
        else:
            special += 1
    return (alpha, digit, space, special)


# Q13. Count the number of spaces.
#
# Write `count_spaces(text)`.
def count_spaces(text):
    return sum(ch == " " for ch in text)


# Q14. Count the number of words in a sentence (handle extra spaces).
#
# Example:
# "  I   love  Python " -> 3
#
# Write `count_words(text)`.
def count_words(text):
    return len(text.split())


# Q15. Count how many times a given character appears.
#
# Write `count_char(text, ch)`.
def count_char(text, ch):
    return sum(c == ch for c in text)


# Q16. Count the words that start with a vowel.
#
# Write `vowel_words(text)`. Either case.
def vowel_words(text):
    return sum(word[0].lower() in "aeiou" for word in text.split())


# Q17. Find the sum of all digits in a string.
#
# Example:
# "a1b2c3" -> 6
#
# Write `string_digit_sum(text)`.
def string_digit_sum(text):
    return sum(int(c) for c in text if c.isdigit())


# Q18. Count the distinct characters common to two strings.
#
# Write `common_count(a, b)`. Case matters.
def common_count(a, b):
    return len(set(a) & set(b))


# Q19. Reverse a string without slicing or reversed().
#
# Example:
# "hello" -> "olleh"
#
# Write `reverse_string(text)`.
def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result


# Q20. Reverse each word but keep the word order, without split() or join().
#
# Example:
# "I love Python" -> "I evol nohtyP"
#
# Write `reverse_each_word(text)`. Words are separated by single spaces.
def reverse_each_word(text):
    result, word = "", ""
    for ch in text:
        if ch == " ":
            result += word + " "
            word = ""
        else:
            word = ch + word
    return result + word


# Q21. Convert a string to uppercase using ord() and chr().
#
# Write `to_upper(text)`.
def to_upper(text):
    return "".join(chr(ord(c) - 32) if "a" <= c <= "z" else c for c in text)


# Q22. Convert a string to lowercase using ord() and chr().
#
# Write `to_lower(text)`.
def to_lower(text):
    return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in text)


# Q23. Toggle the case of each character.
#
# Write `toggle_case(text)`.
def toggle_case(text):
    return "".join(c.lower() if c.isupper() else c.upper() for c in text)


# Q24. Capitalize the first letter of each word.
#
# Write `capitalize_words(text)`. Only change the first letter of each word.
def capitalize_words(text):
    return " ".join(word[:1].upper() + word[1:] for word in text.split(" "))


# Q25. Print a string in alternating case.
#
# Example:
# "python" -> "PyThOn"
#
# Write `alternate_case(text)`. Even indexes upper, odd indexes unchanged.
def alternate_case(text):
    return "".join(c.upper() if i % 2 == 0 else c for i, c in enumerate(text))


# Q26. Remove all vowels.
#
# Write `remove_vowels(text)`.
def remove_vowels(text):
    return "".join(c for c in text if c.lower() not in "aeiou")


# Q27. Remove all spaces.
#
# Write `remove_spaces(text)`.
def remove_spaces(text):
    return "".join(c for c in text if c != " ")


# Q28. Remove all digits.
#
# Write `remove_digits(text)`.
def remove_digits(text):
    return "".join(c for c in text if not c.isdigit())


# Q29. Remove all special characters (keep letters, digits and spaces).
#
# Write `remove_special(text)`.
def remove_special(text):
    return "".join(c for c in text if c.isalnum() or c == " ")


# Q30. Extract all digits into a new string.
#
# Write `extract_digits(text)`. Return a string.
def extract_digits(text):
    return "".join(c for c in text if c.isdigit())


# Q31. Replace all spaces with '-'.
#
# Write `spaces_to_hyphen(text)`.
def spaces_to_hyphen(text):
    return "".join("-" if c == " " else c for c in text)


# Q32. Duplicate each character.
#
# Example:
# "abc" -> "aabbcc"
#
# Write `double_chars(text)`.
def double_chars(text):
    return "".join(c * 2 for c in text)


# Q33. Insert '*' between characters (none at the end).
#
# Example:
# "abc" -> "a*b*c"
#
# Write `insert_stars(text)`.
def insert_stars(text):
    result = ""
    for i, ch in enumerate(text):
        result += ("*" if i else "") + ch
    return result


# Q34. Swap the first and last characters (handle length 0 and 1).
#
# Write `swap_ends(text)`.
def swap_ends(text):
    if len(text) < 2:
        return text
    return text[-1] + text[1:-1] + text[0]


# Q35. Convert a digit string into an integer without int().
#
# Example:
# "45678" -> 45678
#
# Write `str_to_int(digits)`. Return an int. digits has only 0-9.
def str_to_int(digits):
    value = 0
    for ch in digits:
        value = value * 10 + ord(ch) - ord("0")
    return value


# Q36. Encrypt using a Caesar cipher with shift 3, wrapping around.
#
# Example:
# "xyz" -> "abc"
#
# Write `caesar(text)`. Keep case. Leave non-letters unchanged.
def caesar(text):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            ch = chr((ord(ch) - base + 3) % 26 + base)
        result += ch
    return result


# Q37. Reverse the order of words without split().
#
# Example:
# "I love Python" -> "Python love I"
#
# Write `reverse_words(text)`. Join with single spaces.
def reverse_words(text):
    result, word = "", ""
    for ch in text + " ":
        if ch != " ":
            word += ch
        elif word:
            result = word if not result else word + " " + result
            word = ""
    return result


# Q38. Check whether a string is a palindrome using two pointers.
#
# Write `is_pal_string(text)`. Exact comparison. Return True or False.
def is_pal_string(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


# Q39. Check whether a string contains only digits.
#
# Write `only_digits(text)`. Empty string gives False. Return True or False.
def only_digits(text):
    if not text:
        return False
    for ch in text:
        if not "0" <= ch <= "9":
            return False
    return True


# Q40. Check whether two strings are equal by comparing character by character.
#
# Write `equal_by_char(a, b)`. Return True or False.
def equal_by_char(a, b):
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
    return True


# Q41. Check whether a string starts with a given prefix (character by character).
#
# Write `has_prefix(text, prefix)`. Return True or False.
def has_prefix(text, prefix):
    if len(prefix) > len(text):
        return False
    for i in range(len(prefix)):
        if text[i] != prefix[i]:
            return False
    return True


# Q42. Check whether a string ends with a given suffix (character by character).
#
# Write `has_suffix(text, suffix)`. Return True or False.
def has_suffix(text, suffix):
    if len(suffix) > len(text):
        return False
    start = len(text) - len(suffix)
    for i in range(len(suffix)):
        if text[start + i] != suffix[i]:
            return False
    return True


# Q43. Check whether two strings are anagrams, ignoring case and spaces, without sorted() or
# lower().
#
# Example:
# "Dormitory", "dirty room" -> True
#
# Write `is_anagram(a, b)`. Return True or False.
def is_anagram(a, b):
    def counts(text):
        result = {}
        for ch in text:
            if ch != " ":
                if "A" <= ch <= "Z":
                    ch = chr(ord(ch) + 32)
                result[ch] = result.get(ch, 0) + 1
        return result
    return counts(a) == counts(b)


# Q44. Find the first non-repeating character, or None.
#
# Example:
# "swiss" -> "w"
#
# Write `first_unique(text)`.
def first_unique(text):
    for ch in text:
        if text.count(ch) == 1:
            return ch
    return None


# Q45. Find the first repeating character, or None.
#
# Example:
# "abcdbae" -> "b"
#
# Write `first_repeat(text)`. The first character seen a second time.
def first_repeat(text):
    seen = set()
    for ch in text:
        if ch in seen:
            return ch
        seen.add(ch)
    return None


# Q46. Remove duplicate characters, keeping first appearance.
#
# Example:
# "programming" -> "progamin"
#
# Write `unique_chars(text)`.
def unique_chars(text):
    result = ""
    for ch in text:
        if ch not in result:
            result += ch
    return result


# Q47. Compress consecutive repeats.
#
# Example:
# "aaabbcdddd" -> "a3b2c1d4"
#
# Write `compress(text)`. Always write the count.
def compress(text):
    result, i = "", 0
    while i < len(text):
        j = i
        while j < len(text) and text[j] == text[i]:
            j += 1
        result += text[i] + str(j - i)
        i = j
    return result


# Q48. Count total frequency of each character and build a string (class question).
#
# Example:
# "aabbabcabc" -> "a4b4c2"
#
# Write `total_frequency(text)`. Keep first-appearance order.
def total_frequency(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return "".join(ch + str(n) for ch, n in counts.items())


# Q49. Find the longest word in a sentence.
#
# Write `longest_word(text)`. First one if tied.
def longest_word(text):
    longest = ""
    for word in text.split():
        if len(word) > len(longest):
            longest = word
    return longest


# Q50. Return the longest and shortest word without split().
#
# Example:
# "I love programming in Python" -> ("programming", "I")
#
# Write `longest_shortest(text)`. Return (longest, shortest); first one if tied.
def longest_shortest(text):
    words, word = [], ""
    for ch in text + " ":
        if ch != " ":
            word += ch
        elif word:
            words.append(word)
            word = ""
    return (max(words, key=len), min(words, key=len))


# Q51. Check whether one string is a rotation of another.
#
# Example:
# "abcd", "cdab" -> True
#
# Write `is_string_rotation(a, b)`. Return True or False.
def is_string_rotation(a, b):
    return len(a) == len(b) and b in a + a
