"""Section 27: SQL Database Connectivity."""
# Try the questions yourself before reading these answers.


import sqlite3

def sample_db():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, city TEXT, marks INTEGER)")
    con.executemany("INSERT INTO students (name, city, marks) VALUES (?, ?, ?)",
                    [("Asha", "Pune", 88), ("Ravi", "Delhi", 72), ("Neha", "Pune", 95)])
    con.commit()
    return con


# Q1. Connect to a SQLite database with connect() and create a cursor().
def q01():
    con = sqlite3.connect(":memory:")
    cur = con.cursor()
    print(cur)
    con.close()


# Q2. Create a students table using execute().
def q02():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
    con.close()


# Q3. Insert one record with placeholders, then many with executemany().
def q03():
    con = sqlite3.connect(":memory:")
    cur = con.cursor()
    cur.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
    cur.execute("INSERT INTO students VALUES (?, ?)", ("Asha", 88))
    cur.executemany("INSERT INTO students VALUES (?, ?)", [("Ravi", 72), ("Neha", 95)])
    con.commit()
    con.close()


# Q4. Read rows using fetchone(), fetchmany() and fetchall().
def q04():
    con = sample_db()
    cur = con.execute("SELECT * FROM students")
    print(cur.fetchone())
    print(cur.fetchmany(1))
    print(cur.fetchall())
    con.close()


# Q5. Filter and sort rows with SELECT, WHERE and ORDER BY.
def q05():
    con = sample_db()
    print(con.execute("SELECT name, marks FROM students WHERE marks > ? ORDER BY marks DESC", (80,)).fetchall())
    con.close()


# Q6. Update and delete records, then check rowcount.
def q06():
    con = sample_db()
    print(con.execute("UPDATE students SET marks = 80 WHERE name = ?", ("Ravi",)).rowcount)
    print(con.execute("DELETE FROM students WHERE marks < ?", (85,)).rowcount)
    con.commit()
    con.close()


# Q7. Show commit() and rollback() in a transaction.
def q07():
    con = sample_db()
    try:
        con.execute("DELETE FROM students")
        raise RuntimeError("something failed")
    except RuntimeError:
        con.rollback()
    else:
        con.commit()
    print(con.execute("SELECT COUNT(*) FROM students").fetchone())
    con.close()


# Q8. Show why building SQL with f-strings allows SQL injection, then fix it.
def q08():
    con = sample_db()
    text = "' OR '1'='1"
    unsafe = f"SELECT * FROM students WHERE name = '{text}'"  # never do this
    print(len(con.execute(unsafe).fetchall()))  # returns every row
    print(con.execute("SELECT * FROM students WHERE name = ?", (text,)).fetchall())  # safe
    con.close()


# Q9. Use GROUP BY with COUNT and AVG.
def q09():
    con = sample_db()
    print(con.execute("SELECT city, COUNT(*), AVG(marks) FROM students GROUP BY city").fetchall())
    con.close()


# Q10. Join a students table and a courses table.
def q10():
    con = sample_db()
    con.execute("CREATE TABLE courses (student_id INTEGER, course TEXT)")
    con.executemany("INSERT INTO courses VALUES (?, ?)", [(1, "Python"), (3, "SQL")])
    print(con.execute("SELECT s.name, c.course FROM students s JOIN courses c ON c.student_id = s.id").fetchall())
    con.close()


# Q11. Handle sqlite3 errors and always close() the connection.
def q11():
    con = sqlite3.connect(":memory:")
    try:
        con.execute("SELECT * FROM missing")
    except sqlite3.Error as error:
        print(error)
    finally:
        con.close()


# Q12. Build a menu-driven student management system with CRUD on SQLite.
def q12():
    con = sqlite3.connect("students.db")
    con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
    while True:
        choice = input("1 add, 2 list, 3 update, 4 delete, 5 exit: ")
        try:
            if choice == "1":
                con.execute("INSERT INTO students (name, marks) VALUES (?, ?)", (input("Name: "), int(input("Marks: "))))
            elif choice == "2":
                for row in con.execute("SELECT * FROM students"):
                    print(row)
            elif choice == "3":
                con.execute("UPDATE students SET marks = ? WHERE id = ?", (int(input("Marks: ")), int(input("Id: "))))
            elif choice == "4":
                con.execute("DELETE FROM students WHERE id = ?", (int(input("Id: ")),))
            elif choice == "5":
                break
            con.commit()
        except ValueError:
            print("Enter a valid number")
    con.close()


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
