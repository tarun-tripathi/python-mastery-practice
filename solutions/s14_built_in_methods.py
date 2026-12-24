"""Section 14: Built-in Methods (use built-ins only)."""
# Try the questions yourself before reading these answers.


# Q1. Remove surrounding spaces and convert to title case with strip() and title().
#
# Example:
# "  tarun kumar " -> "Tarun Kumar"
#
# Write `clean_name(name)`.
def clean_name(name):
    return name.strip().title()


# Q2. Split a sentence into words and join them with "-" using split() and join().
#
# Write `hyphenate(sentence)`.
def hyphenate(sentence):
    return "-".join(sentence.split())


# Q3. Replace every "bad" with "good" using replace().
#
# Write `fix_words(text)`.
def fix_words(text):
    return text.replace("bad", "good")


# Q4. Find a substring using find() and index(). Show how they differ when it is missing.
def q04():
    s = "banana"
    print(s.find("z"))  # -1
    try:
        s.index("z")    # raises
    except ValueError as error:
        print(error)


# Q5. Count a substring using count().
#
# Example:
# "banana", "an" -> 2
#
# Write `count_sub(text, part)`.
def count_sub(text, part):
    return text.count(part)


# Q6. Change case using upper(), lower() and swapcase().
def q06():
    s = "Hello World"
    print(s.upper(), s.lower(), s.swapcase())


# Q7. Check a file name using startswith() and endswith().
def q07():
    name = "report.pdf"
    print(name.startswith("rep"), name.endswith((".pdf", ".docx")))


# Q8. Classify characters using isalpha(), isdigit(), isalnum() and isspace().
def q08():
    for ch in "a1 _":
        print(repr(ch), ch.isalpha(), ch.isdigit(), ch.isalnum(), ch.isspace())


# Q9. Pad an invoice number to 6 digits using zfill().
#
# Example:
# "42" -> "000042"
#
# Write `invoice(number)`. number is a string.
def invoice(number):
    return number.zfill(6)


# Q10. Print a small price table using f-strings with alignment and 2 decimals.
def q10():
    for item, price in [("Pen", 10), ("Notebook", 45.5)]:
        print(f"{item:<10}{price:>8.2f}")


# Q11. Use capitalize(), casefold(), center(), ljust() and rjust().
def q11():
    s = "python CODE"
    print(s.capitalize(), s.casefold(), s.center(20, "-"), s.ljust(15, ".") + "|", s.rjust(15, "."))


# Q12. Use lstrip(), rstrip(), rfind() and rindex().
def q12():
    s = "  banana  "
    print(repr(s.lstrip()), repr(s.rstrip()), s.rfind("a"), s.rindex("n"))


# Q13. Use isupper(), islower() and istitle().
def q13():
    print("ABC".isupper(), "abc".islower(), "Hello World".istitle())


# Q14. Use splitlines() and partition() to break up text.
def q14():
    print("a\nb\nc".splitlines(), "key=value".partition("="))


# Q15. Use maketrans() and translate() to replace vowels with digits.
def q15():
    table = str.maketrans("aeiou", "12345")
    print("education".translate(table))


# Q16. Add items using append(), extend() and insert(). Show append() vs extend() with a
# list.
def q16():
    a = [1]
    a.append([2, 3])  # adds one item (the list)
    b = [1]
    b.extend([2, 3])  # adds each item
    b.insert(0, 0)
    print(a, b)


# Q17. Delete items using remove(), pop(), del and clear().
def q17():
    a = [1, 2, 3, 4, 2]
    a.remove(2)
    print(a.pop(), a)
    del a[0]
    print(a)
    a.clear()
    print(a)


# Q18. Locate and count items using index() and count().
def q18():
    a = [5, 3, 5]
    print(a.index(5), a.count(5))


# Q19. Compare sort() with sorted(), including reverse=True.
def q19():
    a = [3, 1, 2]
    print(sorted(a), a)  # sorted() returns a new list
    a.sort(reverse=True)  # sort() changes the list
    print(a)


# Q20. Sort words by length using key=len.
def q20():
    words = ["banana", "kiwi", "fig"]
    words.sort(key=len)
    print(words)


# Q21. Use count() and index() on a tuple.
def q21():
    t = (1, 2, 2, 3)
    print(t.count(2), t.index(3))


# Q22. Use add(), update(), remove() and discard(). Show remove() vs discard() on a missing
# item.
def q22():
    s = {1}
    s.add(2)
    s.update([3, 4])
    s.remove(1)
    s.discard(100)  # no error
    try:
        s.remove(100)
    except KeyError as error:
        print("missing", error)
    print(s)


# Q23. Use union(), intersection(), difference() and issubset().
def q23():
    a, b = {1, 2, 3}, {3, 4}
    print(a.union(b), a.intersection(b), a.difference(b), {1}.issubset(a))


# Q24. Use intersection_update(), difference_update() and symmetric_difference_update().
def q24():
    a = {1, 2, 3}
    a.intersection_update({2, 3, 4})
    a.difference_update({3})
    a.symmetric_difference_update({2, 5})
    print(a)


# Q25. Use isdisjoint(), issuperset(), set pop(), copy() and clear().
def q25():
    a = {1, 2}
    print(a.isdisjoint({3}), a.issuperset({1}), a.copy())
    print(a.pop(), a)
    a.clear()
    print(a)


# Q26. Read a missing key safely with get().
def q26():
    d = {"a": 1}
    print(d.get("b"), d.get("b", 0))


# Q27. Loop with keys(), values() and items().
def q27():
    d = {"a": 1, "b": 2}
    print(list(d.keys()), list(d.values()))
    for k, v in d.items():
        print(k, v)


# Q28. Merge using update() and the | operator.
def q28():
    a, b = {"x": 1}, {"y": 2}
    print(a | b)
    a.update(b)
    print(a)


# Q29. Remove entries with pop() and popitem().
def q29():
    d = {"a": 1, "b": 2, "c": 3}
    print(d.pop("a"), d.popitem(), d)


# Q30. Group words by first letter using setdefault().
#
# Write `group_by_letter(words)`. Words are non-empty.
def group_by_letter(words):
    groups = {}
    for word in words:
        groups.setdefault(word[0], []).append(word)
    return groups


# Q31. Create a dictionary of zero scores with dict.fromkeys().
#
# Write `zero_scores(names)`.
def zero_scores(names):
    return dict.fromkeys(names, 0)


# Q32. Show the difference between dictionary copy() and clear().
def q32():
    d = {"a": 1}
    c = d.copy()
    d.clear()
    print(d, c)


# Q33. Use len(), sum(), max() and min() to summarise a list of marks.
#
# Write `marks_summary(marks)`. Non-empty. Return (count, total, highest, lowest).
def marks_summary(marks):
    return (len(marks), sum(marks), max(marks), min(marks))


# Q34. Find the key with the highest value using max(d, key=d.get).
#
# Write `top_key(d)`. Non-empty.
def top_key(d):
    return max(d, key=d.get)


# Q35. Number a list from 1 using enumerate().
#
# Write `numbered(items)`. Return a list of (number, item), starting at 1.
def numbered(items):
    return list(enumerate(items, 1))


# Q36. Pair names with marks using zip() and build a dictionary.
#
# Write `marks_dict(names, marks)`.
def marks_dict(names, marks):
    return dict(zip(names, marks))


# Q37. Check conditions using any() and all().
#
# Write `any_all_positive(numbers)`. Return (any_positive, all_positive).
def any_all_positive(numbers):
    return (any(n > 0 for n in numbers), all(n > 0 for n in numbers))


# Q38. Use map(), filter() and reversed() on a list of numbers.
def q38():
    numbers = [1, 2, 3, 4]
    print(list(map(lambda x: x * 2, numbers)))
    print(list(filter(lambda x: x % 2 == 0, numbers)))
    print(list(reversed(numbers)))


# Q39. Explore an object with dir() and help(), then use three methods you found.
def q39():
    print([name for name in dir(str) if not name.startswith("_")])
    help(str.casefold)
    print("ß".casefold(), "a,b".split(","), "7".zfill(3))


if __name__ == "__main__":
    q04()
    q06()
    q07()
    q08()
    q10()
    q11()
    q12()
    q13()
    q14()
    q15()
    q16()
    q17()
    q18()
    q19()
    q20()
    q21()
    q22()
    q23()
    q24()
    q25()
    q26()
    q27()
    q28()
    q29()
    q32()
    q38()
    q39()
