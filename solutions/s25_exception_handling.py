"""Section 25: Exception Handling."""
# Try the questions yourself before reading these answers.


# Q1. Handle division by zero.
def q01():
    try:
        print(10 / 0)
    except ZeroDivisionError:
        print("Cannot divide by zero")


# Q2. Keep asking until the user enters a valid integer.
def q02():
    while True:
        try:
            number = int(input("Integer: "))
            break
        except ValueError:
            print("Try again")
    print(number)


# Q3. Use try, except, else and finally in one program and note when each runs.
def q03():
    try:
        value = int("10")
    except ValueError:
        print("except: only on error")
    else:
        print("else: only without error")
    finally:
        print("finally: always")


# Q4. Raise ValueError for a negative age.
def q04():
    def set_age(age):
        if age < 0:
            raise ValueError("age cannot be negative")
        return age
    try:
        set_age(-1)
    except ValueError as error:
        print(error)


# Q5. Create a custom InsufficientBalance exception for withdrawals.
def q05():
    class InsufficientBalance(Exception):
        pass
    def withdraw(balance, amount):
        if amount > balance:
            raise InsufficientBalance(f"balance is only {balance}")
        return balance - amount
    try:
        withdraw(100, 500)
    except InsufficientBalance as error:
        print(error)


# Q6. Catch ValueError and ZeroDivisionError separately.
def q06():
    for a, b in (("10", "0"), ("x", "1")):
        try:
            print(int(a) / int(b))
        except ValueError:
            print("not a number")
        except ZeroDivisionError:
            print("zero")


# Q7. Catch several exception types in one except block.
def q07():
    try:
        [1][5]
    except (IndexError, KeyError, TypeError) as error:
        print(error)


# Q8. Use a generic except Exception as e and print the type and message.
def q08():
    try:
        len(5)
    except Exception as error:
        print(type(error).__name__, error)


# Q9. Show a bare except and explain why it is risky.
def q09():
    try:
        1 / 0
    except:  # also catches KeyboardInterrupt and SystemExit, and hides bugs
        print("something went wrong")


# Q10. Use assert to validate a percentage. When should you not use assert?
def q10():
    def check_percent(p):
        assert 0 <= p <= 100, "percentage out of range"
        return p
    try:
        check_percent(120)
    except AssertionError as error:
        print(error)
    # asserts are removed by python -O: do not use them to validate user input


# Q11. Re-raise an exception, then chain one using raise ... from.
def q11():
    class ConfigError(Exception):
        pass
    def load():
        try:
            int("x")
        except ValueError:
            print("logging it, then re-raising")
            raise
    try:
        try:
            load()
        except ValueError as error:
            raise ConfigError("bad config") from error
    except ConfigError as error:
        print(error, "| caused by:", error.__cause__)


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
