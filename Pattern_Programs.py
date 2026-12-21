# # Square pattern
# n = 5
# for i in range(n):
#      for j in range(n):
#           print("*", end = " ")
#      print()

# Increasing triangle pattern / left-aligned right-angled triangle / right-angled triangle or half pyramid
# n = 5
# for i in range(n):
#      for j in range(i+1):
#           print("*", end=" ")
#      print()

# Decreasing traingle pattern
n = 5
for i in range(n):
     for j in range(i, n):
          print("*", end=" ")
     print()

# # Right Sided Triangle
# n = 5
# for i in range(n):
#      for j in range(i,n):
#           print(" ", end=" ")
#      for j in range(i+1):
#           print("*", end=" ")
#      print()

# # Right sided decreasing triangle
# n=5
# for i in range(n):
#      for j in range(i+1):
#           print(" ", end=" ")
#      for j in range(i,n):
#           print("*", end=" ")
#      print()

# # Hill pattern - Upward decreasing
# n=5
# for i in range(n):
#      for j in range(i,n):
#           print(" ", end=" ")
#      for j in range(i):
#           print("*", end=" ")
#      for j in range(i+1):
#           print("*", end=" ")
#      print()

# # Reverse hill pattern
# n=5
# for i in range(n):
#      for j in range(i+1):
#           print(" ", end=" ")
#      for j in range(i, n-1):
#           print("*", end = " ")
#      for j in range(i,n):
#           print("*", end=" ")
#      print()

# # Diamond pattern
# n=5
# for i in range(n-1):
#      for j in range(i,n):
#           print(" ", end=" ")
#      for j in range(i):
#           print("*", end=" ")
#      for j in range(i+1):
#           print("*", end=" ")
#      print()
# for i in range(n):
#      for j in range(i+1):
#           print(" ", end=" ")
#      for j in range(i, n-1):
#           print("*", end = " ")
#      for j in range(i,n):
#           print("*", end=" ")
#      print()