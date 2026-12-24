"""Section 9: Dictionaries."""
# Try the questions yourself before reading these answers.


# Q1. Print all keys.
#
# Write `dict_keys_list(d)`. Return a list.
def dict_keys_list(d):
    return list(d.keys())


# Q2. Print all values.
#
# Write `dict_values_list(d)`. Return a list.
def dict_values_list(d):
    return list(d.values())


# Q3. Print each key-value pair.
#
# Write `dict_pairs(d)`. Return a list of (key, value) tuples.
def dict_pairs(d):
    return list(d.items())


# Q4. Return keys and values as two lists without keys() or values().
#
# Example:
# {"name":"Tarun","age":22} -> (["name","age"], ["Tarun",22])
#
# Write `keys_and_values(d)`. Return (keys, values).
def keys_and_values(d):
    keys, values = [], []
    for key in d:
        keys.append(key)
        values.append(d[key])
    return (keys, values)


# Q5. Check whether a key exists by looping.
#
# Write `key_exists(d, key)`. Return True or False.
def key_exists(d, key):
    for k in d:
        if k == key:
            return True
    return False


# Q6. Find the sum of all values.
#
# Write `values_total(d)`.
def values_total(d):
    return sum(d.values())


# Q7. Find the average of all values.
#
# Write `values_average(d)`. Return None if empty.
def values_average(d):
    return sum(d.values()) / len(d) if d else None


# Q8. Find the key with the maximum value without max().
#
# Write `max_key(d)`. Non-empty. First one if tied.
def max_key(d):
    best = None
    for key in d:
        if best is None or d[key] > d[best]:
            best = key
    return best


# Q9. Find the key with the minimum value without min().
#
# Write `min_key(d)`. Non-empty. First one if tied.
def min_key(d):
    best = None
    for key in d:
        if best is None or d[key] < d[best]:
            best = key
    return best


# Q10. Print all keys whose value is greater than a given number.
#
# Write `keys_above(d, limit)`. Return a list.
def keys_above(d, limit):
    return [k for k, v in d.items() if v > limit]


# Q11. Create {number: square} for 1 to N.
#
# Write `square_dict(n)`.
def square_dict(n):
    return {i: i * i for i in range(1, n + 1)}


# Q12. Create a dictionary from two lists without zip().
#
# Write `make_dict(keys, values)`. Stop at the shorter list.
def make_dict(keys, values):
    result = {}
    for i in range(min(len(keys), len(values))):
        result[keys[i]] = values[i]
    return result


# Q13. Swap keys and values.
#
# Write `invert(d)`. Values are unique.
def invert(d):
    return {value: key for key, value in d.items()}


# Q14. Merge two dictionaries; the second one wins on duplicate keys.
#
# Write `merge_dicts(a, b)`.
def merge_dicts(a, b):
    result = a.copy()
    result.update(b)
    return result


# Q15. Create a new dictionary without keys whose value is 0.
#
# Write `drop_zeros(d)`.
def drop_zeros(d):
    return {k: v for k, v in d.items() if v != 0}


# Q16. Remove duplicate values, keeping the first occurrence.
#
# Example:
# {"a":1,"b":2,"c":1} -> {"a":1,"b":2}
#
# Write `unique_values(d)`.
def unique_values(d):
    result, seen = {}, []
    for k, v in d.items():
        if v not in seen:
            seen.append(v)
            result[k] = v
    return result


# Q17. Find the keys common to two dictionaries.
#
# Write `shared_keys(a, b)`. Order as in a.
def shared_keys(a, b):
    return [k for k in a if k in b]


# Q18. Sort a dictionary by keys without sorted().
#
# Write `sort_by_key(d)`. Return a new dictionary.
def sort_by_key(d):
    keys = list(d)
    for i in range(len(keys)):
        for j in range(len(keys) - 1 - i):
            if keys[j] > keys[j + 1]:
                keys[j], keys[j + 1] = keys[j + 1], keys[j]
    return {k: d[k] for k in keys}


# Q19. Sort a dictionary by values without sorted().
#
# Write `sort_by_value(d)`. Ascending. Keep original order for ties.
def sort_by_value(d):
    keys = list(d)
    for i in range(len(keys)):
        for j in range(len(keys) - 1 - i):
            if d[keys[j]] > d[keys[j + 1]]:
                keys[j], keys[j + 1] = keys[j + 1], keys[j]
    return {k: d[k] for k in keys}


# Q20. Count character frequency in a string.
#
# Example:
# "banana" -> {"b":1,"a":3,"n":2}
#
# Write `char_count(text)`.
def char_count(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


# Q21. Count character frequency ignoring case and spaces, without lower().
#
# Write `char_count_clean(text)`.
def char_count_clean(text):
    counts = {}
    for ch in text:
        if ch == " ":
            continue
        if "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        counts[ch] = counts.get(ch, 0) + 1
    return counts


# Q22. Count element frequency in a list.
#
# Write `count_elements(items)`.
def count_elements(items):
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return counts


# Q23. Group numbers into keys "even" and "odd".
#
# Write `group_parity(numbers)`. Always include both keys "even" and "odd".
def group_parity(numbers):
    groups = {"even": [], "odd": []}
    for n in numbers:
        groups["even" if n % 2 == 0 else "odd"].append(n)
    return groups


# Q24. Map each word in a list to its length.
#
# Write `word_lengths(words)`.
def word_lengths(words):
    return {w: len(w) for w in words}


# Q25. Print students who passed (marks >= 35).
#
# Write `passed_students(marks)`. Return a list of names.
def passed_students(marks):
    return [name for name, score in marks.items() if score >= 35]


# Q26. Apply a 10% discount to every product price in a new dictionary.
#
# Write `discount_prices(prices)`. Return a new dictionary.
def discount_prices(prices):
    return {item: price * 0.9 for item, price in prices.items()}


# Q27. Given student names with lists of marks, print each student's total.
#
# Write `student_totals(data)`. Return {name: total}.
def student_totals(data):
    return {name: sum(marks) for name, marks in data.items()}


# Q28. Print every employee's details from a nested dictionary (age, department, salary).
#
# Write `employee_lines(data)`. Return a list of strings like "Asha: 25, IT, 50000".
def employee_lines(data):
    return [f"{name}: {e['age']}, {e['department']}, {e['salary']}" for name, e in data.items()]


# Q29. Group words that are anagrams of each other.
#
# Example:
# ["eat","tea","tan","nat"] -> [["eat","tea"], ["tan","nat"]]
#
# Write `group_anagrams(words)`. Keep first-appearance order.
def group_anagrams(words):
    groups = {}
    for word in words:
        groups.setdefault("".join(sorted(word)), []).append(word)
    return list(groups.values())
