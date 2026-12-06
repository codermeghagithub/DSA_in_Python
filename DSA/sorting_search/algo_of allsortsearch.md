## algo of marge 
---

# Algorithm for Merge Sort Program

## Algorithm 1: Create List (`create_lis()`)

**Step 1:** Start

**Step 2:** Create an empty list `lis = []`

**Step 3:** Take input `n` (size of array) from the user

**Step 4:** Check whether `n` is a digit or not

* If not digit → ask again until valid input is given

**Step 5:** Convert `n` into integer using `int(n)`

**Step 6:** Repeat loop from `i = 0` to `n-1`

Inside loop:

* Take input `ele` (element of list)
* Check whether `ele` is a digit or not

  * If not digit → ask again until valid input is given
* Convert `ele` into integer
* Append element into list using `lis.append(ele)`

**Step 7:** Return the list `lis`

**Step 8:** End

---

# Algorithm 2: Merge Sort (`Marge_s(lis)`)

**Step 1:** Start

**Step 2:** Check if length of list is greater than 1

* If list has only 1 element → return list (already sorted)

**Step 3:** Find middle index
[
mid = len(lis) // 2
]

**Step 4:** Divide list into two parts

* `left = lis[:mid]`
* `right = lis[mid:]`

**Step 5:** Recursively call merge sort for left half

* `Marge_s(left)`

**Step 6:** Recursively call merge sort for right half

* `Marge_s(right)`

**Step 7:** Initialize three variables

* `i = 0` → left list index
* `j = 0` → right list index
* `k = 0` → main list index

**Step 8:** Compare elements of left and right lists

While both lists have elements:

* If `left[i] < right[j]`

  * Put `left[i]` into `lis[k]`
  * Increase `i`
* Else

  * Put `right[j]` into `lis[k]`
  * Increase `j`
* Increase `k`

**Step 9:** If elements remain in left list

* Copy remaining elements into main list

**Step 10:** If elements remain in right list

* Copy remaining elements into main list

**Step 11:** Return sorted list

**Step 12:** End

---

# Main Program Algorithm

**Step 1:** Call `create_lis()` to create list

**Step 2:** Store result in variable `res`

**Step 3:** Call `Marge_s(res)` to sort list

**Step 4:** Store sorted list in `sort_lis`

**Step 5:** Print sorted list

**Step 6:** End

---

### Short Exam Version (if asked in exam)

1. Take size of array from user.
2. Input array elements.
3. Divide array into two halves.
4. Recursively divide until one element remains.
5. Compare elements of left and right subarrays.
6. Merge elements in sorted order.
7. Repeat until whole array becomes sorted.
8. Print sorted array.
---




## **Algorithm: Selection Sort with Already Sorted Array Check**

**Step 1: START**

**Step 2: Create List**

1. Initialize an empty list `lis`.
2. Input the size `n` of the list.
3. Check whether `n` contains only digits. If not, ask again.
4. Convert `n` into an integer.
5. Repeat `n` times:
   - Input an element.
   - Check whether the element contains only digits. If not, ask again.
   - Convert the element into an integer.
   - Append the element to the list.
6. Return the list.

**Step 3: Check Whether the Array Is Already Sorted**

1. Start a loop from `i = 0` to `len(arr) - 2`.
2. Compare `arr[i]` with `arr[i+1]`.
3. If `arr[i] > arr[i+1]`, return `False`.
4. If all adjacent elements are checked without finding an unsorted pair, return `True`.

**Step 4: Selection Sort**

1. Find the length of the list and store it in `n`.
2. Repeat the outer loop from `i = 0` to `n-1`.
3. Assume the current index `i` contains the minimum element: `min_ele = i`.
4. Start the inner loop from `j = i+1` to `n-1`.
5. Compare `lis[j]` with `lis[min_ele]`.
6. If `lis[j]` is smaller than `lis[min_ele]`, update `min_ele = j`.
7. After completing the inner loop, swap `lis[i]` with `lis[min_ele]`.
8. Repeat until the outer loop finishes.
9. Return the sorted list.

**Step 5: Main Function**

1. Call `main()` to create the list and store it in `r`.
2. Call `is_sorted(r)` to check whether the list is already sorted.
3. If the result is `True`, display "Array is already sorted".
4. Call `selection(r)` to sort the list.
5. Display the sorted list.

**Step 6: STOP**

## **Time and Space Complexity**

| Case            | Time Complexity |
| --------------- | --------------- |
| Best case       | O(n²)           |
| Average case    | O(n²)           |
| Worst case      | O(n²)           |
| Auxiliary space | O(1)            |





### **Heap Sort** code in a standard exam-friendly format.

---

# Algorithm 1: Create List (`create_lis()`)

**Step 1:** Start

**Step 2:** Create an empty list

```text
lis = [ ]
```

**Step 3:** Input size of list `n`

**Step 4:** Check whether `n` is an integer

* If not integer → ask again until valid input is given

**Step 5:** Convert `n` into integer

**Step 6:** Repeat from `i = 0` to `n-1`

Inside loop:

* Input element `ele`
* Check whether `ele` is integer

  * If not → ask again
* Convert element to integer
* Append element into list

**Step 7:** Return the list

**Step 8:** End

---

# Algorithm 2: Heapify Function (`heapify(arr, n, i)`)

Purpose: Convert a subtree into a **Max Heap**.

(Max Heap means parent node is greater than children)

**Step 1:** Start

**Step 2:** Assume current index is largest

```text
largest = i
```

**Step 3:** Find left child index

```text
left = 2*i + 1
```

**Step 4:** Find right child index

```text
right = 2*i + 2
```

**Step 5:** Check left child

* If `left < n` and `arr[left] > arr[largest]`
* Set `largest = left`

**Step 6:** Check right child

* If `right < n` and `arr[right] > arr[largest]`
* Set `largest = right`

**Step 7:** If largest is not current index

* Swap current element with largest element

```text
arr[i] ↔ arr[largest]
```

**Step 8:** Call `heapify()` again for affected subtree

```text
heapify(arr, n, largest)
```

**Step 9:** End

---

# Algorithm 3: Heap Sort (`heap_sort(arr)`)

Step 1: Start

Step 2: Find size of array

n = len(arr)

Phase 1: Build Max Heap

Step 3: Start loop from last parent node to root

for i = n//2 -1 to 0

Step 4: Call heapify for each node

heapify(arr, n, i)

Now array becomes a Max Heap.

Phase 2: Sort Array

Step 5: Start loop from last index to index 1

for i = n-1 to 1

Step 6: Swap first element (largest) with last element

arr[0] ↔ arr[i]

Step 7: Reduce heap size by ignoring last sorted element

Step 8: Call heapify again on root

heapify(arr, i, 0)

Step 9: Repeat until all elements are sorted

Step 10: Return sorted array

Step 11: End
# Main Program Algorithm

**Step 1:** Call `create_lis()` to create array

**Step 2:** Store returned list in `arr`

**Step 3:** Call `heap_sort(arr)`

**Step 4:** Store sorted array in `sorted_arr`

**Step 5:** Print sorted array

**Step 6:** End

---

# Short Exam Version

1. Input size of array.
2. Input array elements.
3. Build a Max Heap from array.
4. Swap root (largest element) with last element.
5. Reduce heap size.
6. Apply heapify on root.
7. Repeat until all elements are sorted.
8. Print sorted array.

---

# Formula used in Heap Sort

For index `i`:

**Left child**

[
left = 2i + 1
]

**Right child**

[
right = 2i + 2
]

**Parent**

[
parent = \frac{i-1}{2}
]

---

# Time Complexity

| Case    | Complexity |
| ------- | ---------- |
| Best    | O(n log n) |
| Average | O(n log n) |
| Worst   | O(n log n) |

---

### Simple idea to remember

Heap Sort has **2 phases**:

**1. Build Max Heap** → largest element goes to root
**2. Extract largest repeatedly** → place at end and sort array

Example:

```text
[4,10,3,5,1]

Build Heap → [10,5,3,4,1]

Swap 10 and 1 → [1,5,3,4,10]

Heapify → [5,4,3,1,10]

Continue …

Final → [1,3,4,5,10]
```

So remember:

**Heap Sort = Build Heap + Swap + Heapify + Repeat** ✅




---
## **Algorithm: Quick Sort with Sorted Array Checking**

## **Algorithm: Quick Sort with Already Sorted Array Check**

**Step 1: START**

**Step 2: Create List**

1. Initialize an empty list `lis`.
2. Input the size `n` of the list.
3. Check whether `n` contains only digits. If not, ask again.
4. Convert `n` into an integer.
5. Repeat `n` times:
   - Input an element.
   - Check whether it contains only digits. If not, ask again.
   - Convert it into an integer and append it to `lis`.
6. Return the list.

**Step 3: Check Whether the Array Is Sorted**

1. Start a loop from `i = 0` to `len(arr) - 2`.
2. Compare `arr[i]` with `arr[i+1]`.
3. If `arr[i] > arr[i+1]`, return `False`.
4. If all adjacent elements are checked without finding an unsorted pair, return `True`.

**Step 4: Partition Function**

1. Select the first element as the pivot: `pivot = arr[low]`.
2. Initialize two pointers:
   - `i = low + 1`
   - `j = high`
3. Repeat the following steps:
   - Move `i` towards the right while `i <= high` and `arr[i] <= pivot`.
   - Move `j` towards the left while `j > low` and `arr[j] > pivot`.
   - If `i < j`, swap `arr[i]` and `arr[j]`.
   - Otherwise, break the loop.
4. Swap `arr[low]` with `arr[j]` to place the pivot in its correct position.
5. Return `j` as the pivot's final index.

**Step 5: Quick Sort Function**

1. Check whether `low < high`.
2. If true:
   - Call the partition function and store its returned index in `pi`.
   - Recursively sort the left subarray by calling `quick_sort(arr, low, pi-1)`.
   - Recursively sort the right subarray by calling `quick_sort(arr, pi+1, high)`.
3. If `low >= high`, stop the recursion.

**Step 6: Main Function**

1. Call `create_lis()` to create the array.
2. Call `is_sorted(arr)` to check whether the array is already sorted.
3. If the result is `True`, display the message "Array is already sorted" along with the array.
4. Otherwise:
   - Call `quick_sort(arr, 0, len(arr)-1)`.
   - Display the sorted array.

**Step 7: STOP**

## **Time and Space Complexity**

| Case            | Time Complexity              |
| --------------- | ---------------------------- |
| Best case       | O(n log n)                   |
| Average case    | O(n log n)                   |
| Worst case      | O(n²)                        |
| Auxiliary space | O(log n) average, O(n) worst |


**Note for your DAA exam:** The O(n) complexity for an already sorted array applies because your program checks the array before calling Quick Sort. Without this checking, your first-pivot Quick Sort takes O(n²) on an already sorted array.

---

Simple formula to remember:

**Pick Pivot → Rearrange → Divide → Recursively Sort** ✅








Here is a **simple, standard, not-too-long** algorithm for your **Insertion Sort** code (good for exam writing).

# Algorithm 1: Create List (`create_lis()`)

**Step 1:** Start

**Step 2:** Create an empty list

```text
lis = [ ]
```

**Step 3:** Input size of list `n`

**Step 4:** Check whether `n` is an integer

* If not, ask again

**Step 5:** Convert `n` into integer

**Step 6:** Repeat from `i = 0` to `n-1`

* Input element
* Check if element is integer
* If not, ask again
* Convert element to integer
* Add element to list

**Step 7:** Return list

**Step 8:** End

---

# Algorithm 2: Insertion Sort (`Insertion_s(lis)`)

**Step 1:** Start

**Step 2:** Find size of list

```text
n = len(lis)
```

**Step 3:** Start loop from second element to last

```text
for i = 1 to n-1
```

**Step 4:** Store current element as key

```text
key = lis[i]
```

**Step 5:** Compare key with previous elements

```text
j = i-1
```

**Step 6:** While previous element is greater than key

* Shift element one position to the right

```text
lis[j+1] = lis[j]
j = j-1
```

**Step 7:** Insert key in correct position

```text
lis[j+1] = key
```

**Step 8:** Repeat until all elements are sorted

**Step 9:** Return sorted list

**Step 10:** End

---

# Main Program Algorithm

**Step 1:** Create list using `create_lis()`

**Step 2:** Store list in `res`

**Step 3:** Call insertion sort

```text
sort_lis = Insertion_s(res)
```

**Step 4:** Print sorted list

**Step 5:** End

---

### Easy way to remember

**Insertion Sort = Pick element → Compare with left side → Shift bigger elements → Insert at correct position**

Example:

```text
[5,3,4]

Take 3 → shift 5 → [3,5,4]

Take 4 → shift 5 → [3,4,5]
```

**Final = [3,4,5]** ✅


----------------------------------------------------------------------------------------------



 algorithm for your **Selection Sort** code.

# Algorithm 1: Create List (`main()`)

**Step 1:** Start

**Step 2:** Create an empty list

```text
lis = [ ]
```

**Step 3:** Input size of list `n`

**Step 4:** Check whether `n` is an integer

* If not, ask again

**Step 5:** Convert `n` into integer

**Step 6:** Repeat from `i = 0` to `n-1`

* Input element
* Check if element is integer
* If not, ask again
* Convert element to integer
* Add element to list

**Step 7:** Return list

**Step 8:** End

---

# Algorithm 2: Selection Sort (`selection(lis)`)

**Step 1:** Start

**Step 2:** Find size of list

```text
n = len(lis)
```

**Step 3:** Start loop from first element to last

```text
for i = 0 to n-1
```

**Step 4:** Assume current index has minimum element

```text
min_ele = i
```

**Step 5:** Compare with remaining elements

```text
for j = i+1 to n-1
```

* If a smaller element is found
* Update minimum index

```text
if lis[j] < lis[min_ele]
    min_ele = j
```

**Step 6:** Swap current element with minimum element

```text
temp = lis[i]
lis[i] = lis[min_ele]
lis[min_ele] = temp
```

**Step 7:** Repeat until all elements are sorted

**Step 8:** Return sorted list

**Step 9:** End

---

# Main Program Algorithm

**Step 1:** Create list using `main()`

**Step 2:** Store list in `r`

**Step 3:** Call selection sort

```text
res = selection(r)
```

**Step 4:** Print sorted list

**Step 5:** End

---

### Easy way to remember

**Selection Sort = Find smallest element → Swap with first position → Repeat**

Example:

```text
[4,2,5,1]

Find smallest → 1 → Swap → [1,2,5,4]

Find smallest in remaining → 2 → No swap

Find smallest → 4 → Swap → [1,2,4,5]
```

**Final = [1,2,4,5]** ✅

**Formula:**
**Select Minimum → Swap → Move Forward → Repeat**







----------------------------------------------------------
Here is an **easy to remember + exam-friendly** algorithm for your **Bubble Sort** code.

# Algorithm 1: Create List (`create_lis()`)

**Step 1:** Start

**Step 2:** Create an empty list

```text id="h5zkrx"
lis = [ ]
```

**Step 3:** Input size of list `n`

**Step 4:** Check whether `n` is an integer

* If not, ask again

**Step 5:** Convert `n` into integer

**Step 6:** Repeat from `i = 0` to `n-1`

* Input element
* Check if element is integer
* If not, ask again
* Convert element to integer
* Add element to list

**Step 7:** Return list

**Step 8:** End

---

# Algorithm 2: Bubble Sort (`Bubble_s(lis)`)

**Step 1:** Start

**Step 2:** Find size of list

```text id="3o0v67"
n = len(lis)
```

**Step 3:** Run outer loop from first pass to last pass

```text id="yjvccz"
for i = 0 to n-2
```

**Step 4:** Run inner loop for comparing adjacent elements

```text id="z2z0z4"
for j = 0 to n-i-2
```

**Step 5:** Compare two adjacent elements

```text id="k83b1t"
if lis[j] > lis[j+1]
```

**Step 6:** If left element is bigger, swap them

```text id="sc8d1v"
temp = lis[j]
lis[j] = lis[j+1]
lis[j+1] = temp
```

**Step 7:** Repeat until all passes are completed

**Step 8:** Return sorted list

**Step 9:** End

---

# Main Program Algorithm

**Step 1:** Create list using `create_lis()`

**Step 2:** Store list in `res`

**Step 3:** Call bubble sort

```text id="qqlhy5"
sort_lis = Bubble_s(res)
```

**Step 4:** Print sorted list

**Step 5:** End

---

### Easy way to remember

**Bubble Sort = Compare → Swap → Largest goes to end → Repeat**

Example:

```text id="3h2e7m"
[5,3,4]

Compare 5 and 3 → Swap → [3,5,4]

Compare 5 and 4 → Swap → [3,4,5]
```

Final:

```text id="2qgaj1"
[3,4,5]
```

### Shortcut Formula

**Compare Adjacent Elements → Swap if needed → Repeat until sorted** ✅

(Think: **Big element “bubbles up” to the end each round.)
