# *****
# *****
# *****
# *****

# **Note In Python, the print() function automatically moves to the next line after printing a value.
# print(10, end="\n")
# print(20, end="\n")
# print(30, end="\n")


# r=int(input("Enter a number:"))
# c=int(input("Enter a number of column:"))
# for i in range(r):
#   for j in range(c):
#     print('*',end=' ')
#   print()  



# *
# **
# ***
# ****
# *****
# r=int(input("Enter a number:"))
# c=int(input("Enter a number of column:"))
# for i in range(r):
#   for j in range(0,i+1):
#     print('*',end=' ')
#   print()  
 

# 1
# 12
# 123
# 1234
# 12345

# r=int(input("Enter a number:"))
# c=int(input("Enter a number of column:"))
# for i in range(1,r+1):
#   for j in range(1,i+1):
#     print(j,end=' ')
#   print()  


# 1
# 22
# 333
# 4444

# r=int(input("Enter a number:"))
# c=int(input("Enter a number of column:"))
# for i in range(1,r+1):
#   for j in range(1,i+1):
#     print(i,end=' ')
#   print()  


# ****
# ***
# **
# *


#    *
#   **
#  ***
# ****
#*****
# r=int(input("Enter a number:"))
# c=int(input("Enter a number of column:"))
# for i in range(1,r+1):
#    for k in range(r-i):
#      print(" ",end="")
#    for j in range(i):
#         print('*',end='')
#    print()  

  #    *
  #   ***
  #  *****
  # ******* 
r=int(input("Enter a number:"))
c=int(input("Enter a number of column:"))
for i in range(1,r+1):
  for k in range(r-i):
    print(" ",end='')
  for j in range(2*i-1):
    print("*",end="")
  # for m in range(i+1):
  #   print("*",end="") 
  print()


# *******
#  *****
#   ***
#    *


# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *




# 1
# 01
# 101
# 0101
# 10101




# 1     1
# 12   21
# 123 321
# 12344321
