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
# r=int(input("Enter a number:"))
# for i in range(1,r+1):  # **if i =1
#   for k in range(r-i):
#     print(" ",end='')
#   for j in range(2*i-1):
#     print("*",end="")
#   print()


 #     *
  #   ***
  #  *****
  # ******* 
# r=int(input("Enter a number:"))

# for i in range(0,r): #if i=0
#   for k in range(r-i-1):
#     print(" ",end="")
#   for j in range(2*i+1):
#     print("*",end="")
#   print()  




  #    *
  #   ***
  #  *****
  # *******
  #    **
  #    **
  #    **

# r=int(input("Enter a number:"))

# for i in range(0,r): #if i=0
#   for k in range(r-i-1):
#     print(" ",end="")
#   for j in range(2*i+1):
#     print("*",end="")
#   print()  

# for i in range(r):
#  print("   ",end="")
#   # for j in range()
#  print("**")



# r = int(input("Enter number of rows: "))

# for i in range(1, r+1):

#     # Pyramid spaces
#     for j in range(r-i):
#         print(" ", end="")

#     # Pyramid stars
#     for k in range(2*i-1):
#         print("*", end="")

#     print()

# Print vertical lines
# for i in range(3):
#     for j in range(r-2):
#         print(" ", end="")

#     print("**")

# *******
#  *****
#   ***
#    *

# r=int(input("Enter a number:"))

# for i in range(r,0,-1): #if i=0
#   for k in range(r-i):
#     print(" ",end="")
#   for j in range(2*i-1):
#     print("*",end="")
  # print()  






# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *
# r=int(input("Enter a number:"))

# for i in range(1,r+1): #if i=0
 
#   for j in range(i):
#     print("*",end="")
#   print()
# for m in range(r-1,0,-1):
#   for j in range(m):
#       print("*",end="")
#   print()


# **OR

# r = int(input("Enter number of rows: "))

# for i in range(1, 2*r):
#     if i <= r:
#         n = i        
#     else :
#       n=2*r-i
#     print("*" * n)


    #     *
    #    ***
    #   *****
    #  *******
    #   *****
    #    ***
    #     * 

# r = int(input("Enter number of rows: "))
# for i in range(1,r+1):
#   for s in range(r-i):
#     print(" ",end="")
#   for  j in range(2*i-1):
#     print("*",end="")
#   print()  
# for i in range(r,1,-1):
#   for s in range(r-i+1):
#     print(" ",end="")
#   for j in range(2*i-3):
#     print("*",end="") 
#   print()       


# 1
# 01
# 101
# 0101
# 10101

# r = int(input("Enter number of rows: "))
# start=1
# for i in range(1,r+1):
#  if i%2==0 :
#   start=0
#  else:start=1
#  for  j in range(i):
#     print(start,end="")
#     start=1-start
#  print()  


# 1     1
# 12   21
# 123 321
# 12344321

# r = int(input("Enter number of rows: "))
# space=2*(r-1)
# for i in range(1,r+1):
#   # num
#   for j  in range(1,i+1):
#     print(j,end="")
  
#   # space  # 
#   for s in range(space):
#      print(" ",end="")
#   for j  in range(i,0,-1):
#       print(j,end="")
#   print()
#   space-=2    



# 1
# 23
# 456
# 78910




