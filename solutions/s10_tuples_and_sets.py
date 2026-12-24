"""Section 10: Tuples and Sets."""
# Try the questions yourself before reading these answers.


# Q1. Create a one-element tuple and prove its type.
def q01():
    one = (5,)
    print(type(one).__name__, type((5)).__name__)  # tuple int


# Q2. Unpack (name, age, city) into three variables.
def q02():
    name, age, city = ("Asha", 22, "Pune")
    print(name, age, city)


# Q3. Swap two variables using tuple packing.
#
# Write `swap(a, b)`. Return the two values swapped.
def swap(a, b):
    a, b = b, a
    return (a, b)


# Q4. Use first, *middle, last to unpack a list of 5 items.
#
# Write `split_ends(items)`. At least 2 items. Return (first, middle_list, last).
def split_ends(items):
    first, *middle, last = items
    return (first, middle, last)


# Q5. Try changing a tuple element, then explain the error in a comment.
def q05():
    t = (1, 2, 3)
    try:
        t[0] = 9  # tuples are immutable
    except TypeError as error:
        print(error)


# Q6. Change a list stored inside a tuple and explain why this works.
#
# Example:
# t = (1, [2, 3])
def q06():
    t = (1, [2, 3])
    t[1].append(4)  # the tuple still holds the same list; the list itself is mutable
    print(t)


# Q7. Find the maximum and minimum of a tuple in one loop and return both.
#
# Write `max_min(values)`. Non-empty tuple. Return (max, min).
def max_min(values):
    high = low = values[0]
    for v in values:
        if v > high:
            high = v
        if v < low:
            low = v
    return (high, low)


# Q8. Given a list of (name, marks) tuples, find the topper.
#
# Write `topper(records)`. records is a non-empty list of (name, marks). Return the name;
# first if tied.
def topper(records):
    best = records[0]
    for record in records:
        if record[1] > best[1]:
            best = record
    return best[0]


# Q9. Remove duplicates from a list using a set. What happens to the order?
#
# Write `unique_sorted(items)`. Return a sorted list, using a set.
def unique_sorted(items):
    return sorted(set(items))  # a set alone does not keep the original order


# Q10. Find union, intersection, difference and symmetric difference of two sets.
#
# Write `set_operations(a, b)`. Return (union, intersection, a - b, symmetric difference).
def set_operations(a, b):
    return (a | b, a & b, a - b, a ^ b)


# Q11. Check whether one set is a subset of another.
#
# Write `is_subset(a, b)`. Is a a subset of b? Return True or False.
def is_subset(a, b):
    return a <= b


# Q12. Check whether a sentence is a pangram using a set.
#
# Write `is_pangram(text)`. Either case. Return True or False.
def is_pangram(text):
    return set("abcdefghijklmnopqrstuvwxyz") <= set(text.lower())


# Q13. Find whether any two numbers add to a target using a set in one pass.
#
# Example:
# [2,7,11,15], 9 -> True
#
# Write `has_pair(numbers, target)`. Return True or False.
def has_pair(numbers, target):
    seen = set()
    for n in numbers:
        if target - n in seen:
            return True
        seen.add(n)
    return False


if __name__ == "__main__":
    q01()
    q02()
    q05()
    q06()
