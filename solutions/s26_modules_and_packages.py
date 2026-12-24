"""Section 26: Modules and Packages."""
# Try the questions yourself before reading these answers.


# Q1. Use import, from ... import and an alias with the math module.
def q01():
    import math
    from math import sqrt
    import math as m
    print(math.pi, sqrt(16), m.floor(2.9))


# Q2. Create your own module with two functions and import it.
def q02():
    import sys
    with open("mymath.py", "w") as f:
        f.write("def add(a, b):\n    return a + b\n\ndef square(x):\n    return x * x\n")
    sys.path.insert(0, ".")
    import mymath
    print(mymath.add(1, 2), mymath.square(3))


# Q3. Use if __name__ == "__main__" and show the difference when imported.
def q03():
    import subprocess, sys
    with open("guard.py", "w") as f:
        f.write('print("name is", __name__)\nif __name__ == "__main__":\n    print("run directly")\n')
    subprocess.run([sys.executable, "guard.py"])
    subprocess.run([sys.executable, "-c", "import guard"])


# Q4. Create a package with __init__.py and two modules, then import from it.
def q04():
    import os, sys
    os.makedirs("shapes", exist_ok=True)
    open("shapes/__init__.py", "w").close()
    with open("shapes/circle.py", "w") as f:
        f.write("def area(r):\n    return 3.14159 * r * r\n")
    with open("shapes/square.py", "w") as f:
        f.write("def area(a):\n    return a * a\n")
    sys.path.insert(0, ".")
    from shapes import circle, square
    print(circle.area(1), square.area(2))


# Q6. Use dir() and help() to explore a module.
def q06():
    import math
    print([n for n in dir(math) if not n.startswith("_")][:10])
    help(math.isqrt)


if __name__ == "__main__":
    q01()
    q02()
    q03()
    q04()
    q06()
