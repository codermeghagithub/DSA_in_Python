# def find_max_min(arr):
#     maximum = arr[0]
#     minimum = arr[0]
#     for i in range(1, len(arr)):

#         if arr[i] > maximum:
#             maximum = arr[i]
#         if arr[i] < minimum:
#             minimum = arr[i]

#     return maximum, minimum

# arr = [5, 2, 9, 1, 7, 3]
# maximum, minimum = find_max_min(arr)
# print("Maximum:", maximum)
# print("Minimum:", minimum)




# Using Devide and conqure 



# def max_min(arr, low, high):
#     # Base case: only one element
#     if low == high:
#         return arr[low], arr[low]
#     # Base case: two elements
#     if high == low + 1:

#         if arr[low] > arr[high]:
#             return arr[low], arr[high]
#         else:
#             return arr[high], arr[low]

#     # Divide
#     mid = (low + high) // 2

#     # Conquer
#     max1, min1 = max_min(arr, low, mid)
#     max2, min2 = max_min(arr, mid + 1, high)

#     # Combine
#     maximum = max(max1, max2)
#     minimum = min(min1, min2)

#     return maximum, minimum


# arr = [5, 2, 9, 1, 7, 3, 8, 4]

# maximum, minimum = max_min(arr, 0, len(arr)-1)

# print("Maximum:", maximum)
# print("Minimum:", minimum)




numbers = [10, 21, 4, 45, 66, 93, 11]
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Even numbers: {even_count}")
print(f"Odd numbers: {odd_count}")
