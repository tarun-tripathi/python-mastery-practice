"""Section 28: Standard Library and Extra Topics."""
# Try the questions yourself before reading these answers.


# Q1. Use Counter, defaultdict, deque and namedtuple from collections.
def q01():
    from collections import Counter, defaultdict, deque, namedtuple
    print(Counter("banana").most_common(2))
    groups = defaultdict(list)
    groups["a"].append(1)
    queue = deque([1, 2])
    queue.appendleft(0)
    Point = namedtuple("Point", "x y")
    print(dict(groups), queue.popleft(), Point(1, 2).x)


# Q2. Use itertools.permutations, combinations, product and groupby.
def q02():
    from itertools import permutations, combinations, product, groupby
    print(list(permutations("abc", 2)))
    print(list(combinations("abc", 2)))
    print(list(product("ab", [1, 2])))
    print([(k, len(list(g))) for k, g in groupby("aaabcc")])


# Q3. Calculate your age in days using datetime.
#
# Write `age_in_days(birth, today)`. Dates are "YYYY-MM-DD" strings.
from datetime import date
def age_in_days(birth, today):
    return (date.fromisoformat(today) - date.fromisoformat(birth)).days


# Q4. Validate an email address and a 10-digit phone number using re.
#
# Write `valid_phone(number)`. Exactly 10 digits. Return True or False.
def valid_phone(number):
    import re
    return re.fullmatch(r"[0-9]{10}", number) is not None

def valid_email(text):
    import re
    return re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", text) is not None


# Q5. Extract all numbers from a sentence using re.findall().
#
# Write `extract_numbers(text)`. Whole numbers. Return a list of ints.
def extract_numbers(text):
    import re
    return [int(n) for n in re.findall(r"\d+", text)]


# Q6. Replace print debugging with the logging module at three levels.
def q06():
    import logging
    logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")
    logging.debug("value = %s", 5)
    logging.info("started")
    logging.error("failed")


# Q7. Parse a JSON string from an API response and print selected fields.
def q07():
    import json
    text = '{"status": "ok", "user": {"name": "Asha", "id": 7}}'
    data = json.loads(text)
    print(data["status"], data["user"]["name"])


# Q8. Call a public API with requests and handle timeouts and bad status codes.
def q08():
    import requests  # pip install requests
    try:
        response = requests.get("https://api.github.com/repos/python/cpython", timeout=5)
        response.raise_for_status()
        print(response.json()["full_name"])
    except requests.Timeout:
        print("Timed out")
    except requests.RequestException as error:
        print("Request failed:", error)


# Q9. Download several items using threading.
def q09():
    import threading, time
    def download(name):
        time.sleep(0.2)  # stands in for network waiting
        print("downloaded", name)
    threads = [threading.Thread(target=download, args=(n,)) for n in ("a", "b", "c")]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


# Q10. Compare multiprocessing with threading on a CPU-heavy task and explain the GIL.
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

def busy(n):
    return sum(i * i for i in range(n))

def q10():
    # In standard CPython the GIL lets only one thread run Python code at a time,
    # so processes usually beat threads for CPU-heavy work.
    for pool in (ThreadPoolExecutor, ProcessPoolExecutor):
        start = time.perf_counter()
        with pool(max_workers=4) as executor:
            list(executor.map(busy, [2_000_000] * 4))
        print(pool.__name__, round(time.perf_counter() - start, 2), "s")


# Q11. Run two tasks with asyncio.
def q11():
    import asyncio
    async def task(name, delay):
        await asyncio.sleep(delay)
        print(name, "done")
    async def main():
        await asyncio.gather(task("A", 0.2), task("B", 0.1))
    asyncio.run(main())


# Q12. Write unit tests for one of your functions using unittest.
def q12():
    import unittest
    def add(a, b):
        return a + b
    class AddTests(unittest.TestCase):
        def test_positive(self):
            self.assertEqual(add(2, 3), 5)
        def test_negative(self):
            self.assertEqual(add(-2, -3), -5)
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(AddTests)
    unittest.TextTestRunner(verbosity=2).run(suite)


# Q13. Add type hints to three functions.
def q13():
    def add(a: int, b: int) -> int:
        return a + b
    def greet(name: str) -> str:
        return f"Hello {name}"
    def average(values: list[float]) -> float | None:
        return sum(values) / len(values) if values else None
    print(add(1, 2), greet("Asha"), average([1.0, 2.0]))


# Q14. State the time and space complexity of linear search, binary search, bubble sort and
# dictionary lookup.
def q14():
    for name, cost in (
        ("linear search", "time O(n), space O(1)"),
        ("binary search (iterative)", "time O(log n), space O(1)"),
        ("bubble sort", "time O(n^2), O(n) best case with early exit; space O(1)"),
        ("dictionary lookup", "time O(1) on average, O(n) worst case"),
    ):
        print(f"{name}: {cost}")


if __name__ == "__main__":
    q01()
    q02()
    q06()
    q07()
    q08()
    q09()
    q10()
    q11()
    q12()
    q13()
    q14()
