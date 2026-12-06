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


def partition(arr, low, high):
    pivot = arr[low]
    i = low + 1
    j = high

    while True:
        while i <= high and arr[i] <= pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    arr[low], arr[j] = arr[j], arr[low]
    return j


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


arr = create_lis()

quick_sort(arr, 0, len(arr) - 1)

print("Sorted arr:", arr)