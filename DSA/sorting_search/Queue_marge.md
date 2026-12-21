## Queue & Marge sort code explanation though  dry run 



Let's dry run your **Quick Sort code line by line**, including:

1. `create_lis()` – how the list is created.
2. `is_sorted()` – how the program checks whether the list is already sorted.
3. `partition()` – how the pivot is selected and elements are swapped.
4. `quick_sort()` – how recursion works.
5. Final output.

I'll explain every variable (`i`, `j`, `low`, `high`, `pi`) and every loop condition.

# **1. Input example**

For our dry run, let's enter the following values:

```
Enter size of list: 6

Enter ele 0: 5
Enter ele 1: 3
Enter ele 2: 8
Enter ele 3: 4
Enter ele 4: 2
Enter ele 5: 7
```

Our initial array is:

**Initial array**

**5**

Index 0

**3**

Index 1

**8**

Index 2

**4**

Index 3

**2**

Index 4

**7**

Index 5

Array = [5, 3, 8, 4, 2, 7]

# **2. Dry run: create_lis()**

Your function:

```
def create_lis():    lis = []    n = input("Enter size of list: ")    while not n.isdigit():        n = input("Enter integer type size: ")    n = int(n)    for i in range(n):        ele = input(f"Enter ele {i}: ")        while not ele.isdigit():            ele = input("Enter integer type ele: ")        lis.append(int(ele))    return lis
```

Let's execute it line by line.

| Code                    | What happens                            |
| ----------------------- | --------------------------------------- |
| `lis = []`              | Creates an empty list.                  |
| `n = input(...)`        | User enters `6`.                        |
| `while not n.isdigit()` | Checks whether 6 contains only digits.  |
| `n = int(n)`            | Converts string `"6"` into integer `6`. |
| `for i in range(n)`     | Loop executes 6 times, from 0 to 5.     |

Now the `for` loop starts.

**Iteration 1:**

```
i = 0ele = input(...)
```

User enters `5`.

```
while not ele.isdigit():
```

`"5".isdigit()` returns `True`.

Therefore, `not True` becomes `False`, so the while loop doesn't execute.

```
lis.append(int(ele))
```

Adds 5 to the list.

`lis = [5]`

**Iteration 2:**

`i = 1`, user enters `3`.

`lis = [5, 3]`

**Iteration 3:**

`i = 2`, user enters `8`.

`lis = [5, 3, 8]`

**Iteration 4:**

`i = 3`, user enters `4`.

`lis = [5, 3, 8, 4]`

**Iteration 5:**

`i = 4`, user enters `2`.

`lis = [5, 3, 8, 4, 2]`

**Iteration 6:**

`i = 5`, user enters `7`.

`lis = [5, 3, 8, 4, 2, 7]`

Now:

```
return lis
```

Returns the list.

Function completed

```
arr = [5, 3, 8, 4, 2, 7]
```

# **3. Dry run: is_sorted()**

Your code:

```
def is_sorted(arr):    for i in range(len(arr) - 1):        if arr[i] > arr[i + 1]:            return False    return True
```

The purpose is to check whether the array is already sorted in ascending order.

First:

```
len(arr) = 6
```

Therefore:

```
range(len(arr) - 1)range(5)
```

The loop executes for `i = 0, 1, 2, 3, 4`.

Let's check:

| Iteration | Condition | Result |
| --------- | --------- | ------ |
| i = 0     | `5 > 3`   | True   |

The condition is True, so:

```
return False
```

The function immediately stops. It doesn't check the remaining elements.

Now your main code:

```
if is_sorted(arr):    print("Array is already sorted:", arr)else:    quick_sort(arr, 0, len(arr) - 1)
```

Since `is_sorted(arr)` returns `False`, the `else` block executes.

```
quick_sort(arr, 0, 5)
```

Now the actual Quick Sort begins.

# **4. Dry run: partition()**

First, understand these four variables.

| Variable | Meaning                                |
| -------- | -------------------------------------- |
| `low`    | Starting index of the current subarray |
| `high`   | Ending index of the current subarray   |
| `i`      | Moves from left to right               |
| `j`      | Moves from right to left               |

Your partition code:

```
def partition(arr, low, high):    pivot = arr[low]    i = low + 1    j = high    while True:        while i <= high and arr[i] <= pivot:            i += 1        while j > low and arr[j] > pivot:            j -= 1        if i < j:            arr[i], arr[j] = arr[j], arr[i]        else:            break    arr[low], arr[j] = arr[j], arr[low]    return j
```

## **First partition call**

```
quick_sort(arr, 0, 5)
```

So:

```
low = 0high = 5
```

**Line 1:**

```
pivot = arr[low]
```

`arr[0] = 5`

Therefore:

```
pivot = 5
```

Our pivot is 5.

**Line 2:**

```
i = low + 1
```

`i = 0 + 1 = 1`

**Line 3:**

```
j = high
```

`j = 5`

Current values:

**Pivot = 5**\
**i = 1, j = 5**

**5**

0

**3**

1

**8**

2

**4**

3

**2**

4

**7**

5

Pivoti →← j

## **Understanding the first while loop**

```
while i <= high and arr[i] <= pivot:    i += 1
```

Remember: `i = 1`, `high = 5`, `pivot = 5`.

**Iteration 1:**

```
i <= high1 <= 5  → Truearr[i] <= pivotarr[1] <= 53 <= 5  → True
```

Both conditions are True.

Therefore:

```
i += 1
```

Now `i = 2`.

**Iteration 2:**

```
2 <= 5  → Truearr[2] <= 58 <= 5  → False
```

The second condition is False.

Therefore, the while loop stops.

Important: `i` does not increase when the element is greater than the pivot.

Current values:

```
i = 2
j = 5
```

## **Understanding the second while loop**

```
while j > low and arr[j] > pivot:    j -= 1
```

Remember:

```
j = 5
low = 0
pivot = 5
```

**Iteration 1:**

```
j > low5 > 0  → Truearr[j] > pivotarr[5] > 57 > 5  → True
```

Both conditions are True.

Therefore:

```
j -= 1
```

Now `j = 4`.

**Iteration 2:**

```
4 > 0  → Truearr[4] > 52 > 5  → False
```

The while loop stops.

Now:

```
i = 2
j = 4
```

## **Now comes the important swapping condition**

```
if i < j:    arr[i], arr[j] = arr[j], arr[i]
```

Substitute the values:

```
if 2 < 4:
```

True!

Therefore:

```
arr[2], arr[4] = arr[4], arr[2]
```

Before swapping:

```
arr = [5, 3, 8, 4, 2, 7]
             ↑     ↑
             i     j
```

After swapping:

```
arr = [5, 3, 2, 4, 8, 7]
```

Notice that `i` and `j` are not explicitly increased or decreased after this swap. They will be checked again by the two inner while loops.

## **Second iteration of the outer while loop**

We are still inside:

```
while True:
```

Current values:

```
pivot = 5
i = 2
j = 4
arr = [5, 3, 2, 4, 8, 7]
```

**First inner while loop:**

```
while i <= high and arr[i] <= pivot:
```

- `2 <= 5` → True
- `arr[2] = 2`, so `2 <= 5` → True.
- `i += 1`, now `i = 3`.

Check again:

- `3 <= 5` → True.
- `arr[3] = 4`, so `4 <= 5` → True.
- `i += 1`, now `i = 4`.

Check again:

- `4 <= 5` → True.
- `arr[4] = 8`, so `8 <= 5` → False.

The loop stops.

**Second inner while loop:**

```
while j > low and arr[j] > pivot:
```

- `4 > 0` → True.
- `arr[4] = 8`, so `8 > 5` → True.
- `j -= 1`, now `j = 3`.

Check again:

- `3 > 0` → True.
- `arr[3] = 4`, so `4 > 5` → False.

The loop stops.

Now:

```
i = 4
j = 3
```

**Check the swapping condition:**

```
if i < j:
```

```
if 4 < 3:
```

False!

Therefore, the `else` block executes:

```
break
```

This breaks the outer `while True` loop.

## **What happens after break?**

Execution moves to:

```
arr[low], arr[j] = arr[j], arr[low]
```

Current values:

```
low = 0
j = 3
```

So:

```
arr[0], arr[3] = arr[3], arr[0]
```

Before:

```
[5, 3, 2, 4, 8, 7]
```

After:

```
[4, 3, 2, 5, 8, 7]
```

The pivot 5 is now in its correct position.

Finally:

```
return j
```

Returns:

```
return 3
```

So:

```
pi = 3
```

# **5. Dry run: quick_sort() – Recursion**

Your code:

```
def quick_sort(arr, low, high):    if low < high:        pi = partition(arr, low, high)        quick_sort(arr, low, pi - 1)        quick_sort(arr, pi + 1, high)
```

Let's understand what happens.

The first call was:

```
quick_sort(arr, 0, 5)
```

After partition:

```
arr = [4, 3, 2, 5, 8, 7]
pi = 3
```

Now execution returns to `quick_sort()`.

**Line 1:**

```
if low < high:
```

`0 < 5` → True.

**Line 2:**

```
pi = partition(arr, low, high)
```

Already executed. `pi = 3`.

**Line 3:**

```
quick_sort(arr, low, pi - 1)
```

Substitute the values:

```
quick_sort(arr, 0, 2)
```

Why 2?

Because:

```
pi - 1 = 3 - 1 = 2
```

We now sort the left subarray.

**Current array**

**4**

0

**3**

1

**2**

2

**5**

3

**8**

4

**7**

5

Blue = left subarray to sort

Yellow = pivot already in correct position

## **Second partition call: quick_sort(arr, 0, 2)**

Current array:

```
arr = [4, 3, 2, 5, 8, 7]
```

Values:

```
low = 0high = 2
```

**Step 1: Select pivot**

```
pivot = arr[low]
```

```
pivot = arr[0] = 4
```

**Step 2: Initialize pointers**

```
i = low + 1 = 1j = high = 2
```

**Step 3: First inner while loop**

```
while i <= high and arr[i] <= pivot:
```

First check:

```
i = 1
1 <= 2 → True
arr[1] = 3
3 <= 4 → True
```

Therefore:

```
i += 1
```

Now `i = 2`.

Check again:

```
2 <= 2 → True
arr[2] = 2
2 <= 4 → True
```

Therefore:

```
i += 1
```

Now `i = 3`.

Check again:

```
3 <= 2 → False
```

The loop stops.

**Step 4: Second inner while loop**

```
while j > low and arr[j] > pivot:
```

```
j = 2
2 > 0 → True

arr[2] = 2
2 > 4 → False
```

The loop stops.

Current values:

```
i = 3
j = 2
```

**Step 5: Check swapping condition**

```
if i < j:
```

```
3 < 2 → False
```

So:

```
break
```

The outer while loop stops.

**Step 6: Place pivot in its correct position**

```
arr[low], arr[j] = arr[j], arr[low]
```

Substitute:

```
arr[0], arr[2] = arr[2], arr[0]
```

Before:

```
[4, 3, 2, 5, 8, 7]
```

After:

```
[2, 3, 4, 5, 8, 7]
```

**Step 7: Return pivot index**

```
return j
```

Therefore:

```
pi = 2
```

Our array is now:

**2**

0

**3**

1

**4**

2

**5**

3

**8**

4

**7**

5

Pivot 4 is now at index 2.

## **Third recursive call: quick_sort(arr, 0, 1)**

Return to:

```
quick_sort(arr, low, pi - 1)
```

Here:

```
quick_sort(arr, 0, 2 - 1)
```

So:

```
quick_sort(arr, 0, 1)
```

Again:

```
if low < high:
```

`0 < 1` → True.

Now partition executes.

**Third partition call:**

```
pivot = arr[0] = 2i = 1j = 1
```

First inner while loop:

```
while i <= high and arr[i] <= pivot:
```

```
1 <= 1 → True
arr[1] = 3
3 <= 2 → False
```

Stops. `i = 1`.

Second inner while loop:

```
while j > low and arr[j] > pivot:
```

```
1 > 0 → True
arr[1] = 3
3 > 2 → True
```

Therefore:

```
j -= 1
```

Now `j = 0`.

Check again:

```
0 > 0 → False
```

Stops.

Now:

```
i = 1
j = 0
```

Swapping condition:

```
if i < j:
```

`1 < 0` → False.

Therefore, `break` executes.

Now:

```
arr[low], arr[j] = arr[j], arr[low]
```

```
arr[0], arr[0] = arr[0], arr[0]
```

No change.

Array remains:

```
[2, 3, 4, 5, 8, 7]
```

Return:

```
pi = 0
```

### **What happens next?**

Your two recursive calls are:

```
quick_sort(arr, low, pi - 1)quick_sort(arr, pi + 1, high)
```

Substitute:

First call:

```
quick_sort(arr, 0, -1)
```

Check:

```
if 0 < -1:
```

False!

So this call immediately returns without executing partition.

Second call:

```
quick_sort(arr, 1, 1)
```

Check:

```
if 1 < 1:
```

False!

This also returns without executing partition.

**Important:** When `low >= high`, recursion stops. This is your base condition.

## **Return to the previous recursive call**

We have completed:

```
quick_sort(arr, 0, 1)
```

Now return to:

```
quick_sort(arr, 0, 2)
```

Its second recursive call is:

```
quick_sort(arr, pi + 1, high)
```

Substitute:

```
quick_sort(arr, 2 + 1, 2)
```

Therefore:

```
quick_sort(arr, 3, 2)
```

Check:

```
if 3 < 2:
```

False!

No partition is performed.

The entire left subarray is now sorted.

# **6. Sort the right subarray**

Now return to the original call:

```
quick_sort(arr, 0, 5)
```

Its second recursive call is:

```
quick_sort(arr, pi + 1, high)
```

Substitute:

```
quick_sort(arr, 3 + 1, 5)
```

Therefore:

```
quick_sort(arr, 4, 5)
```

Current array:

```
[2, 3, 4, 5, 8, 7]
```

We now sort the right subarray.

**2**

0

**3**

1

**4**

2

**5**

3

**8**

4

**7**

5

Blue = right subarray to sort

## **Fourth partition call: quick_sort(arr, 4, 5)**

Initialize:

```
pivot = arr[low]
```

```
pivot = arr[4] = 8
```

Pointers:

```
i = low + 1 = 5j = high = 5
```

**First inner while loop:**

```
while i <= high and arr[i] <= pivot:
```

```
5 <= 5 → True
arr[5] = 7
7 <= 8 → True
```

Therefore:

```
i += 1
```

Now `i = 6`.

Check again:

```
6 <= 5 → False
```

Stops.

**Second inner while loop:**

```
while j > low and arr[j] > pivot:
```

```
5 > 4 → True
arr[5] = 7
7 > 8 → False
```

Stops.

Current values:

```
i = 6
j = 5
```

**Swapping condition:**

```
if i < j:
```

`6 < 5` → False.

Therefore:

```
break
```

Now place pivot:

```
arr[low], arr[j] = arr[j], arr[low]
```

```
arr[4], arr[5] = arr[5], arr[4]
```

Before:

```
[2, 3, 4, 5, 8, 7]
```

After:

```
[2, 3, 4, 5, 7, 8]
```

Return:

```
pi = 5
```

Now the two recursive calls:

First:

```
quick_sort(arr, 4, 4)
```

`4 < 4` → False.

Second:

```
quick_sort(arr, 6, 5)
```

`6 < 5` → False.

Both calls stop.

Quick Sort completed

# **7. Complete recursion tree**

This is how all the recursive calls happened:

```
quick_sort(0, 5)
       |
       | pi = 3
       |
       +---- quick_sort(0, 2)
       |            |
       |            | pi = 2
       |            |
       |            +---- quick_sort(0, 1)
       |            |          |
       |            |          | pi = 0
       |            |          |
       |            |          +---- quick_sort(0, -1) STOP
       |            |          |
       |            |          +---- quick_sort(1, 1) STOP
       |            |
       |            +---- quick_sort(3, 2) STOP
       |
       +---- quick_sort(4, 5)
                    |
                    | pi = 5
                    |
                    +---- quick_sort(4, 4) STOP
                    |
                    +---- quick_sort(6, 5) STOP
```

# **8. Complete dry-run table**

This table is useful for your examination preparation.

| Partition | low | high | Pivot | Final pivot index |
| --------- | --- | ---- | ----- | ----------------- |
| 1         | 0   | 5    | 5     | 3                 |
| 2         | 0   | 2    | 4     | 2                 |
| 3         | 0   | 1    | 2     | 0                 |
| 4         | 4   | 5    | 8     | 5                 |

**Final sorted array**

# **2**

0

# **3**

1

# **4**

2

# **5**

3

# **7**

4

# **8**

5

Successfully sorted

```
Sorted array: [2, 3, 4, 5, 7, 8]
```

# **9. Important concepts you should remember**

| Concept            | Meaning                                                    |
| ------------------ | ---------------------------------------------------------- |
| `pivot`            | Element used to divide the array                           |
| `i`                | Searches for an element greater than the pivot             |
| `j`                | Searches for an element smaller than or equal to the pivot |
| `if i < j`         | Checks whether swapping is possible                        |
| `break`            | Stops the partition loop                                   |
| `arr[low], arr[j]` | Places pivot in its correct position                       |
| `return j`         | Returns the pivot's final index                            |
| `pi - 1`           | Recursively sorts the left part                            |
| `pi + 1`           | Recursively sorts the right part                           |
| `if low < high`    | Base condition for recursion                               |

## **10. Test your understanding**

Try answering these three questions without looking at the explanation.

**1. In the first partition, why does i stop at index 2?**

Because arr[2] is smaller than pivot

Because arr[2] is greater than pivot

Because i reaches high



### MARGE SORT 
```py '=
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
```

```
17, 12, 3, 4, 1
```

First, remember these three things:

1. `lis` is the list belonging to the current function call.
2. `left` and `right` are separate lists created using slicing.
3. `Marge_s(left)` must finish before Python executes `Marge_s(right)`.

# **Part 1. Executing&#x20;**`create_lis()`

Your program starts here:

```
res = create_lis()
```

Python enters the `create_lis()` function.

### **Step 1: Initialize an empty list**

```
lis = []
```

Current value:

```
lis = []
```

### **Step 2: Take the size of the list**

```
n = input("Enter size of list:")
```

Suppose you enter:

```
5
```

Now:

```
n = "5"
```

Notice that `input()` initially returns a string.

### **Step 3: Validate the size**

```
while(n.isdigit() == False):    n = input("Enter int type")
```

Check:

```
"5".isdigit() == False
```

Result: `False`

Therefore, the while loop does not execute.

### **Step 4: Convert the size into an integer**

```
n = int(n)
```

Now:

```
n = 5
```

### **Step 5: Execute the for loop**

```
for i in range(n):
```

Since `n = 5`, the loop executes five times.

| Iteration | i | Input (`ele`) | After `int()` | lis               |
| --------- | - | ------------- | ------------- | ----------------- |
| 1         | 0 | "17"          | 17            | [17]              |
| 2         | 1 | "12"          | 12            | [17, 12]          |
| 3         | 2 | "3"           | 3             | [17, 12, 3]       |
| 4         | 3 | "4"           | 4             | [17, 12, 3, 4]    |
| 5         | 4 | "1"           | 1             | [17, 12, 3, 4, 1] |

Let's understand the statements inside the loop.

```
ele = input("Enter integer value:")
```

Takes the input as a string.

```
while(ele.isdigit() == False):    ele = input("Enter int type")
```

Checks whether the input contains only digits. If not, it asks again.

```
ele = int(ele)
```

Converts the string into an integer.

```
lis.append(ele)
```

Adds the integer to the list.

After all five iterations:

```
lis = [17, 12, 3, 4, 1]
```

### **Step 6: Return the list**

```
return lis
```

The function finishes and returns:

```
res = [17, 12, 3, 4, 1]
```

# **Part 2. Executing&#x20;**`Marge_s(res)`

Now Python executes:

```
sort_lis = Marge_s(res)
```

The function receives:

```
lis = [17, 12, 3, 4, 1]
```

## **Step 1: First function call**

```
def Marge_s(lis):
```

Current list:

```
lis = [17, 12, 3, 4, 1]
```

Check:

```
if(len(lis) > 1):
```

`5 > 1` → True.

Therefore, enter the if block.

```
mid = len(lis) // 2
```

`mid = 5 // 2 = 2`

Now:

```
left = lis[:mid]
```

`left = [17, 12]`

```
right = lis[mid:]
```

`right = [3, 4, 1]`

Our current situation:

**First function call**

# **[17, 12, 3, 4, 1]**

**left**

[17, 12]

**right**

[3, 4, 1]

Now comes the most important part.

```
Marge_s(left)
```

Python pauses the first function call and enters another function call.

## **Step 2: Second function call – sorting left**

Now:

```
Marge_s([17, 12])
```

The current `lis` is `[17, 12]`.

```
if(len(lis) > 1):
```

`2 > 1` → True.

```
mid = len(lis) // 2
```

`mid = 2 // 2 = 1`

```
left = lis[:mid]
```

`left = [17]`

```
right = lis[mid:]
```

`right = [12]`

**Second function call**

## **[17, 12]**

**left**

[17]

**right**

[12]

Now execute:

```
Marge_s(left)
```

## **Step 3: Third function call –&#x20;**`[17]`

Now:

```
Marge_s([17])
```

Check:

```
if(len(lis) > 1):
```

`1 > 1` → False.

Therefore, the entire if block is skipped.

There is no division and no merging.

The function reaches its end and returns `None` because your current code has no `return lis` outside the if block.

**Important:** This does not cause a problem here because you are not assigning the returned value to `left`.

Python now returns to the second function call, exactly where it stopped.

## **Step 4: Fourth function call –&#x20;**`[12]`

Python now executes:

```
Marge_s(right)
```

Current:

```
right = [12]
```

It calls:

```
Marge_s([12])
```

Check:

```
if(len(lis) > 1):
```

`1 > 1` → False.

Again, the if block is skipped, and this call returns `None`.

Now both recursive calls inside `Marge_s([17, 12])` have finished.

Python returns to the second function call.

## **Step 5: Merging&#x20;**`[17]`**&#x20;and&#x20;**`[12]`

We are back here:

```
lis = [17, 12] left = [17] right = [12]
```

Now Python executes:

```
i = k = j = 0
```

All three variables are initialized:

| Variable | Value |
| -------- | ----- |
| i        | 0     |
| j        | 0     |
| k        | 0     |

### **First while loop**

```
while(i < len(left) and j < len(right)):
```

Check:

- `0 < 1` → True
- `0 < 1` → True

Both are True, so enter the loop.

```
if(left[i] < right[j]):
```

Substitute:

```
17 < 12
```

False.

Therefore, execute `else`:

```
lis[k] = right[j]
```

Substitute:

```
lis[0] = right[0]lis[0] = 12
```

Current list:

`lis = [12, 12]`

Next:

```
j = j + 1
```

`j = 1`

```
k = k + 1
```

`k = 1`

Current variables:

| i | j | k |
| - | - | - |
| 0 | 1 | 1 |

Check the while condition again:

```
0 < 1 and 1 < 1
```

False.

The first while loop stops.

### **Second while loop**

```
while(i < len(left)):
```

`0 < 1` → True.

Execute:

```
lis[k] = left[i]
```

Substitute:

```
lis[1] = left[0]lis[1] = 17
```

Now:

`lis = [12, 17]`

Update:

```
i = i + 1  # i = 1k = k + 1  # k = 2
```

Check again:

`1 < 1` → False.

Second while loop stops.
**now confution is left list is merge 12,17 but it copied to lis not orojinally merge  so len(left) value is 1 and len of right val is 1 and 1<1 is false**

### **Third while loop**

```
while(j < len(right)):
```

`1 < 1` → False.

It does not execute.

Now:

```
return lis
```

Returns:

```
[12, 17]
```

First half sorted

**Now remember where Python was paused!** It returns to the first function call, which was waiting at:

```
Marge_s(left)
```

The first call's `left` list is now sorted:

```
left = [12, 17]
```

# **Part 3. Sorting the right side&#x20;**`[3, 4, 1]`

We have returned to the first function call:

```
Marge_s([17, 12, 3, 4, 1])
```

Its current state:

```
lis   = [17, 12, 3, 4, 1]left  = [12, 17]right = [3, 4, 1]
```

**Python continues with the next statement:**

```
Marge_s(right)
```

## **Step 6: Fifth function call –&#x20;**`[3, 4, 1]`

Now:

```
lis = [3, 4, 1]
```

Check:

```
if(len(lis) > 1):
```

`3 > 1` → True.

Calculate:

```
mid = len(lis) // 2
```

`mid = 3 // 2 = 1`

Divide:

```
left = lis[:mid]
```

`left = [3]`

```
right = lis[mid:]
```

`right = [4, 1]`

**Fifth function call**

## **[3, 4, 1]**

**left**

[3]

**right**

[4, 1]

Now execute:

```
Marge_s(left)
```

## **Step 7: Sixth function call –&#x20;**`[3]`

Current:

```
lis = [3]
```

Check:

`1 > 1` → False.

The if block is skipped.

The function finishes and returns `None`.

Python returns to the fifth function call.

## **Step 8: Seventh function call –&#x20;**`[4, 1]`

Python now executes:

```
Marge_s(right)
```

Current:

```
lis = [4, 1]
```

Check:

`2 > 1` → True.

Calculate:

```
mid = 2 // 2
```

`mid = 1`

Divide:

```
left = [4] right = [1]
```

Now execute:

```
Marge_s(left)
```

### **Eighth function call –&#x20;**`[4]`

Check:

`1 > 1` → False.

The if block is skipped. Function finishes and returns `None`.

Now Python returns to the seventh function call.

Next:

```
Marge_s(right)
```

### **Ninth function call –&#x20;**`[1]`

Check:

`1 > 1` → False.

Again, the if block is skipped. Function finishes and returns `None`.

Python returns to the seventh function call.

## **Step 9: Merging&#x20;**`[4]`**&#x20;and&#x20;**`[1]`

Current state:

```
lis   = [4, 1]left  = [4]right = [1]
```

Execute:

```
i = k = j = 0
```

| Variable | Value |
| -------- | ----- |
| i        | 0     |
| j        | 0     |
| k        | 0     |

### **First while loop**

```
while(i < len(left) and j < len(right)):
```

`0 < 1 and 0 < 1` → True.

Enter the loop.

```
if(left[i] < right[j]):
```

`4 < 1` → False.

Execute:

```
lis[k] = right[j]
```

`lis[0] = 1`

Now:

```
lis = [1, 1]
```

Update:

```
j = j + 1  # j=1, k = k + 1  # k=1
```

Check the while condition:

`0 < 1 and 1 < 1` → False.

First loop stops.

### **Second while loop**

```
while(i < len(left)):
```

`0 < 1` → True.

Execute:

```
lis[k] = left[i]
```

`lis[1] = 4`

Now:

```
lis = [1, 4]
```

Update:

```
i = i + 1  i=1 # 1k = k + 1  #k= 2
```

Check again:

`1 < 1` → False.

Second loop stops.

### **Third while loop**

```
while(j < len(right)):
```

`1 < 1` → False.

It does not execute.

Finally:

```
return lis
```

Returns:

```
[1, 4]
```

Second half sorted

Python returns to the fifth function call.(line number 5 something )

Its current state is now:

```
lis   = [3, 4, 1]left  = [3]right = [1, 4]
```

Notice that `right` has been sorted!

## **Step 10: Merging&#x20;**`[3]`**&#x20;and&#x20;**`[1, 4]`

Now Python continues executing the merging statements in the fifth function call.

```
i = k = j = 0
```

| Variable | Value |
| -------- | ----- |
| i        | 0     |
| j        | 0     |
| k        | 0     |

### **First while loop**

```
while(i < len(left) and j < len(right)):
```

`0 < 1 and 0 < 2` → True.

Enter the loop.

**Iteration 1:**

```
if(left[i] < right[j]):
```

`3 < 1` → False.

Execute:

```
lis[k] = right[j]
```

`lis[0] = 1`

Current:

```
lis = [1, 4, 1]
```

Update:

```
j = j + 1  # j = 1, k = k + 1  # k = 1
```

**Iteration 2:**

Check:

`1 < 1 and 1 < 2` → False.

The first while loop stops because the left list has no more elements.

### **Second while loop**

```
while(i < len(left)):
```

`0 < 1` → True.

Execute:

```
lis[k] = left[i]
```

`lis[1] = 3`

Current:

```
lis = [1, 3, 1]
```

Update:

```
i = i + 1  # i = 1 , k = k + 1  # k = 2
```

Check again:

`1 < 1` → False.

Second while loop stops.

### **Third while loop**

```
while(j < len(right)):
```

`1 < 2` → True.

Execute:

```
lis[k] = right[j]
```

`lis[2] = 4`

Current:

```
lis = [1, 3, 4]
```

Update:

```
j = j + 1  # j = 2k = k + 1  # k = 3
```

Check again:

`2 < 2` → False.

Third while loop stops.

Finally:

```
return lis
```

Returns:

```
[1, 3, 4]
```

Right half sorted

# **Part 4. Final merging –&#x20;**`[12, 17]`**&#x20;and&#x20;**`[1, 3, 4]`

This is the most important stage.

Python has now completed both recursive calls:

```
Marge_s(left)Marge_s(right)
```

It returns to the very first function call:

```
Marge_s([17, 12, 3, 4, 1])
```

Its current values are:

```
lis   = [17, 12, 3, 4, 1]left  = [12, 17]right = [1, 3, 4]
```

Now execute:

```
i = k = j = 0
```

| Variable | Value |
| -------- | ----- |
| i        | 0     |
| j        | 0     |
| k        | 0     |

## **Step 11: First while loop – final merging**

```
while(i < len(left) and j < len(right)):
```

Check:

`0 < 2 and 0 < 3` → True.

**Iteration 1**

```
if(left[i] < right[j]):
```

`12 < 1` → False.

Execute:

```
lis[k] = right[j]
```

`lis[0] = 1`

Current `lis`:

`[1, 12, 3, 4, 1]`

Update:

```
j = j + 1  # j = 1k = k + 1  # k = 1
```

**Iteration 2**

Check:

`1 < 2 and 1 < 3` → True.

Comparison:

`12 < 3` → False.

Execute:

```
lis[1] = right[1]
```

`lis[1] = 3`

Current:

`[1, 3, 3, 4, 1]`

Update:

```
j = 2k = 2
```

**Iteration 3**

Check:

`2 < 2 and 2 < 3` → False.

The first while loop stops because `left` has been exhausted? No! Be careful: `i` is still 0, so it is the condition `i < len(left)` that is True (`0 < 2`). The actual reason is that we need to correct the previous comparison: `i` was never incremented, so `i < 2` is still True.

Therefore, the third iteration DOES execute.

Comparison:

`12 < 4` → False.

Execute:

```
lis[2] = right[2]
```

`lis[2] = 4`

Current:

`[1, 3, 4, 4, 1]`

Update:

```
j = 3k = 3
```

Now check:

`0 < 2 and 3 < 3` → False.

The first while loop stops because the right list is exhausted.

## **Step 12: Second while loop – copy remaining left elements**

```
while(i < len(left)):
```

Check:

`0 < 2` → True.

Execute:

```
lis[k] = left[i]
```

`lis[3] = left[0]`

`lis = [1, 3, 4, 12, 1]`

Update:

```
i = 1k = 4
```

Check again:

`1 < 2` → True.

Execute:

```
lis[4] = left[1]
```

`lis = [1, 3, 4, 12, 17]`

Update:

```
i = 2k = 5
```

Check again:

`2 < 2` → False.

Second while loop stops.

## **Step 13: Third while loop – copy remaining right elements**

```
while(j < len(right)):
```

Check:

`3 < 3` → False.

It does not execute because all right-side elements have already been copied.

## **Step 14: Return the final list**

```
return lis
```

Returns:

```
[1, 3, 4, 12, 17]
```

Now Python returns to the main program:

```
sort_lis = Marge_s(res)
```

Therefore:

```
sort_lis = [1, 3, 4, 12, 17]
```

Finally:

```
print(sort_lis)
```

Program output

# **[1, 3, 4, 12, 17]**

# **Part 5. Complete execution summary**

Here is the complete order in which Python executes your recursive calls.

## **Merge Sort execution tree**

Division happens from top to bottom; merging happens from bottom to top.

**[17, 12, 3, 4, 1]**

[17, 12]

[17]

[12]

[12, 17]

[3, 4, 1]

[3]

[4, 1]

[1, 3, 4]

**Final merge**

# **[1, 3, 4, 12, 17]**





Yes!! You are absolutely right. After sorting `[17, 12]` into `[12, 17]`, Python returns to the previous function call and executes `Marge_s(right)`.

Your main confusion is: **How does Python know that&#x20;**`right`**&#x20;is&#x20;**`[3, 4, 1]`**&#x20;and not&#x20;**`[12, 17]`**?**

The answer is: **Every recursive function call has its own local variables.** Let's understand this carefully.

## **1. First function call: Original list**

Python starts:

```
Marge_s([17, 12, 3, 4, 1])
```

Inside this function:

```
lis = [17, 12, 3, 4, 1]left = lis[:2]   # [17, 12]right = lis[2:]  # [3, 4, 1]
```

Think of these as three separate lists in memory:

**First function call (parent)**

`lis` = [17, 12, 3, 4, 1]

**left**

[17, 12]

**right**

[3, 4, 1]

Now Python executes:

```
Marge_s(left)
```

It temporarily leaves the parent function and enters another function call.

## **2. Second function call: Sorting&#x20;**`[17, 12]`

Python receives the `left` list as its argument.

```
Marge_s([17, 12])
```

Inside this second function call, it creates its own variables:

```
lis = [17, 12]left = [17]right = [12]
```

Notice that these `left` and `right` variables belong to the second function call, not the first one.

It sorts `[17]` and `[12]`, then merges them.

Result:

```
lis = [12, 17]
```

Now the second function call finishes.

## **3. What happens in the background?**

This is the most important part.

When Python enters a recursive function, it maintains a separate execution record (called a **stack frame**) for that function call.

Imagine this:

**Python's call stack after the left side finishes**

**Parent function**

Resumed next

`lis = [17, 12, 3, 4, 1]`

`left = [12, 17]`

`right = [3, 4, 1]`

Paused at the next statement: Marge_s(right)

**Child function**

`lis = [12, 17]`

`left = [17]`

`right = [12]`

Finished and returned its result.

The child function's local variables are separate from the parent's variables.

When the child finishes, Python resumes the parent function at the exact statement where it was paused.

## **4. Now Python executes&#x20;**`Marge_s(right)`

Remember, the parent function still has:

```
left = [12, 17]right = [3, 4, 1]
```

So when Python executes:

```
Marge_s(right)
```

It passes `[3, 4, 1]` to the next function call.

It does NOT pass `[12, 17]`.

Why?

Because `right` in the parent function was created earlier using:

```
right = lis[mid:]
```

Its value is `[3, 4, 1]`, and sorting the child function's lists does not change that parent variable.

**Now the right-side function starts**

# **[3, 4, 1]**

**New left**

[3]

**New right**

[4, 1]

It will now sort these two lists separately and merge them into `[1, 3, 4]`.

Finally, the parent function merges:

```
left = [12, 17]right = [1, 3, 4]
```

## **5. One final concept to remember**

You might be thinking:

"If `[12, 17]` is returned, why doesn't it replace the original `right`?"

Because the parent function has two different variables:

```
left = [17, 12]right = [3, 4, 1]
```

The recursive call sorts the list passed through `left`. It does not replace the parent's `right` variable.

**Also, an important correction:** The sorted `[12, 17]` is not merely copied into the parent's `left` variable by the return statement. Because lists are mutable and slicing created a separate list, the child merge modifies the same list object passed as `left`. The parent can then see that modified list.



Suppose the original function has:

```
lis = [20, 10, 5, 2]left = [20, 10]right = [5, 2]Marge_s(left)Marge_s(right)
```

After `Marge_s(left)` finishes, what will Python pass when it executes `Marge_s(right)`?

[5, 2]

[10, 20]

[2, 5, 10, 20]

Check answer










# **Part 6. Important corrections in your understanding**

There are two things I want you to remember about your code.

**1. Why does&#x20;**`Marge_s([17])`**&#x20;return&#x20;**`None`**, but sorting still works?**

Because you wrote:

```
if len(lis) > 1:    ...    return lis
```

When the list contains only one element, the `if` block is skipped, so the function implicitly returns `None`.

But you call:

```
Marge_s(left)
```

You are not assigning its return value to another variable. The original `left` list is passed to the function, and lists are mutable. The recursive function modifies that same list object when it merges.

**2. A small improvement**

Move `return lis` outside the `if` block:

```
def Marge_s(lis):    if len(lis) > 1:        # your complete merging logic    return lis
```

This way, even an empty list or a single-element list is returned correctly.

# **Part 7. Test your understanding**

Try these three questions without looking back at the explanation.

**Question 1. After Marge_s([17, 12]) finishes, where does Python execute next?**

It starts the original function from the beginning

It continues with Marge_s(right) in the original call

It terminates the entire program

**Question 2. When Python executes Marge_s([3, 4, 1]), what are its left and right lists?**

[3, 4] and [1]

[3] and [4, 1]

[3, 4, 1] and []

**Question 3. What happens when Marge_s([17]) is called in your current code?**

It enters the merging loops

It returns [17] explicitly

It skips the if block and implicitly returns None

Check my answers

My recommendation: You should now practise the same dry run with `[8, 5, 2, 9, 1, 6]`. This will help you understand Merge Sort even when the list has an even number of elements.