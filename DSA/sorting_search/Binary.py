# # Binary Search using Function

# def binary_search(arr, item):
#     low = 0
#     high = len(arr) - 1

#     while low <= high:
#         mid = (low + high) // 2

#         if arr[mid] == item:
#             return mid

#         elif item < arr[mid]:
#             high = mid - 1

#         else:
#             low = mid + 1

#     return -1


# # User Input
# n = int(input("Enter number of elements: "))

# arr = []

# print("Enter elements in sorted order:")

# for i in range(n):
#     value = int(input("Enter element: "))
#     arr.append(value)

# item = int(input("Enter element to search: "))

# # Function Call
# result = binary_search(arr, item)

# # Output
# if result != -1:
#     print("Element found at position", result + 1)
# else:
#     print("Element not found")

  #
#** Algorithm

# Start
# Input number of elements
# Enter elements in sorted order
# Input search element
# Call binary search function
# Find middle element
# Compare:
# If equal → found
# If smaller → search left side
# Else → search right side
# Repeat until found or list ends
# Stop 


def binary(lis,ele):
    

    l=0
    h=len(lis)-1
    while l<=h :
     mid=(l+h)//2
     if ele==lis[mid]:
         return mid 
     elif ele < lis[mid]:
        h=mid-1
     else:
        l=mid+1  
    return -1
lis=[]
n=int(input("enter size:"))
for i in range(n):
    val=int(input("enter ele into list:"))
    lis.append(val)
ele=int(input("Enter element:"))

res=binary(lis,ele)
if(res!=-1):
    print("found at:",res+1)
else:
    print("Not found ")


    

