# print(float('-inf') < -1000000000)  

# list = [125, 254, 123, 564, 1254]

# larg = float("-inf")
# second_large = float("-inf")
# for element in list:
#      if element > larg:
#           second_large = larg
#           larg = element

#      elif element > second_large and element != larg :
#           second_large = element
# print(second_large)

# # Find 2nd largest number use without sorting method
# def second_largest(list):
#      larg = float("-inf")
#      second_large = float("-inf")
#      for element in list:
#           if element > larg:
#                second_large = larg
#                larg = element

#           elif element > second_large and element != larg :
#                second_large = element
#      return second_large

# print(second_largest(list))

# # using sort() Function
# list.sort()
# print(list[-2])

# # Using max() Function
# largest = max(list)
# new_list = {element for element in list if element != largest}
# print(new_list)
# print(max(new_list))


# # 2. Count Frequency of Characters ⭐⭐⭐⭐⭐
# word = input("ENter the word : ")
# frequency = {}
# for char in word :
#      if char in frequency:
#           frequency[char] += 1
#      else:
#           frequency[char] = 1
# print(frequency)

# word=input("Enter the word: ")
# fre = {}
# for char in word:
#      fre[char] = word.count(char)
# print(fre)


# # 3. Flatten a Nested List ⭐⭐⭐⭐⭐- Input: numbers = [[1, 2], [3, 4], [5]] and Output: [1, 2, 3, 4, 5]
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

# 4. Sort a List Without sort() ⭐⭐⭐⭐⭐
numbers = [5, 2, 6, 8, 1, 3, 7, 4]
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i], numbers[j] = numbers[j], numbers[i]
print(numbers)
