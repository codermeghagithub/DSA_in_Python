
#  **divide and conquer or marge (conquer means marge )

# def create_lis():
#   lis=[]
#   n=input("Enter size of arr: ")
#   while (n.isdigit()==False):
#     n=input("Enter int size of arr:")
#   n=int(n)  

#   for i in range(n):
#     ele=input("Enter integer value:") 
#     while(ele.isdigit()==False):
#       ele=input("Enter int type:") 
#     ele=int(ele)  
#     lis.append(ele)
#   return lis    





#** or

# def create_lis():
#     lis=[]

#     while True:
#         try:
#             n = int(input("Enter size of arr: "))
#             break
#         except ValueError:
#             print("Enter integer only")

#     for i in range(n):

#         while True:
#             try:
#                 ele = int(input("Enter integer value: "))
#                 lis.append(ele)
#                 break
#             except ValueError:
#                 print("Enter int type only")

#     return lis




# def Marge_s(lis):  # ** devide and marge 
#   if len(lis)>1:
#     mid=len(lis)//2

#     left=lis[:mid]
#     right=lis[mid:]

#     Marge_s(left)
#     Marge_s(right)

# # i=0 → left index
# # j=0 → right index
# # k=0 → original list index
#     i=j=k=0

#     while i<len(left) and j<len(right):
#       if left[i]>right[j]:
#         lis[k]=right[j]
#         j=j+1
#       else:
#         lis[k]=left[i]
#         i=i+1
#       k+=1

#     while i<len(left):
#         lis[k]=left[i]
#         i=i+1
#         k+=1 

#     while j<len(right):
#         lis[k]=right[j]
#         j+=1
#         k+=1  
#   return lis
      
# res=create_lis()
# sort_lis=Marge_s(res)
# print("Sorted:",sort_lis)
       












def create_lis():  # **  17,12,3,4,1
    lis=[]
    n=input("Enter size of list:")
    while(n.isdigit()==False):
        n=input("Enter int type")
    n=int(n)
    
    for i in range(n):
        ele=input("Enter integer value:")
        while(ele.isdigit()==False):
              ele=input("Enter int type")
        ele=int(ele)
        lis.append(ele)
    return lis

def is_sorted(lis):
   for i in range(len(lis)-1):
      if(lis[i]>lis[i+1]):
         return False 
   return True  

def Marge_s(lis):
    if(len(lis)>1):
        mid=len(lis)//2
        left=lis[:mid] 
        right=lis[mid:]
    
        Marge_s(left)
        Marge_s(right)
    
        i=k=j=0
        while(i<len(left) and j<len(right)):
          if (left[i]<right[j]):
            lis[k]=left[i]
            i+=1
          else:
            lis[k]=right[j]
            j=j+1
          k=k+1
        while(i<len(left)):
          lis[k]=left[i]
          i=i+1
          k=k+1
        while(j<len(right)):  
         lis[k]=right[j]
         j=j+1
         k=k+1
        return lis
    

res=create_lis()
sort_lis=Marge_s(res)
print(sort_lis)
            
            
        


      #  **Algorithm 1: Create List (create_lis())

# Step 1: Start

# Step 2: Create an empty list lis = []

# Step 3: Take input n (size of array) from the user

# Step 4: Check whether n is a digit or not

# If not digit → ask again until valid input is given

# Step 5: Convert n into integer using int(n)

# Step 6: Repeat loop from i = 0 to n-1

# Inside loop:

# Take input ele (element of list)
# Check whether ele is a digit or not
# If not digit → ask again until valid input is given
# Convert ele into integer
# Append element into list using lis.append(ele)

# Step 7: Return the list lis

# Step 8: End

# Algorithm 2: Merge Sort (Marge_s(lis))

# Step 1: Start

# Step 2: Check if length of list is greater than 1

# If list has only 1 element → return list (already sorted)

# Step 3: Find middle index

# mid=len(lis)//2

# Step 4: Divide list into two parts

# left = lis[:mid]
# right = lis[mid:]

# Step 5: Recursively call merge sort for left half

# Marge_s(left)

# Step 6: Recursively call merge sort for right half

# Marge_s(right)

# Step 7: Initialize three variables

# i = 0 → left list index
# j = 0 → right list index
# k = 0 → main list index

# Step 8: Compare elements of left and right lists

# While both lists have elements:

# If left[i] < right[j]
# Put left[i] into lis[k]
# Increase i
# Else
# Put right[j] into lis[k]
# Increase j
# Increase k

# Step 9: If elements remain in left list

# Copy remaining elements into main list

# Step 10: If elements remain in right list

# Copy remaining elements into main list

# Step 11: Return sorted list

# Step 12: End

# Main Program Algorithm

# Step 1: Call create_lis() to create list

# Step 2: Store result in variable res

# Step 3: Call Marge_s(res) to sort list

# Step 4: Store sorted list in sort_lis

# Step 5: Print sorted list

# Step 6: End