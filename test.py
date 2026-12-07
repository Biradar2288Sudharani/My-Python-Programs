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


# 2. Count Frequency of Characters ⭐⭐⭐⭐⭐
word = input("ENter the word : ")
frequency = {}
for char in word :
     if char in frequency:
          frequency[char] += 1
     else:
          frequency[char] = 1
print(frequency)

word=input("Enter the word: ")
fre = {}
for char in word:
     fre[char] = word.count(char)
print(fre)
