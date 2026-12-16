# A
# AB
# ABC
# ABCD
# ABCDE 

# r = int(input("Enter number of rows: "))
# ch=ord("A")
# for i in range(1,r+1):
#   for j in range(i): #0 to  i here i start with 1 
#     print(chr(ch+j),end="")
#   print()  


# ABCDE
# ABCD 
# ABC
# AB 
# A

r = int(input("Enter number of rows: "))
ch=ord("A")
for i in range(r+1,0,-1,):
  for j in range(i): #0 to  i here i start with 1 
    print(chr(ch+j),end="")
  print()  





# A 
# ABA 
# ABCBA 
# ABCDCBA
