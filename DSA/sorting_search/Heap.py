def create_lis():
    lis = []

    n = input("Enter size of list: ")

    while not n.isdigit():
        n = input("Enter integer type size: ")

    n = int(n)

    for i in range(n):
        ele = input(f"Enter ele {i}: ")

        while not ele.isdigit():
            ele = input("Enter int type ele: ")

        lis.append(int(ele))

    return lis


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Build Max Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr

arr = create_lis()

sorted_arr = heap_sort(arr)

print("Sorted arr:", sorted_arr)

