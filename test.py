# Find second largest number without using sort method
# method 1 
list = [123, 475, 234, 542, 337]
large = float('-inf')
second_large = float('-inf')
for num in list:
    if num > large :
        second_large = large
        large = num
    elif num > second_large and num != large:
        second_large = num
print(second_large)

# method 2 using function
list = [823, 475, 234, 542, 337]
def second_large(list):
    large = float('-inf')
    sec_large = float('-inf')
    for num in list:
        if num > large:
            sec_large = large
            large = num
        elif num > sec_large and num != large:
            sec_large = num
    return sec_large
print(second_large(list))

# method 3 using sort() function
list = [823, 775, 234, 542, 337]
result = list.sort()
second_large = list[-2]
print(second_large)

# method 4 using max() fucntion and list comprehantion
lst = [223, 175, 234, 542, 337]
largest = max(lst)
# print(largest)
new_lst = {num for num in lst if num != largest}
# print(new_lst)
second_large = max(new_lst)
print(second_large)

# 2. Count Frequency of Characters in given word
# method 1
word = "SUDHARANISACHINSHANKARSAGAR"
frequency = {} # creting empty dictionary for storing char and there count
for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
print(frequency)

# method 2 - using count() function
word = "DABBIPUTTI"
frequency = {}
for char in word:
    frequency[char] = word.count(char)
print(frequency)

# 3. Flatten a Nested List - Input: nested_lst = [[123, 234], [345, 456], [567, 678]]
# method 1
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst = []
for small_lst in nested_lst:
    flatten_lst += small_lst
print(flatten_lst)

# method 2 - using append() function
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst = [] # creating empty list for storing flatten list elements
for small_lst in nested_lst:
    for num in small_lst:
        flatten_lst.append(num)
print(flatten_lst)

# numbers = [[1, 2], [3, 4], [4,5]]
# result = []
# for sublist in numbers:
#     for num in sublist:
#         result.append(num)
# print(result)


# nested_list = [[1, 2], [3, 4], [5]]
# flat_list = []
# for small_list in nested_list:
#     flat_list.extend(small_list)
# print(flat_list)

# # 4. Sort a List Without sort() ⭐⭐⭐⭐⭐
# numbers = [5, 2, 6, 8, 1, 3, 7, 4]
# for i in range(len(numbers)):
#     for j in range(i + 1, len(numbers)):
#         if numbers[i] > numbers[j]:
#             numbers[i], numbers[j] = numbers[j], numbers[i]
# print(numbers)

# 1. Line-by-Line Code Breakdown

# 1. num = [5, 2, 4, 1, 3] and n = len(num)
# Creates your unsorted list of 5 numbers (n = 5).
# 2. for i in range(n): (Outer Loop)
# Controls how many complete passes you make through the list (i goes from 0 to 4). After each pass, one more largest number is locked into its final spot at the right end.
# 3. for j in range(0, n - i - 1): (Inner Loop)
# Moves a pointer j from left to right to compare adjacent pairs. The - i stops it from re-checking numbers already sorted at the end, and - 1 ensures j + 1 stays within the list bounds.
# 4. if num[j] > num[j + 1]:
# Checks if the left number is bigger than the right neighbor.
# 5. num[j], num[j + 1] = num[j + 1], num[j]
# Swaps the two numbers in place if they are in the wrong order.

# 2. Step-by-Step Example Flow ([5, 2, 4, 1, 3])


# Pass 1 (i = 0) — j runs 0 to 3

# • j = 0: Compare 5 and 2 \(\rightarrow \) 5 > 2 (Swap) \(\rightarrow \) [2, 5, 4, 1, 3]
# • j = 1: Compare 5 and 4 \(\rightarrow \) 5 > 4 (Swap) \(\rightarrow \) [2, 4, 5, 1, 3]
# • j = 2: Compare 5 and 1 \(\rightarrow \) 5 > 1 (Swap) \(\rightarrow \) [2, 4, 1, 5, 3]
# • j = 3: Compare 5 and 3 \(\rightarrow \) 5 > 3 (Swap) \(\rightarrow \) [2, 4, 1, 3, 5] (5 is now locked at the end)

# Pass 2 (i = 1) — j runs 0 to 2

# • j = 0: Compare 2 and 4 \(\rightarrow \) 2 < 4 (No swap) \(\rightarrow \) [2, 4, 1, 3, 5]
# • j = 1: Compare 4 and 1 \(\rightarrow \) 4 > 1 (Swap) \(\rightarrow \) [2, 1, 4, 3, 5]
# • j = 2: Compare 4 and 3 \(\rightarrow \) 4 > 3 (Swap) \(\rightarrow \) [2, 1, 3, 4, 5] (4 is now locked)

# Pass 3 (i = 2) — j runs 0 to 1

# • j = 0: Compare 2 and 1 \(\rightarrow \) 2 > 1 (Swap) \(\rightarrow \) [1, 2, 3, 4, 5]
# • j = 1: Compare 2 and 3 \(\rightarrow \) 2 < 3 (No swap) \(\rightarrow \) [1, 2, 3, 4, 5] (3 is now locked)

# Pass 4 (i = 3) — j runs 0 to 0

# • j = 0: Compare 1 and 2 \(\rightarrow \) 1 < 2 (No swap) \(\rightarrow \) [1, 2, 3, 4, 5] (2 is now locked)

# Pass 5 (i = 4) — j range is 0 to 0 (empty)

# • Loop finishes cleanly and print(num) outputs [1, 2, 3, 4, 5].
# 💡 Key concept: In-Place Comparison Sorting — Bubble sort rearranges elements directly inside the original list using constant extra memory (\(O(1)\) space), though its nested loops give it \(O(n^2)\) time complexity.