# Python Mastery Practice

605 Python questions in 30 sections, from "what is a variable" to interview-style coding problems. 401 of them come with automatic tests.

**Answers are included** in [`solutions/`](solutions/). Try each question yourself first; the answers are there to compare with, not to copy.

## Two ways to practise

### In Google Colab (no setup)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tarun-tripathi/python-mastery-practice/blob/main/notebook/Python_Mastery_Practice.ipynb)

1. Run the cell under **Test setup** once.
2. Write your code in an answer cell and run it.
3. Run the test cell below it and read the PASS / FAIL lines.

To keep your work, use **File → Save a copy in Drive**.

### On your computer

Needs Python 3.10 or newer.

```bash
git clone https://github.com/tarun-tripathi/python-mastery-practice.git
cd python-mastery-practice
pip install -r requirements.txt
```

1. Open a file in `questions/` and replace `pass` with your code.
2. Run that section's tests:

```bash
pytest tests/test_s05_conditional_statements.py
pytest tests/test_s07_strings.py -k q19      # one question
```

Unsolved questions fail until you write them. To run the tests against the provided answers:

```bash
SOLUTIONS=1 pytest                           # macOS / Linux
$env:SOLUTIONS="1"; pytest                   # Windows PowerShell
```

To run the examples for questions without tests: `python solutions/s11_copying_assignment_shallow_and_deep.py`. Some examples ask for input, some create small files in the current folder, and one needs internet access.

## Folders

| Path | What is inside |
|---|---|
| `notebook/` | All questions in one notebook, with blank answers and tests |
| `questions/` | One file per section, with empty functions to fill in |
| `tests/` | pytest test cases |
| `solutions/` | Answers to every question |
| `theory.md` | Theory questions |

## Sections

| # | Topic | Questions | With tests | Files |
|---|---|---|---|---|
| 1 | Introduction to Python | 7 | 0 | [questions](theory.md) · [answers](solutions/theory_answers.md) |
| 2 | Python Fundamentals | 14 | 0 | [questions](questions/s02_python_fundamentals.py) · [answers](solutions/s02_python_fundamentals.py) |
| 3 | Operators | 12 | 0 | [questions](questions/s03_operators.py) · [answers](solutions/s03_operators.py) |
| 4 | Input and Output | 6 | 0 | [questions](questions/s04_input_and_output.py) · [answers](solutions/s04_input_and_output.py) |
| 5 | Conditional Statements | 102 | 102 | [questions](questions/s05_conditional_statements.py) · [answers](solutions/s05_conditional_statements.py) |
| 6 | Looping Statements and Number Programs | 37 | 36 | [questions](questions/s06_looping_statements_and_number_programs.py) · [answers](solutions/s06_looping_statements_and_number_programs.py) |
| 7 | Strings | 51 | 51 | [questions](questions/s07_strings.py) · [answers](solutions/s07_strings.py) |
| 8 | Lists | 56 | 56 | [questions](questions/s08_lists.py) · [answers](solutions/s08_lists.py) |
| 9 | Dictionaries | 29 | 29 | [questions](questions/s09_dictionaries.py) · [answers](solutions/s09_dictionaries.py) |
| 10 | Tuples and Sets | 13 | 9 | [questions](questions/s10_tuples_and_sets.py) · [answers](solutions/s10_tuples_and_sets.py) |
| 11 | Copying: Assignment, Shallow and Deep | 14 | 0 | [questions](questions/s11_copying_assignment_shallow_and_deep.py) · [answers](solutions/s11_copying_assignment_shallow_and_deep.py) |
| 12 | Nested Loops and Matrices | 14 | 14 | [questions](questions/s12_nested_loops_and_matrices.py) · [answers](solutions/s12_nested_loops_and_matrices.py) |
| 13 | Pattern Programming | 22 | 22 | [questions](questions/s13_pattern_programming.py) · [answers](solutions/s13_pattern_programming.py) |
| 14 | Built-in Methods (use built-ins only) | 39 | 12 | [questions](questions/s14_built_in_methods.py) · [answers](solutions/s14_built_in_methods.py) |
| 15 | User-Defined Functions and Recursion | 26 | 12 | [questions](questions/s15_user_defined_functions_and_recursion.py) · [answers](solutions/s15_user_defined_functions_and_recursion.py) |
| 16 | Object-Oriented Programming | 16 | 1 | [questions](questions/s16_object_oriented_programming.py) · [answers](solutions/s16_object_oriented_programming.py) |
| 17 | Polymorphism | 6 | 0 | [questions](questions/s17_polymorphism.py) · [answers](solutions/s17_polymorphism.py) |
| 18 | Encapsulation | 6 | 0 | [questions](questions/s18_encapsulation.py) · [answers](solutions/s18_encapsulation.py) |
| 19 | Abstraction | 4 | 0 | [questions](questions/s19_abstraction.py) · [answers](solutions/s19_abstraction.py) |
| 20 | Functional Programming and Lambda | 12 | 12 | [questions](questions/s20_functional_programming_and_lambda.py) · [answers](solutions/s20_functional_programming_and_lambda.py) |
| 21 | Comprehensions and Generator Expressions | 16 | 16 | [questions](questions/s21_comprehensions_and_generator_expressions.py) · [answers](solutions/s21_comprehensions_and_generator_expressions.py) |
| 22 | Decorators | 9 | 0 | [questions](questions/s22_decorators.py) · [answers](solutions/s22_decorators.py) |
| 23 | Iterators and Generators | 9 | 2 | [questions](questions/s23_iterators_and_generators.py) · [answers](solutions/s23_iterators_and_generators.py) |
| 24 | File Handling | 13 | 0 | [questions](questions/s24_file_handling.py) · [answers](solutions/s24_file_handling.py) |
| 25 | Exception Handling | 11 | 0 | [questions](questions/s25_exception_handling.py) · [answers](solutions/s25_exception_handling.py) |
| 26 | Modules and Packages | 6 | 0 | [questions](questions/s26_modules_and_packages.py) · [answers](solutions/s26_modules_and_packages.py) |
| 27 | SQL Database Connectivity | 13 | 0 | [questions](questions/s27_sql_database_connectivity.py) · [answers](solutions/s27_sql_database_connectivity.py) |
| 28 | Standard Library and Extra Topics | 14 | 3 | [questions](questions/s28_standard_library_and_extra_topics.py) · [answers](solutions/s28_standard_library_and_extra_topics.py) |
| 29 | TCS-Level Coding | 20 | 20 | [questions](questions/s29_tcs_level_coding.py) · [answers](solutions/s29_tcs_level_coding.py) |
| 30 | Final Mastery Test (no notes, aim for 90 minutes) | 8 | 4 | [questions](questions/s30_final_mastery_test.py) · [answers](solutions/s30_final_mastery_test.py) |

## How to know you have mastered a section

Solve it without help, pass the tests, then solve it again three days later.

## Accuracy

Answers to questions with tests are checked by those tests. Other answers, including the 17 theory answers, are not automatically verified. If you find a mistake, please open an issue or a pull request.

## License

[MIT](LICENSE) © 2026 Tarun Tripathi
