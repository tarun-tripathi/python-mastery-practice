"""Section 30: Final Mastery Test (no notes, aim for 90 minutes)."""
# Try the questions yourself before reading these answers.


# Q1. Predict the output before running: a = [1,2]; b = a; b += [3]; print(a). Explain.
def q01():
    a = [1, 2]
    b = a
    b += [3]  # += changes the list in place, so a changes too
    print(a)  # [1, 2, 3]


# Q2. Predict: print([[0]*2]*2) after setting the [0][0] item to 1. Explain.
def q02():
    grid = [[0] * 2] * 2
    grid[0][0] = 1
    print(grid)  # [[1, 0], [1, 0]]: both rows are the same list


# Q3. Find the k most frequent words in a paragraph, ignoring punctuation.
#
# Write `top_words(text, k)`. Lowercase, ignore punctuation, ties by first appearance.
def top_words(text, k):
    import re
    from collections import Counter
    return [word for word, _ in Counter(re.findall(r"[a-z]+", text.lower())).most_common(k)]


# Q4. Run-length encode a string and also decode it (handle counts above 9).
#
# Write `rle_encode(text)`. Letters only, like "a12b1". Also write rle_decode() to reverse
# it.
def rle_encode(text):
    from itertools import groupby
    return "".join(ch + str(len(list(group))) for ch, group in groupby(text))

def rle_decode(code):
    import re
    return "".join(ch * int(n) for ch, n in re.findall(r"([A-Za-z])(\d+)", code))


# Q5. Return the product of all other elements for each index, without division.
#
# Example:
# [1,2,3,4] -> [24,12,8,6]
#
# Write `product_except_self(arr)`.
def product_except_self(arr):
    result, left = [], 1
    for x in arr:
        result.append(left)
        left *= x
    right = 1
    for i in range(len(arr) - 1, -1, -1):
        result[i] *= right
        right *= arr[i]
    return result


# Q6. Find the longest run of consecutive integers in an unsorted list.
#
# Example:
# [100,4,200,1,3,2] -> 4
#
# Write `longest_consecutive(arr)`.
def longest_consecutive(arr):
    values, best = set(arr), 0
    for x in values:
        if x - 1 not in values:
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


# Q7. Build a menu-driven library system using classes, dictionaries, exceptions and a JSON
# file.
def q07():
    import json

    class BookNotAvailable(Exception):
        pass

    class Library:
        def __init__(self, path="library.json"):
            self.path = path
            try:
                with open(path) as f:
                    self.books = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                self.books = {}

        def save(self):
            with open(self.path, "w") as f:
                json.dump(self.books, f, indent=2)

        def add(self, title):
            self.books[title] = "available"

        def issue(self, title):
            if self.books.get(title) != "available":
                raise BookNotAvailable(title)
            self.books[title] = "issued"

        def give_back(self, title):
            if title not in self.books:
                raise BookNotAvailable(title)
            self.books[title] = "available"

    library = Library()
    while True:
        choice = input("1 add, 2 issue, 3 return, 4 list, 5 exit: ")
        try:
            if choice == "1":
                library.add(input("Title: "))
            elif choice == "2":
                library.issue(input("Title: "))
            elif choice == "3":
                library.give_back(input("Title: "))
            elif choice == "4":
                print(library.books)
            elif choice == "5":
                break
            library.save()
        except BookNotAvailable as error:
            print("Not available:", error)


# Q8. Read a CSV of marks and report the topper, average and failures, handling bad rows.
def q08():
    import csv
    with open("marks.csv", "w", newline="") as f:
        f.write("name,marks\nAsha,88\nRavi,30\nbad,abc\nNeha,95\n")
    valid = []
    with open("marks.csv", newline="") as f:
        for row in csv.DictReader(f):
            try:
                valid.append((row["name"], float(row["marks"])))
            except (TypeError, ValueError):
                print("Skipping bad row:", row)
    if valid:
        print("Topper:", max(valid, key=lambda r: r[1]))
        print("Average:", sum(m for _, m in valid) / len(valid))
        print("Failed:", [n for n, m in valid if m < 35])


if __name__ == "__main__":
    q01()
    q02()
    q07()
    q08()
