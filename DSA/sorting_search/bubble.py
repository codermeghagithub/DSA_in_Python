
def create_lis():
    lis = []

    n = input("Enter size of list: ")

    while not n.isdigit():
        n = input("Enter a valid positive integer size: ")

    n = int(n)

    for i in range(n):
        ele = input(f"Enter element {i+1}: ")

        while not ele.isdigit():
            ele = input("Enter a valid integer element: ")

        lis.append(int(ele))

    return lis


def Bubble_s(lis):
    n = len(lis)

    for i in range(n - 1): #* i=0 
        swapped = False

        for j in range(n - i - 1):

            if lis[j] > lis[j + 1]:
                lis[j], lis[j + 1] = lis[j + 1], lis[j]
                swapped = True

        # Stop if no swapping happens
        if not swapped:
            break

    return lis


# Main program
res = create_lis()

print("Original array:", res)

sort_lis = Bubble_s(res)

print("Sorted array:", sort_lis)





# Step 1: START

# Step 2: Repeat for i = 0 to n-1

# Step 3:     Set swapped = FALSE

# Step 4:     Repeat for j = 0 to n-i-2

# Step 5:         If A[j] > A[j+1] then
#                     Swap A[j] and A[j+1]
#                     Set swapped = TRUE
#                 End If

# Step 6:     End For

# Step 7:     If swapped = FALSE then
#                 Break
#             End If

# Step 8: End For

# Step 9: STOP

# **Important points to write in the examination
# - Bubble Sort is a comparison-based sorting algorithm.
# - It compares adjacent elements and swaps them if they are in the wrong order.
# - After every pass, the largest unsorted element moves to its correct position.
# - It is a stable and in-place sorting algorithm.
# - The optimized version uses a swapped flag to stop early if the array is already sorted.