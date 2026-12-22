# WHat is difference between is and == ?
a = 10 
b = 30
c = a
print(a==b)
print(a is c)
'''
Anology - 
1. == :- Just we consider, Sudha and SHankar both are siblings. both are bought same module and same colour samsung galaxy phone.
sudha-phone == shankar-phone -> True [two same objects and different memory address] / Value Equality check 
2. is :- Just we consider, Sudha and Shankar both are siblings. both are commonly use iPhone 17.
sudha-phone is shankar-phone -> True [common object and same memory address] / Object Identity check
we check memory address using id(object_name) function.
'''

# What is differency between shallow copy and deep copy 
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)

# Change an item INSIDE the nested list
shallow[0][0] = 99

print("Original:", original)  # Output: [[99, 2], [3, 4]] -> CHANGED!
print("Shallow:", shallow)    # Output: [[99, 2], [3, 4]]

import copy

original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

# Change an item INSIDE the nested list
deep[0][0] = 99

print("Original:", original)  # Output: [[1, 2], [3, 4]] -> SAFE!
print("Deep:", deep)          # Output: [[99, 2], [3, 4]]
