#1.Largest Difference in list
def largest_difference(nums):
    min_val = float('inf')
    max_diff = 0
    for num in nums:
        if num < min_val:
            min_val = num
        max_diff = max(max_diff, num - min_val)
    return max_diff
print(largest_difference([1, 2, 90, 10, 110]))

#2.First Non Repeating Character
from collections import Counter

def first_non_repeating(s):
    count = Counter(s)
    for char in s:
        if count[char] == 1:
            return char
    return None

print(first_non_repeating("waqas"))

#3.Check if String Are Permutations
def are_permutations(s1, s2):
    return sorted(s1) == sorted(s2)

print(are_permutations("syed", "deys")) 

#4.find the second largest unique number
def second_largest_unique(nums):
    unique_nums = list(set(nums))
    if len(unique_nums) < 2:
        return None
    unique_nums.sort(reverse=True)
    return unique_nums[1]

print(second_largest_unique([4, 5, 6, 6, 7]))

#5.Count Distinct pairs
def count_distinct_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return len(pairs)

print(count_distinct_pairs([1, 2, 3, 4, 3, 6], 6))

#6.Remove Duplicates from list
def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            result.append(num)
            seen.add(num)
    return result

print(remove_duplicates([1, 2, 2, 3, 4, 5, 1]))

#7.Subsets of a list
from itertools import chain, combinations

def subsets(nums):
    return list(chain.from_iterable(combinations(nums, r) for r in range(len(nums)+1)))

print(subsets([1, 2, 3]))

#8.Longest Increasing Subsequence
def length_of_lis(nums):
    if not nums:
        return 0
    dp = [1]*len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j]+1)
    return max(dp)

print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))

#9.Maximum product of two numbers
def max_product(nums):
    nums.sort()
    return max(nums[0]*nums[1], nums[-1]*nums[-2])

print(max_product([1, 10, -5, 1, 100]))

#10.frequency of Characters in string
from collections import Counter

def most_frequent_char(s):
    count = Counter(s)
    max_freq = max(count.values())
    return min([char for char in count if count[char] == max_freq])

print(most_frequent_char("syedwaqasahmad"))

#11.Print prime numbers less than N
def primes_less_than(n):
    for num in range(2, n):
        for i in range(2, int(num**0.5)+1):
            if num % i == 0:
                break
        else:
            print(num, end=", ")

primes_less_than(10)

#12.Sum of Variable-length Arguments
def sum_args(*args):
    return sum(args)

print(sum_args(2, 3, 4)) 

#13.find the student with highest score
def top_student(scores):
    return max(scores, key=scores.get)

print(top_student({"syed": 85, "waqas": 90, "ahmad": 92})) 

#14.Apply lambda to list
def apply_lambda(lst, func):
    return list(map(func, lst))

print(apply_lambda([1, 2, 3, 4], lambda x: x**2)) 

#15.Sum or multiply based on keyword Argument
def sum_or_multiply(*args, operation='sum'):
    if operation == 'multiply':
        result = 1
        for num in args:
            result *= num
        return result
    return sum(args)

print(sum_or_multiply(1, 2, 3, 4, operation='multiply'))  
  
