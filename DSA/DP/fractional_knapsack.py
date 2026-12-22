
def merge_sort(items):

    # Base case
    if len(items) <= 1:
        return items

    # Divide
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    # Combine (Merge)
    result = []
    i = j = 0

    while i < len(left) and j < len(right):

        if left[i][2] >= right[j][2]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def fractional_knapsack(items, capacity):

    # Calculate the  ratio by using profit/weight= ratio
    for item in items:
        item.append(item[0] / item[1])

    # Sort by ratio using Merge Sort
    items = merge_sort(items)

    total_profit = 0

    # Select items greedily
    for item in items:

        profit, weight, ratio = item

        if capacity >= weight:
            total_profit += profit
            capacity -= weight

        else:
            total_profit += ratio * capacity
            break

    return total_profit


# [Profit, Weight]
items = [
    [60, 10],
    [100, 20],
    [120, 30]
]

capacity = 50

answer = fractional_knapsack(items, capacity)

print("Maximum Profit:", answer)



