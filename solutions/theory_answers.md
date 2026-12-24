# Theory answers

Try each question in [theory.md](../theory.md) before reading these.

## 1. Introduction to Python

**Q1.** What is a programming language? Why do we need one?

A programming language is a formal set of rules for writing instructions a computer can carry out. We need it because processors understand only machine code, which is very hard for people to write.

**Q2.** Compare low-level, middle-level and high-level languages with one example each.

Low-level: close to hardware, fast, hard to read (assembly). Middle-level: hardware access plus high-level structure (C). High-level: close to human language, portable, manages many details for you (Python).

**Q3.** What is a compiler and what is an interpreter? Give four differences.

A compiler translates a whole program before it runs; an interpreter executes it step by step. Differences: (1) whole program vs statement by statement; (2) compiled output can run again without the compiler, interpreted code needs the interpreter; (3) compiled programs are usually faster; (4) compilers report many errors before running, interpreters stop at the first runtime error.

**Q4.** Is Python compiled, interpreted or both? Explain bytecode and the PVM.

Both. CPython first compiles source to bytecode (cached in `__pycache__` for imported modules). The Python Virtual Machine (PVM) then interprets that bytecode.

**Q5.** List the main features of Python.

Simple readable syntax, interpreted, dynamically and strongly typed, object-oriented, automatic memory management, portable, open source, large standard library.

**Q6.** List three advantages and three disadvantages of Python.

Advantages: quick to write, huge ecosystem, portable. Disadvantages: slower than compiled languages, higher memory use, the GIL in standard CPython limits CPU-bound threading.

**Q7.** Explain the flow of execution from a .py file to output.

Source (.py) -> syntax check and compilation to bytecode -> PVM executes the bytecode -> output.

## 2. Python Fundamentals

**Q4.** What does dynamic typing mean? Show one variable changing type.

A name has no fixed type; the object it refers to does. `x = 5` then `x = "five"` is valid.

**Q5.** Write the identifier rules. Classify: 2name, _age, my-var, class, Total1, user name.

Use letters, digits and underscores; do not start with a digit; no keywords; names are case sensitive. Valid: `_age`, `Total1`. Invalid: `2name` (starts with a digit), `my-var` (hyphen), `class` (keyword), `user name` (space).

**Q10.** Which of str, list, tuple, set and dict are mutable, ordered and allow duplicates?

str: immutable, ordered, duplicates. list: mutable, ordered, duplicates. tuple: immutable, ordered, duplicates. set: mutable, unordered, no duplicates. dict: mutable, keeps insertion order, unique keys (values may repeat).

## 3. Operators

**Q10.** Explain the difference between is and ==. When is "is" the right choice?

`==` compares values; `is` compares identity (same object). Use `is` mainly for `None`: `if x is None`.

## 15. User-Defined Functions and Recursion

**Q15.** Explain the LEGB rule with one program that has the same name at each level.

Python looks up a name in this order: Local, Enclosing, Global, Built-in.

```python
x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x, len(x))  # local x, built-in len
    inner()
    print(x)              # enclosing
outer()
print(x)                  # global
```

## 19. Abstraction

**Q4.** Compare abstraction with encapsulation using one real example.

Abstraction shows what an object does and hides how: you press "pay" without knowing the bank's steps. Encapsulation keeps data and the methods that use it together and controls access: the balance can change only through deposit and withdraw.

## 23. Iterators and Generators

**Q1.** Explain iterable versus iterator using a list.

An iterable can give you an iterator (it has `__iter__`), for example a list. An iterator produces one item at a time with `__next__` and is used up after one pass.

**Q9.** When would you write a generator instead of an iterator class?

Use a generator when the logic is a simple sequence of yields. Use an iterator class when you need extra methods or state that callers can inspect or reset.

## 26. Modules and Packages

**Q5.** Explain module versus package, and how Python finds them (sys.path).

A module is one `.py` file. A package is a folder of modules, usually with `__init__.py`. Python searches the already imported modules and built-ins, then the folders in `sys.path` (the script's folder, `PYTHONPATH`, the standard library, installed packages).

## 27. SQL Database Connectivity

**Q13.** What changes when you connect Python to MySQL or Oracle instead of SQLite?

Install a driver (for example `mysql-connector-python` or `oracledb`), pass host, user, password and database to `connect()`, and use that driver's placeholder style (`%s` for MySQL, `:1` or `:name` for Oracle). The cursor, execute, fetch, commit and close pattern stays similar. Keep passwords out of the code.
