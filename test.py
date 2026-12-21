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

# method 3 - using extend() function
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst  = []
for small_lst in nested_lst:
    flatten_lst.extend(small_lst)
print(flatten_lst)

# # 4. Sort a List Without sort() function
# method 1 - standard selection sort
lst = [5, 2, 8, 3, 4]
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j] :
            lst[i], lst[j] = lst[j], lst[i]
print(lst)

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]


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

# method 3 - using extend() function
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst  = []
for small_lst in nested_lst:
    flatten_lst.extend(small_lst)
print(flatten_lst)

# # 4. Sort a List Without sort() function
# method 1 - standard selection sort
lst = [5, 2, 8, 3, 4]
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j] :
            lst[i], lst[j] = lst[j], lst[i]
print(lst)

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]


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

# method 3 - using extend() function
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst  = []
for small_lst in nested_lst:
    flatten_lst.extend(small_lst)
print(flatten_lst)

# # 4. Sort a List Without sort() function
# method 1 - standard selection sort
lst = [5, 2, 8, 3, 4]
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j] :
            lst[i], lst[j] = lst[j], lst[i]
print(lst)

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]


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

# method 3 - using extend() function
nested_lst = [[123, 234], [345, 456], [567, 678]]
flatten_lst  = []
for small_lst in nested_lst:
    flatten_lst.extend(small_lst)
print(flatten_lst)

# # 4. Sort a List Without sort() function
# method 1 - standard selection sort
lst = [5, 2, 8, 3, 4]
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j] :
            lst[i], lst[j] = lst[j], lst[i]
print(lst)

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]

# Bubble sort
num = [5, 2, 4, 1, 3]
n = len(num)
for i in range(n):
    for j in range(0, n - i - 1):
        if num[j] > num[j + 1]:
            num[j], num[j + 1] = num[j + 1], num[j]
print(num)  # [1, 2, 3, 4, 5]


