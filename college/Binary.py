# Binary Search using Function

def binary_search(arr, item):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == item:
            return mid

        elif item < arr[mid]:
            high = mid - 1

        else:
            low = mid + 1

    return -1


# User Input
n = int(input("Enter number of elements: "))

arr = []

print("Enter elements in sorted order:")

for i in range(n):
    value = int(input("Enter element: "))
    arr.append(value)

item = int(input("Enter element to search: "))

# Function Call
result = binary_search(arr, item)

# Output
if result != -1:
    print("Element found at position", result + 1)
else:
    print("Element not found")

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


