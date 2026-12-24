"""Section 8: Lists."""
# Try the questions yourself before reading these answers.


# Q1. Print all elements of a list, one per line.
#
# Write `print_items(items)`. Print one element per line.
def print_items(items):
    for item in items:
        print(item)


# Q2. Find the length of a list without len().
#
# Write `list_length(items)`.
def list_length(items):
    count = 0
    for _ in items:
        count += 1
    return count


# Q3. Find the sum of all elements without sum().
#
# Write `list_total(items)`.
def list_total(items):
    total = 0
    for x in items:
        total += x
    return total


# Q4. Find the average of all elements (handle an empty list).
#
# Write `average(items)`. Return None for an empty list.
def average(items):
    return sum(items) / len(items) if items else None


# Q5. Find the product of all elements.
#
# Write `list_product(items)`. Empty list gives 1.
def list_product(items):
    product = 1
    for x in items:
        product *= x
    return product


# Q6. Find the sum of elements at even index positions.
#
# Write `sum_even_index(items)`.
def sum_even_index(items):
    return sum(items[0::2])


# Q7. Find the sum of elements at odd index positions.
#
# Write `sum_odd_index(items)`.
def sum_odd_index(items):
    return sum(items[1::2])


# Q8. Copy all elements into another list.
#
# Write `copy_list(items)`.
def copy_list(items):
    result = []
    for x in items:
        result.append(x)
    return result


# Q9. Merge two lists into a new list without using +.
#
# Write `merge_lists(a, b)`.
def merge_lists(a, b):
    result = []
    result.extend(a)
    result.extend(b)
    return result


# Q10. Square every element into a new list.
#
# Write `squares_of(items)`.
def squares_of(items):
    return [x * x for x in items]


# Q11. Add two lists element by element.
#
# Write `add_lists(a, b)`. Equal lengths.
def add_lists(a, b):
    return [x + y for x, y in zip(a, b)]


# Q12. Multiply two lists element by element.
#
# Write `multiply_lists(a, b)`. Equal lengths.
def multiply_lists(a, b):
    return [x * y for x, y in zip(a, b)]


# Q13. Create a running sum list.
#
# Example:
# [1, 2, 3] -> [1, 3, 6]
#
# Write `running_sum(items)`.
def running_sum(items):
    result, total = [], 0
    for x in items:
        total += x
        result.append(total)
    return result


# Q14. Merge two equal-length lists alternately.
#
# Example:
# [1,2], [3,4] -> [1,3,2,4]
#
# Write `alternate_merge(a, b)`. Equal lengths.
def alternate_merge(a, b):
    result = []
    for x, y in zip(a, b):
        result.append(x)
        result.append(y)
    return result


# Q15. Linear search for an element.
#
# Write `linear_search(items, x)`. Return True or False.
def linear_search(items, x):
    for item in items:
        if item == x:
            return True
    return False


# Q16. Find the index of a given element (-1 if absent).
#
# Write `index_of(items, x)`. First index.
def index_of(items, x):
    for i, item in enumerate(items):
        if item == x:
            return i
    return -1


# Q17. Find the last index of a given element.
#
# Write `last_index_of(items, x)`. -1 if absent.
def last_index_of(items, x):
    for i in range(len(items) - 1, -1, -1):
        if items[i] == x:
            return i
    return -1


# Q18. Count how many times an element appears.
#
# Write `occurrences(items, x)`.
def occurrences(items, x):
    return sum(item == x for item in items)


# Q19. Count even and odd numbers.
#
# Write `count_even_odd(items)`. Return (even, odd).
def count_even_odd(items):
    even = sum(x % 2 == 0 for x in items)
    return (even, len(items) - even)


# Q20. Count positive and negative numbers.
#
# Write `count_pos_neg(items)`. Return (positive, negative). Zero is neither.
def count_pos_neg(items):
    return (sum(x > 0 for x in items), sum(x < 0 for x in items))


# Q21. Count elements divisible by 3.
#
# Write `count_div_3(items)`.
def count_div_3(items):
    return sum(x % 3 == 0 for x in items)


# Q22. Count the zeros.
#
# Write `count_zeros(items)`.
def count_zeros(items):
    return sum(x == 0 for x in items)


# Q23. Count numbers within a given range.
#
# Write `count_in_range(items, low, high)`. Both ends included.
def count_in_range(items, low, high):
    return sum(low <= x <= high for x in items)


# Q24. Print all elements greater than a given value.
#
# Write `greater_than(items, value)`. Return a list.
def greater_than(items, value):
    return [x for x in items if x > value]


# Q25. Find the average of only the positive numbers.
#
# Write `positive_average(items)`. Return None if there are no positives.
def positive_average(items):
    positives = [x for x in items if x > 0]
    return sum(positives) / len(positives) if positives else None


# Q26. Find the longest string in a list of strings.
#
# Write `longest_string(words)`. First one if tied; None if empty.
def longest_string(words):
    if not words:
        return None
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


# Q27. Return the frequency of each element as a dictionary.
#
# Example:
# [1,2,2,3,3,3] -> {1:1, 2:2, 3:3}
#
# Write `element_frequency(items)`. Return a dictionary.
def element_frequency(items):
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return counts


# Q28. Find the largest element without max().
#
# Write `find_largest(items)`. Return None if empty.
def find_largest(items):
    largest = None
    for x in items:
        if largest is None or x > largest:
            largest = x
    return largest


# Q29. Find the smallest element without min().
#
# Write `find_smallest(items)`. Return None if empty.
def find_smallest(items):
    smallest = None
    for x in items:
        if smallest is None or x < smallest:
            smallest = x
    return smallest


# Q30. Find the second largest distinct element, or None.
#
# Example:
# [10,45,32,45,8] -> 32, [5,5,5] -> None
#
# Write `second_largest(items)`.
def second_largest(items):
    first = second = None
    for x in items:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    return second


# Q31. Find the second smallest distinct element, or None.
#
# Example:
# [4,9,2,7,2,1] -> 2
#
# Write `second_smallest(items)`.
def second_smallest(items):
    first = second = None
    for x in items:
        if first is None or x < first:
            first, second = x, first
        elif x != first and (second is None or x < second):
            second = x
    return second


# Q32. Find the difference between the largest and smallest.
#
# Write `max_min_difference(items)`. Non-empty list.
def max_min_difference(items):
    return max(items) - min(items)


# Q33. Find the index of the largest element.
#
# Write `largest_index(items)`. First one if tied. Non-empty list.
def largest_index(items):
    best = 0
    for i in range(1, len(items)):
        if items[i] > items[best]:
            best = i
    return best


# Q34. Check whether a list is sorted in ascending order.
#
# Write `is_sorted(items)`. Ascending. Return True or False.
def is_sorted(items):
    for i in range(1, len(items)):
        if items[i] < items[i - 1]:
            return False
    return True


# Q35. Sort in ascending order using bubble sort.
#
# Write `bubble_sort(items)`. Return the sorted list.
def bubble_sort(items):
    items = items[:]
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:
            break
    return items


# Q36. Sort in descending order using selection sort.
#
# Write `selection_sort_desc(items)`. Return the list in descending order.
def selection_sort_desc(items):
    items = items[:]
    for i in range(len(items)):
        best = i
        for j in range(i + 1, len(items)):
            if items[j] > items[best]:
                best = j
        items[i], items[best] = items[best], items[i]
    return items


# Q37. Reverse a list using slicing.
#
# Write `reverse_slice(items)`.
def reverse_slice(items):
    return items[::-1]


# Q38. Reverse a list with two-pointer swapping (no slicing or reverse()).
#
# Write `reverse_swap(items)`. Return the reversed list.
def reverse_swap(items):
    items = items[:]
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1
    return items


# Q39. Swap the first and last elements.
#
# Write `swap_first_last(items)`. Return the list.
def swap_first_last(items):
    if len(items) > 1:
        items[0], items[-1] = items[-1], items[0]
    return items


# Q40. Rotate left by one position.
#
# Write `rotate_left_once(items)`.
def rotate_left_once(items):
    return items[1:] + items[:1]


# Q41. Rotate right by one position.
#
# Write `rotate_right_once(items)`.
def rotate_right_once(items):
    return items[-1:] + items[:-1]


# Q42. Rotate left by k positions.
#
# Example:
# [1,2,3,4,5], 2 -> [3,4,5,1,2]
#
# Write `rotate_left(items, k)`. k is 0 or more.
def rotate_left(items, k):
    if not items:
        return []
    k %= len(items)
    return items[k:] + items[:k]


# Q43. Rotate right by k positions.
#
# Example:
# [1,2,3,4,5], 2 -> [4,5,1,2,3]
#
# Write `rotate_right(items, k)`. k is 0 or more.
def rotate_right(items, k):
    if not items:
        return []
    k %= len(items)
    return items[len(items) - k:] + items[:len(items) - k]


# Q44. Check whether one list is a rotation of another.
#
# Write `is_list_rotation(a, b)`. Return True or False.
def is_list_rotation(a, b):
    if len(a) != len(b):
        return False
    return not a or any(a[i:] + a[:i] == b for i in range(len(a)))


# Q45. Move all zeros to the end, keeping the order of others (Chocolate Factory: empty
# packets).
#
# Example:
# [4,5,0,1,9,0,5,0] -> [4,5,1,9,5,0,0,0]
#
# Write `move_zeros(items)`.
def move_zeros(items):
    result = [x for x in items if x != 0]
    return result + [0] * (len(items) - len(result))


# Q46. Separate even and odd numbers into two lists.
#
# Write `split_even_odd(items)`. Return (evens, odds).
def split_even_odd(items):
    return ([x for x in items if x % 2 == 0], [x for x in items if x % 2 != 0])


# Q47. Replace all negative numbers with 0.
#
# Write `zero_negatives(items)`.
def zero_negatives(items):
    return [0 if x < 0 else x for x in items]


# Q48. Remove all occurrences of a given element into a new list.
#
# Write `remove_all(items, x)`.
def remove_all(items, x):
    return [item for item in items if item != x]


# Q49. Remove duplicates, preserving order, without set().
#
# Write `dedupe(items)`.
def dedupe(items):
    result = []
    for x in items:
        if x not in result:
            result.append(x)
    return result


# Q50. Return each duplicated element once.
#
# Example:
# [1,2,2,3,1,4,3,3] -> [2,1,3]
#
# Write `duplicated(items)`. Order by when the repeat is first seen.
def duplicated(items):
    seen, result = [], []
    for x in items:
        if x in seen and x not in result:
            result.append(x)
        seen.append(x)
    return result


# Q51. Find unique common elements of two lists without set().
#
# Example:
# [1,2,3,4,5,2], [4,5,6,2,7] -> [2,4,5]
#
# Write `common_elements(a, b)`. Order as in a.
def common_elements(a, b):
    result = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return result


# Q52. Check whether all elements are the same.
#
# Write `all_same(items)`. Empty list gives True. Return True or False.
def all_same(items):
    return all(x == items[0] for x in items)


# Q53. Check whether a list is a palindrome.
#
# Write `is_list_palindrome(items)`. Return True or False.
def is_list_palindrome(items):
    return items == items[::-1]


# Q54. Find the single missing number from 1 to n.
#
# Example:
# [1,2,4,5,6] -> 3
#
# Write `missing_number(items)`. Numbers 1 to n with one missing.
def missing_number(items):
    n = len(items) + 1
    return n * (n + 1) // 2 - sum(items)


# Q55. Find all missing numbers between the smallest and largest.
#
# Example:
# [3,7,5,9,4] -> [6,8]
#
# Write `missing_numbers(items)`. Return a sorted list.
def missing_numbers(items):
    if not items:
        return []
    present = set(items)
    return [x for x in range(min(items), max(items) + 1) if x not in present]


# Q56. Print all pairs whose sum equals a target (no pair twice).
#
# Write `pairs_with_sum(items, target)`. Return (small, large) tuples, in the order found.
def pairs_with_sum(items, target):
    result = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] + items[j] == target:
                pair = (min(items[i], items[j]), max(items[i], items[j]))
                if pair not in result:
                    result.append(pair)
    return result
