# ================================ Very Very Important ==============================
# 1. Find Second Largest Number ⭐⭐⭐
numbers = [10, 25, 7, 45, 18]
unique_numbers = list(set(numbers))
unique_numbers.sort()
print(unique_numbers[-2])
'''
“First, I convert the list into a set to remove duplicate values. Then I convert it back into a list and sort it in ascending order. 
The last element is the largest and the second-last element is the second largest.”
'''

# 2. Count Frequency of Characters ⭐⭐⭐⭐⭐
text = "banana"
frequency = {}
for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
print(frequency)
'''
I use a dictionary because dictionaries store data as key-value pairs. Each character becomes a key and its occurrence count becomes the value. 
If the character already exists, I increase its count; otherwise, I initialize it to 1.”
'''

# 3. Flatten a Nested List - Input: numbers = [[1, 2], [3, 4], [5]] and Output: [1, 2, 3, 4, 5]
numbers = [[1, 2], [3, 4], [5]]
result = []
for sublist in numbers:
    for num in sublist:
        result.append(num)
print(result)

# 4. Sort a List Without sort() ⭐⭐⭐⭐
numbers = [5, 2, 8, 1, 3]
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i], numbers[j] = numbers[j], numbers[i]
print(numbers)

'''
I compare each element with the elements after it. If the current element is greater than a later element, I swap them. By repeatedly doing this, smaller values move toward the beginning of the list.”
'''

# 5. Find Maximum Occurring Character
text = "programming"
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
maximum = max(frequency, key=frequency.get)
print(maximum)


