"""Section 29: TCS-Level Coding."""
# Try the questions yourself before reading these answers.


# Q1. Count elements strictly greater than all elements before them (first counts).
#
# Example:
# [7,4,8,2,9] -> 3
#
# Write `count_leaders(arr)`.
def count_leaders(arr):
    count, best = 0, None
    for x in arr:
        if best is None or x > best:
            count += 1
            best = x
    return count


# Q2. Odd-even fine: on even days fine odd vehicles, on odd days fine even ones. Return the
# total for fine x.
#
# Example:
# [5,2,3,7], day 12, x 200 -> 600
#
# Write `total_fine(digits, day, x)`.
def total_fine(digits, day, x):
    return sum(x for d in digits if d % 2 != day % 2)


# Q3. Return count('*') - count('#') for a string of * and #.
#
# Example:
# "*#" -> 2
#
# Write `star_hash(text)`.
def star_hash(text):
    return text.count("*") - text.count("#")


# Q4. Flip all bits of a positive integer from its most significant set bit.
#
# Example:
# 10 -> 5
#
# Write `toggle_bits(n)`.
def toggle_bits(n):
    mask = 1
    while mask < n:
        mask = mask * 2 + 1
    return n ^ mask


# Q5. Find the first index where the left sum equals the right sum, or -1.
#
# Example:
# [-7,1,5,2,-4,3,0] -> 3
#
# Write `equilibrium(arr)`.
def equilibrium(arr):
    total, left = sum(arr), 0
    for i, x in enumerate(arr):
        if left == total - left - x:
            return i
        left += x
    return -1


# Q6. Return [start, end] of the first subarray of non-negative numbers with the target sum,
# or [-1].
#
# Example:
# [1,4,20,3,10,5], 33 -> [2,4]
#
# Write `subarray_sum(arr, target)`. target is positive; arr values are positive.
def subarray_sum(arr, target):
    start, total = 0, 0
    for end, x in enumerate(arr):
        total += x
        while total > target and start < end:
            total -= arr[start]
            start += 1
        if total == target:
            return [start, end]
    return [-1]


# Q7. Sort an array of 0s, 1s and 2s in one pass without sort().
#
# Write `sort_012(arr)`. Return the list.
def sort_012(arr):
    low, mid, high = 0, 0, len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr


# Q8. Return the largest product of any contiguous subarray.
#
# Example:
# [2,3,-2,4] -> 6, [-2,0,-1] -> 0
#
# Write `max_product(arr)`. Non-empty.
def max_product(arr):
    best = high = low = arr[0]
    for x in arr[1:]:
        options = (x, high * x, low * x)
        high, low = max(options), min(options)
        best = max(best, high)
    return best


# Q9. Find the element appearing more than n//2 times, or -1 (Boyer-Moore).
#
# Example:
# [3,3,4,2,4,4,2,4,4] -> 4
#
# Write `majority(arr)`.
def majority(arr):
    candidate, count = None, 0
    for x in arr:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate if arr.count(candidate) > len(arr) // 2 else -1


# Q10. Find the maximum subarray sum (Kadane).
#
# Example:
# [-2,1,-3,4,-1,2,1,-5,4] -> 6
#
# Write `max_subarray(arr)`. Non-empty.
def max_subarray(arr):
    best = current = arr[0]
    for x in arr[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


# Q11. Return indices of two numbers adding to a target.
#
# Example:
# [2,7,11,15], 9 -> [0,1]
#
# Write `two_sum(arr, target)`. Return [i, j], or [] if none. Test data has at most one
# answer.
def two_sum(arr, target):
    seen = {}
    for i, x in enumerate(arr):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


# Q12. Check balanced brackets using a stack.
#
# Example:
# "{[()]}" -> True, "([)]" -> False
#
# Write `balanced(text)`. Only brackets. Return True or False.
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


# Q13. Implement binary search on a sorted list.
#
# Write `binary_search(arr, x)`. arr is sorted with no repeats. Return the index or -1.
def binary_search(arr, x):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == x:
            return mid
        if arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# Q14. Compute trapped rain water.
#
# Example:
# [0,1,0,2,1,0,1,3,2,1,2,1] -> 6
#
# Write `trap_water(heights)`.
def trap_water(heights):
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0
    while left <= right:
        if left_max <= right_max:
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1
    return water


# Q15. Find the length of the longest substring without repeats.
#
# Example:
# "pwwkew" -> 3
#
# Write `longest_unique(text)`.
def longest_unique(text):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(text):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


# Q16. Merge overlapping intervals.
#
# Example:
# [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
#
# Write `merge_intervals(intervals)`.
def merge_intervals(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


# Q17. Find the minimum window of s containing all characters of t.
#
# Example:
# "ADOBECODEBANC", "ABC" -> "BANC"
#
# Write `min_window(s, t)`. Return "" if none.
def min_window(s, t):
    from collections import Counter
    need, missing, left, best = Counter(t), len(t), 0, ""
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if not best or right - left + 1 < len(best):
                best = s[left:right + 1]
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return best


# Q18. Find the minimum coins for an amount using DP, or -1.
#
# Example:
# [1,2,5], 11 -> 3
#
# Write `min_coins(coins, amount)`.
def min_coins(coins, amount):
    best = [0] + [float("inf")] * amount
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                best[value] = min(best[value], best[value - coin] + 1)
    return best[amount] if best[amount] != float("inf") else -1


# Q19. Find the next greater element for each item using a stack.
#
# Example:
# [4,5,2,25] -> [5,25,25,-1]
#
# Write `next_greater(arr)`.
def next_greater(arr):
    result, stack = [-1] * len(arr), []
    for i, x in enumerate(arr):
        while stack and arr[stack[-1]] < x:
            result[stack.pop()] = x
        stack.append(i)
    return result


# Q20. Find the length of the longest increasing subsequence.
#
# Example:
# [10,9,2,5,3,7,101,18] -> 4
#
# Write `longest_increasing(arr)`. Strictly increasing subsequence.
def longest_increasing(arr):
    from bisect import bisect_left
    tails = []
    for x in arr:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
