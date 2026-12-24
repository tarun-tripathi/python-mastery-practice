"""Section 24: File Handling."""
# Try the questions yourself before reading these answers.


# Q1. Open a file in r, w, a, x, r+ and rb modes. Note what each does.
def q01():
    with open("demo.txt", "w") as f:   # create or overwrite
        f.write("one\n")
    with open("demo.txt", "a") as f:   # append at the end
        f.write("two\n")
    with open("demo.txt", "r") as f:   # read; file must exist
        print(f.read())
    with open("demo.txt", "r+") as f:  # read and write; file must exist
        f.write("ONE")
    with open("demo.txt", "rb") as f:  # raw bytes
        print(f.read())
    try:
        open("demo.txt", "x")          # create only; fails if it exists
    except FileExistsError as error:
        print(error)


# Q2. Close a file manually with close(), then check .closed. Why prefer with?
def q02():
    f = open("demo.txt", "w")
    try:
        f.write("hi")
    finally:
        f.close()
    print(f.closed)  # `with` closes the file automatically, even after an error


# Q3. Write three lines to a file, then read them back using with open().
def q03():
    with open("lines.txt", "w") as f:
        f.write("a\nb\nc\n")
    with open("lines.txt") as f:
        print(f.read())


# Q4. Read using read(), readline(), readlines() and a for loop.
def q04():
    with open("lines.txt", "w") as f:
        f.write("a\nb\nc\n")
    with open("lines.txt") as f:
        print(f.read())
        f.seek(0)
        print(f.readline())
        f.seek(0)
        print(f.readlines())
        f.seek(0)
        for line in f:
            print(line.strip())


# Q5. Write several lines using writelines().
def q05():
    with open("lines.txt", "w") as f:
        f.writelines(["x\n", "y\n"])


# Q6. Use seek() and tell().
def q06():
    with open("seek.txt", "w+") as f:
        f.write("hello world")
        print(f.tell())
        f.seek(6)
        print(f.read())


# Q7. Copy the contents of one file into another.
def q07():
    with open("source.txt", "w") as f:
        f.write("copy me\n")
    with open("source.txt") as src, open("copy.txt", "w") as dst:
        for line in src:
            dst.write(line)


# Q8. Append a log line without erasing old ones. Handle a missing file when reading.
def q08():
    with open("app.log", "a") as f:
        f.write("started\n")
    try:
        with open("missing.log") as f:
            print(f.read())
    except FileNotFoundError:
        print("No such log yet")


# Q9. Count the lines, words and characters in a file.
def q09():
    with open("text.txt", "w") as f:
        f.write("one two\nthree\n")
    with open("text.txt") as f:
        data = f.read()
    print(len(data.splitlines()), len(data.split()), len(data))


# Q10. Save student records to CSV and read them back.
def q10():
    import csv
    with open("students.csv", "w", newline="") as f:
        csv.writer(f).writerows([["name", "marks"], ["Asha", 88]])
    with open("students.csv", newline="") as f:
        print(list(csv.reader(f)))


# Q11. Use csv.DictWriter and csv.DictReader.
def q11():
    import csv
    with open("students.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "marks"])
        writer.writeheader()
        writer.writerow({"name": "Asha", "marks": 88})
    with open("students.csv", newline="") as f:
        for row in csv.DictReader(f):
            print(row)


# Q12. Save a dictionary to JSON and load it.
def q12():
    import json
    with open("data.json", "w") as f:
        json.dump({"name": "Asha", "skills": ["python"]}, f, indent=2)
    with open("data.json") as f:
        print(json.load(f))


# Q13. Save and load an object with pickle. Why never load an untrusted pickle?
def q13():
    import pickle
    with open("data.pkl", "wb") as f:
        pickle.dump({"a": [1, 2]}, f)
    with open("data.pkl", "rb") as f:
        print(pickle.load(f))  # loading a pickle can run code: only load files you trust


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
