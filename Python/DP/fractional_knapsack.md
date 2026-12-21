Let's dry run your **Fractional Knapsack using Merge Sort** step by step. I'll explain every important line, especially why we use `[2]` in:

```
if left[i][2] >= right[j][2]:
```

First, understand that your code uses **Merge Sort to arrange items according to their profit/weight ratio in descending order** (highest ratio first).

# **1. Understand the input**

You have:

```
items = [    [60, 10],    [100, 20],    [120, 30]]capacity = 50
```

Each item contains two values:

- Index `0` = Profit
- Index `1` = Weight

Initially:

| Item | Profit `[0]` | Weight `[1]` |
| ---- | ------------ | ------------ |
| A    | 60           | 10           |
| B    | 100          | 20           |
| C    | 120          | 30           |

# **2. First function: fractional_knapsack()**

Let's execute:

```
answer = fractional_knapsack(items, capacity)
```

Python enters this function:

```
def fractional_knapsack(items, capacity):
```

Here:

- `items` contains three items.
- `capacity = 50`.

## **Step 1: Calculate profit/weight ratio**

```
for item in items:    item.append(item[0] / item[1])
```

Let's understand `append()`.

For every item, Python calculates:

\\[ Ratio = \frac{Profit}{Weight} \\]

**First iteration:**

```
item = [60, 10]item.append(60 / 10)
```

Result:

```
[60, 10, 6.0]
```

**Second iteration:**

```
item = [100, 20]item.append(100 / 20)
```

Result:

```
[100, 20, 5.0]
```

**Third iteration:**

```
item = [120, 30]item.append(120 / 30)
```

Result:

```
[120, 30, 4.0]
```

Now your items look like this:

| Item | Index `[0]` | Index `[1]` | Index `[2]` |
| ---- | ----------- | ----------- | ----------- |
| A    | 60          | 10          | 6.0         |
| B    | 100         | 20          | 5.0         |
| C    | 120         | 30          | 4.0         |



Important

**Why&#x20;**`[2]`**?**



Because we appended the ratio as the third element.

Remember Python indexing starts from zero:

# **60**

Index 0

Profit

# **10**

Index 1

Weight

# **6.0**

Index 2

Ratio

So, `item[2]` means access the profit/weight ratio.

# **3. Second function: merge_sort()**

Now Python executes:

```
items = merge_sort(items)
```

The current input is:

```
[    [60, 10, 6.0],    [100, 20, 5.0],    [120, 30, 4.0]]
```

## **Step 2: Base condition**

```
if len(items) <= 1:    return items
```

Meaning: If an array has zero or one element, it is already sorted.

Here, `len(items) = 3`, so the condition is false.

Python moves forward.

## **Step 3: Divide the array**

```
mid = len(items) // 2
```

Calculation:

\\[ mid = 3 // 2 = 1 \\]

Now:

```
left = merge_sort(items[:mid])right = merge_sort(items[mid:])
```

Remember:

- `items[:1]` takes elements from index 0 up to index 1 (excluding 1).
- `items[1:]` takes elements from index 1 to the end.

Therefore:

```
left = [[60, 10, 6.0]]right = [[100, 20, 5.0], [120, 30, 4.0]]
```

Python recursively calls merge_sort on both parts.

**Divide the right part again:**

```
[100, 20, 5.0]    [120, 30, 4.0]
```

Both contain one element, so the base condition becomes true and returns them unchanged.

Now the merging process begins.

## **Step 4: Combine (Merge)**

Now look at your merge function:

```
result = []i = j = 0
```

Here:

- `result = []` creates an empty list to store sorted items.
- `i = 0` points to the first element of the left list.
- `j = 0` points to the first element of the right list.

### **First merging: Right half**

We have:

```
left  = [[100, 20, 5.0]]right = [[120, 30, 4.0]]
```

Now execute:

```
while i < len(left) and j < len(right):
```

Both lists have one element.

Therefore:

```
0 < 1 and 0 < 1
```

Condition is TRUE.

Now comes your main question:

```
if left[i][2] >= right[j][2]:
```

Let's break this expression into pieces.

| Expression    | Meaning             | Value          |
| ------------- | ------------------- | -------------- |
| `left[i]`     | First item of left  | `[100,20,5.0]` |
| `left[i][2]`  | Ratio of left item  | 5.0            |
| `right[j]`    | First item of right | `[120,30,4.0]` |
| `right[j][2]` | Ratio of right item | 4.0            |

So Python actually checks:

```
if 5.0 >= 4.0:
```

This condition is TRUE.

Therefore:

```
result.append(left[i])i += 1
```

Result becomes:

```
result = [[100, 20, 5.0]]i = 1j = 0
```

Now the `while` condition becomes false because `i < len(left)` is false.

Python executes:

```
result.extend(left[i:])result.extend(right[j:])
```

Here:

- `left[1:]` is empty.
- `right[0:]` contains `[120, 30, 4.0]`.

Final result:

```
[[100, 20, 5.0], [120, 30, 4.0]]
```

**Why did we use&#x20;**`>=`**?**

Because we want descending order (highest ratio first).

For example:

```
5.0 >= 4.0 → TRUE → take 5.0 first
```

If we used `<=`, the smaller ratio would come first, which is not what we want for this greedy algorithm.

## **Step 5: Merge the complete left and right lists**

Now we return to the original merge operation.

```
left = [[60, 10, 6.0]]right = [    [100, 20, 5.0],    [120, 30, 4.0]]
```

Initially:

```
i = 0j = 0result = []
```

**First comparison:**

```
left[i][2] >= right[j][2]
```

Substitute the values:

```
6.0 >= 5.0
```

TRUE.

Execute:

```
result.append(left[i])i += 1
```

Now:

```
result = [[60, 10, 6.0]]i = 1j = 0
```

**Second comparison?**

The `while` loop checks:

```
i < len(left) and j < len(right)
```

Substitute:

```
1 < 1 and 0 < 2
```

FALSE.

So Python skips the comparison and executes:

```
result.extend(left[i:])result.extend(right[j:])
```

- `left[1:]` = `[]`
- `right[0:]` = `[[100,20,5.0], [120,30,4.0]]`

Final sorted result:

```
[    [60, 10, 6.0],    [100, 20, 5.0],    [120, 30, 4.0]]
```

Sorted successfully

Our items are now arranged by highest profit/weight ratio.

# **4. Third part: Greedy selection (Fractional Knapsack)**

Now Python returns to:

```
total_profit = 0
```

Initially:

```
total_profit = 0capacity = 50
```

Then:

```
for item in items:    profit, weight, ratio = item
```

This loop selects items in sorted order.

### **Iteration 1**

Current item:

```
item = [60, 10, 6.0]
```

Python unpacks it:

```
profit = 60weight = 10ratio = 6.0
```

Now:

```
if capacity >= weight:
```

Substitute:

```
50 >= 10
```

TRUE.

Execute:

```
total_profit += profitcapacity -= weight
```

Calculation:

```
total_profit = 0 + 60 = 60capacity = 50 - 10 = 40
```

We take the complete item.

### **Iteration 2**

Current item:

```
item = [100, 20, 5.0]
```

Values:

```
profit = 100weight = 20ratio = 5.0
```

Check:

```
40 >= 20
```

TRUE.

Calculation:

```
total_profit = 60 + 100 = 160capacity = 40 - 20 = 20
```

Again, we take the complete item.

### **Iteration 3**

Current item:

```
item = [120, 30, 4.0]
```

Values:

```
profit = 120weight = 30ratio = 4.0
```

Check:

```
20 >= 30
```

FALSE.

Now Python executes the `else` block:

```
total_profit += ratio * capacitybreak
```

Why multiply ratio by capacity?

Because we cannot take the complete item. We can only take a fraction.

Available capacity = 20

Profit per unit weight = 4

Therefore:

\\[ Profit = 4 \times 20 = 80 \\]

Update:

```
total_profit = 160 + 80
```

So:

```
total_profit = 240
```

The `break` statement stops the loop because the knapsack is full.

# **5. Complete dry-run table**

| Iteration | Item | Ratio | Capacity before | Taken         | Profit |
| --------- | ---- | ----- | --------------- | ------------- | ------ |
| 1         | A    | 6.0   | 50              | Full (10)     | 60     |
| 2         | B    | 5.0   | 40              | Full (20)     | 100    |
| 3         | C    | 4.0   | 20              | Fraction (20) | 80     |

**Final calculation**

[ 60+100+80=240]

# **240**

Maximum Profit

# **6. Understand the complete flow visually**

**Original items**

`[60,10] [100,20] [120,30]`

**Calculate ratios**

`[60,10,6] [100,20,5] [120,30,4]`

**Merge Sort (descending)**

`6 → 5 → 4`

**Greedy selection**

Take full A, full B, and 20 weight units of C.

**Maximum Profit = 240**

# **7. Check your understanding**

Try answering these three questions:

**Question 1. Why do we use left[i][2] in the merge condition?**

To access profit

To access weight

To access profit/weight ratio

**Question 2. Why do we use >= instead of <=?**

To sort in ascending order

To sort in descending order

To calculate total weight


Check answers

**One important coding note:** Your `item.append()` changes the original `items` list. If you call `fractional_knapsack()` again with the same list, it will append another ratio and your three-variable unpacking may fail. For reusable code, make a copy of each item before appending the ratio.