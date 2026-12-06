# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         key = arr[i]
#         j = i - 1

#         while j >= 0 and arr[j] > key:
#             arr[j + 1] = arr[j]
#             j -= 1

#         arr[j + 1] = key



# n = int(input("Enter number of elements: "))
# arr = []

# for i in range(n):
#     arr.append(int(input("Enter element: ")))

# insertion_sort(arr)

# print("Sorted array:", arr)






def create_lis():
    lis = []
    n = input("Enter size of list: ")

    while n.isdigit() == False:
        n = input("Enter integer type size: ")

    n = int(n)

    for i in range(n):
        ele = input(f"Enter ele {i}: ")

        while ele.isdigit() == False:
            ele = input("Enter int type ele: ")

        lis.append(int(ele))

    return lis


def Insertion_s(lis):
    n = len(lis)

    for i in range(1, n):
        key = lis[i]
        j = i - 1

        while j >= 0 and lis[j] > key:
            lis[j + 1] = lis[j]
            j -= 1

        lis[j + 1] = key

    return lis

res = create_lis()
sort_lis = Insertion_s(res)

print("Sorted arr:", sort_lis) 




