"""Section 11: Copying: Assignment, Shallow and Deep."""
# Try the questions yourself before reading these answers.


# Q1. Show the difference between b = a and b = a.copy().
def q01():
    a = [1, 2]
    b = a
    b.append(3)
    print(a)  # [1, 2, 3]: same object
    a = [1, 2]
    b = a.copy()
    b.append(3)
    print(a)  # [1, 2]: separate outer list


# Q2. Show why copy.deepcopy() is needed for a nested list.
def q02():
    import copy
    a = [[1], [2]]
    shallow, deep = a.copy(), copy.deepcopy(a)
    a[0].append(9)
    print(shallow, deep)  # the shallow copy changes, the deep copy does not


# Q3. Assign b = a, change b, and use id() and is to explain what happens to a.
def q03():
    a = [1, 2]
    b = a
    b.append(3)
    print(a, id(a) == id(b), a is b)


# Q4. Explain the difference between == and is using a list and its copy.
def q04():
    a = [1, 2]
    b = a.copy()
    print(a == b, a is b)  # True False


# Q5. Make a shallow copy of a list in four ways: copy(), list(), [:] and copy.copy().
def q05():
    import copy
    a = [1, 2]
    for c in (a.copy(), list(a), a[:], copy.copy(a)):
        print(c, c is a)


# Q6. Shallow copy [[1, 2], [3, 4]], change an inner item, and explain the result.
def q06():
    a = [[1, 2], [3, 4]]
    b = a.copy()
    b[0][0] = 99
    print(a)  # inner lists are shared


# Q7. In that shallow copy, compare appending to the outer list with appending to an inner
# list.
def q07():
    a = [[1, 2], [3, 4]]
    b = a.copy()
    b.append([5])     # only b changes
    b[0].append(100)  # both change
    print(a, b)


# Q8. Repeat the inner item change using copy.deepcopy() and compare.
def q08():
    import copy
    a = [[1, 2], [3, 4]]
    b = copy.deepcopy(a)
    b[0][0] = 99
    print(a, b)


# Q9. Show the difference between copy() and deepcopy() on a dictionary containing lists.
def q09():
    import copy
    d = {"marks": [80]}
    s, deep = d.copy(), copy.deepcopy(d)
    d["marks"].append(90)
    print(s, deep)


# Q10. Explain why [[0] * 3] * 3 causes a bug, then fix it.
def q10():
    bad = [[0] * 3] * 3
    bad[0][0] = 1
    print(bad)  # three references to one row
    good = [[0] * 3 for _ in range(3)]
    good[0][0] = 1
    print(good)


# Q11. Pass a list to a function: compare changing it with reassigning it.
def q11():
    def change(items):
        items.append(4)  # visible to the caller
    def reassign(items):
        items = [0]      # only rebinds the local name
    a = [1, 2, 3]
    change(a)
    reassign(a)
    print(a)


# Q12. Copy a tuple containing a list and check which objects are shared.
def q12():
    import copy
    t = (1, [2])
    s, d = copy.copy(t), copy.deepcopy(t)
    print(s is t, d is t, d[1] is t[1])  # True False False


# Q13. Write your own deep_copy() using recursion for nested lists and dictionaries.
def q13():
    def deep_copy(value):
        if isinstance(value, list):
            return [deep_copy(x) for x in value]
        if isinstance(value, dict):
            return {k: deep_copy(v) for k, v in value.items()}
        return value
    a = {"x": [1, [2]]}
    b = deep_copy(a)
    b["x"][1].append(3)
    print(a, b)


# Q14. Copy an object with a list attribute, using both shallow and deep copy.
def q14():
    import copy
    class Box:
        def __init__(self):
            self.items = [1]
    a = Box()
    s, d = copy.copy(a), copy.deepcopy(a)
    a.items.append(2)
    print(s.items, d.items)


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q05()
    q06()
    q07()
    q08()
    q09()
    q10()
    q11()
    q12()
    q13()
    q14()
