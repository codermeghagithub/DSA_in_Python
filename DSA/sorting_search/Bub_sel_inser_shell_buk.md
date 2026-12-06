

Let's calculate the **Time Complexity (TC) of Bubble Sort step by step**. I will explain it from the beginner level so you can calculate TC yourself in DAA examinations.

## **1. First, understand your code**

```
def Bubble_s(lis):    n = len(lis)    for i in range(n - 1):        for j in range(n - i - 1):            if lis[j] > lis[j + 1]:                lis[j], lis[j + 1] = lis[j + 1], lis[j]    return lis
```

There are two nested loops:

- Outer loop: Runs `n-1` times.
- Inner loop: Runs a different number of times in every outer iteration.

This is the most important thing to understand.

## **2. Calculate the number of iterations**

Look at the inner loop:

```
for j in range(n - i - 1):
```

Let's assume `n = 5`.

| Outer loop (i) | Inner loop iterations |
| -------------- | --------------------- |
| i = 0          | 5 - 0 - 1 = 4         |
| i = 1          | 5 - 1 - 1 = 3         |
| i = 2          | 5 - 2 - 1 = 2         |
| i = 3          | 5 - 3 - 1 = 1         |

Visualize the passes

Compare 5 and 2 → swap

Scan → left to right: positions 1–7Fixed suffix grows ← from the right edge

Pass 1Comparison 1 of 61 swap

2

5

7

1

6

3

4

1

2

3

4

5

6

7

Swap

Result: 2, 5; 5 moves one place right

Sorting step

ShufflePlayStepFinish pass

Give feedback

Notice the pattern:

- First pass: 4 comparisons
- Second pass: 3 comparisons
- Third pass: 2 comparisons
- Fourth pass: 1 comparison

## **3. Calculate total iterations**

Now add all the inner loop iterations:

\\[ T(n) = (n-1)+(n-2)+(n-3)+\cdots+1 \\]

We know the sum formula:

\\[ 1+2+3+\cdots+k = \frac{k(k+1)}{2} \\]

Here, \\(k=n-1\\).

Therefore:

\\[ T(n)=\frac{(n-1)n}{2} \\]

Expand:

\\[ T(n)=\frac{n^2-n}{2} \\]

Now separate the terms:

\\[ T(n)=\frac{n^2}{2}-\frac{n}{2} \\]

## **4. Find the Big-O complexity**

We got:

\\[ T(n)=\frac{n^2}{2}-\frac{n}{2} \\]

Rules of Big-O:

1. Ignore constants.
2. Ignore lower-order terms.
3. Keep the highest-order term.

Therefore:

\\[ \boxed{O(n^2)} \\]

Final Time Complexity: O(n²)

## **5. Calculate Best, Average and Worst cases**

Your current code does not have an optimization flag to stop when no swaps happen.

| Case    | Time Complexity | Reason                                          |
| ------- | --------------- | ----------------------------------------------- |
| Best    | O(n²)           | Even if already sorted, both loops run fully.   |
| Average | O(n²)           | All passes execute.                             |
| Worst   | O(n²)           | All passes execute; elements may need swapping. |

## **6. Space Complexity**

Your code sorts the original list itself.

It does not create another list of size `n`.

Therefore:

SC=O(1)

This is called constant auxiliary space.


**Remember this important DAA trick:** Whenever you see two nested loops, don't immediately write O(n²). First calculate how many times the inner loop runs. Then add the iterations and simplify the expression. This is how you learn to calculate TC for any algorithm.