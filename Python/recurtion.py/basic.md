# **Basic Notes on Recursion in Python**
These notes are designed like high-quality classroom notes: starting from zero, explaining every important concept in simple language, and gradually moving towards understanding how recursion works internally in Python.

The main goal is not just to memorize recursive programs. It is to understand **how a recursive function executes, how Python remembers previous function calls, and how the function returns its answers.**

# **1. What is Recursion?**

**Definition:**

Recursion is a programming technique in which a function calls itself to solve a problem.

In simple words, when a function calls itself again and again with a smaller or simpler input until it reaches a stopping condition, it is called recursion.

**Real-life example:**

Imagine you are standing in front of a line of students and want to know how many students are standing behind you.

You ask the next student:

- How many students are standing behind you?
- That student asks the next student.
- The process continues until the last student is reached.
- The last student says, "Nobody is behind me."
- The answer travels back through all the students.

This is similar to recursion.

[How Does Recursion Work? Explained with Code Examples](https://images.openai.com/static-rsc-4/hTLG8TZ-AYiJW6U0EzFmn9nZGd_bjEtXzl1kLjpMKsus8qAoaHuLzqdbrWwaBpngRczsFVDc6X-jo6o-_f3VHfqARWA_9bto6qqEkBqkk1ZFiDY8REVkne0QpTkKu15i-EwHdOVyljeK7R4tO99HDY5xjDSds5c2yrAMMcIlJxw?purpose=inline)

[freecodecamp.org](https://www.freecodecamp.org/news/what-is-recursion/?utm_source=chatgpt.com)

**Python example:**

```
def hello():    print("Hello")    hello()hello()
```

Here, the `hello()` function calls itself.

However, this program has no stopping condition, so it continues calling itself until Python raises a `RecursionError`.

This brings us to two important concepts.

# **2. Two Essential Components of Recursion**

Every properly designed recursive function generally contains two important components.

## **A. Base Case**

**Definition:** A base case is the condition that stops the recursive function from calling itself further.

In simple words, it tells recursion when to stop.

Example:

```
if n == 0:    return
```

When `n` becomes 0, the function stops making recursive calls.

**Why is the base case important?**

- It prevents infinite recursion.
- It provides a stopping condition.
- It allows the function to start returning results.

## **B. Recursive Case**

**Definition:** A recursive case is the part of a function where the function calls itself with a smaller or modified input.

Example:

```
fun(n - 1)
```

Here, the function calls itself with `n - 1`.

**Why is the recursive case important?**

- It breaks a large problem into smaller problems.
- It moves the function towards the base case.
- It helps solve the original problem step by step.

**Structure of a recursive function**

**Base Case**

Condition that stops recursion.

**Recursive Case**

Function calls itself with a smaller problem.

**Base Case Reached**

Recursive calls stop and results return.

# **3. First Recursive Program in Python**

Let's understand recursion through a very simple example.

**Problem:** Print numbers from 1 to 5 using recursion.

```
def display(n):    if n == 0:        return    display(n - 1)    print(n)display(5)
```

**Output:**

```
1
2
3
4
5
```

Let's understand every line.

| Code             | Meaning                                                    |
| ---------------- | ---------------------------------------------------------- |
| `def display(n)` | Defines a recursive function.                              |
| `if n == 0`      | Checks the base case.                                      |
| `return`         | Stops the current function call.                           |
| `display(n-1)`   | Calls the same function with a smaller value.              |
| `print(n)`       | Prints the current value after the recursive call returns. |

Notice something important: `print(n)` is written after the recursive call.

Therefore, Python first completes the recursive calls and then starts printing the values while returning.

# **4. How Recursion Works Internally in Python**

This is the most important concept in recursion.

To understand recursion properly, you must understand the **Call Stack**.

## **What is a Call Stack?**

A call stack is a memory structure used by Python to manage function calls.

Whenever a function is called:

1. Python creates a new stack frame.
2. The frame stores the function's local variables and execution information.
3. The frame is pushed onto the call stack.
4. When the function finishes, its frame is removed from the stack.

The call stack follows the **LIFO (Last In, First Out)** principle.

It means the function called last will finish first.

Think of a stack of plates:

- You put the first plate down.
- You put the second plate on top.
- You put the third plate on top.
- To remove a plate, you must remove the top plate first.

Function calls work similarly.

[เจาะลึก Recursion (ฟังก์ชันเรียกตัวเอง): เวทมนตร์แห่งการแก้ปัญหาในระดับ Advanced Design | Wisit Knowledge Base](https://images.openai.com/static-rsc-4/ivfM8c-qJC_1dv_vWcB-fmH8sdH4Nye9J2tciNzJPDHI9W_qlrEKGDg2oX59hRF2aCQ4v3foURThbf7o1EpGrx1L6LysdQpPmWZFkxDmmI_xE10Im2JjvQCh6SAB5ujly_F749ansnDMbNuSFDwIu6FN6qPXPaLGATzQDXVYP7s?purpose=inline)

[wisit.github.io](https://wisit.github.io/wisit-docs/docs/01-programming/python-series/ep18-python-recursion-advanced-design/?utm_source=chatgpt.com)

## **5. Complete Dry Run of Recursion (Very Important)**

Let's dry-run the previous program:

```
def display(n):    if n == 0:        return    display(n - 1)    print(n)display(3)
```

**Output:**

```
1
2
3
```

We are using 3 instead of 5 to make the internal execution easier to understand.

### **Phase 1: Recursive calls (Going Down)**

Initially, Python executes:

```
display(3)
```

Now, let's see what happens internally.

| Step | Function call | Condition     | Next action        |
| ---- | ------------- | ------------- | ------------------ |
| 1    | `display(3)`  | 3 == 0? False | Calls `display(2)` |
| 2    | `display(2)`  | 2 == 0? False | Calls `display(1)` |
| 3    | `display(1)`  | 1 == 0? False | Calls `display(0)` |
| 4    | `display(0)`  | 0 == 0? True  | Returns            |

At this point, Python has reached the base case.

**Call stack before returning:**

TOP OF STACK

**display(0)  ← Base case**

**display(1)**

**display(2)**

**display(3)**

BOTTOM OF STACK

Important: `display(0)` returns immediately. It does not print anything.

### **Phase 2: Returning (Coming Back Up)**

Now Python starts completing the previous function calls.

Remember, `print(n)` is written after `display(n-1)`.

So, when the recursive call finishes, Python executes the print statement.

| Step | Returning function | What happens        | Output  |
| ---- | ------------------ | ------------------- | ------- |
| 1    | `display(0)`       | Base case returns   | Nothing |
| 2    | `display(1)`       | Executes `print(1)` | 1       |
| 3    | `display(2)`       | Executes `print(2)` | 2       |
| 4    | `display(3)`       | Executes `print(3)` | 3       |

**Returning order**

`display(0)` → Returns

`display(1)` → Prints 1

`display(2)` → Prints 2

`display(3)` → Prints 3

**Final output:**

```
1
2
3
```

### **Complete execution flow**

**Going down (function calls)**

# **3 → 2 → 1 → 0**

**Coming up (function returns)**

# **0 → 1 → 2 → 3**

Base case stops new calls; previous calls resume in reverse order.

**Remember this golden rule:**

- Code written before the recursive call executes while going down.
- Code written after the recursive call executes while coming back up.

# **6. Difference Between Code Before and After Recursive Call**

Consider these two programs.

**Program 1: Print before recursive call**

```
def display(n):    if n == 0:        return    print(n)    display(n - 1)display(3)
```

Output:

```
3
2
1
```

Why? Because the print statement executes before the next recursive call.

**Program 2: Print after recursive call**

```
def display(n):    if n == 0:        return    display(n - 1)    print(n)display(3)
```

Output:

```
1
2
3
```

Why? Because Python first reaches the base case, then executes the print statements while returning.

| Before recursive call     | After recursive call     |
| ------------------------- | ------------------------ |
| Executes while going down | Executes while coming up |
| Prints 3, 2, 1            | Prints 1, 2, 3           |
| Forward order             | Reverse order            |

# **7. Important Terminologies in Recursion**

| Term            | Meaning                                             |
| --------------- | --------------------------------------------------- |
| Recursion       | A function calling itself.                          |
| Base Case       | Condition that stops recursion.                     |
| Recursive Case  | Part where the function calls itself.               |
| Call Stack      | Memory structure that manages function calls.       |
| Stack Frame     | Information stored for an individual function call. |
| Push            | Adding a new function call to the stack.            |
| Pop             | Removing a completed function call from the stack.  |
| Unwinding       | Returning from recursive calls.                     |
| Recursion Depth | Number of active recursive calls.                   |
| Recursion Error | Error caused when the recursion limit is exceeded.  |

# **8. Types of Recursion**

Recursion can be classified into different types depending on how a function calls itself.

## **8.1 Direct Recursion**

When a function directly calls itself, it is called direct recursion.

Example:

```
def fun(n):    if n == 0:        return    print(n)    fun(n - 1)fun(3)
```

Here, `fun()` directly calls itself.

## **8.2 Indirect Recursion**

When one function calls another function, and that function eventually calls the first function again, it is called indirect recursion.

Example:

```
def fun1(n):    if n <= 0:        return    print(n)    fun2(n - 1)def fun2(n):    if n <= 0:        return    print(n)    fun1(n - 1)fun1(3)
```

Here:

- `fun1()` calls `fun2()`.
- `fun2()` calls `fun1()`.
- Both functions call each other indirectly.

## **8.3 Tail Recursion**

When the recursive function call is the last operation performed by the function, it is called tail recursion.

Example:

```
def display(n):    if n == 0:        return    print(n)    display(n - 1)
```

Here, no operation remains after the recursive call.

**Important:** Python does not perform tail-call optimization. Therefore, tail recursion does not automatically save stack memory in Python.

## **8.4 Non-Tail Recursion**

When some operation remains after the recursive function call, it is called non-tail recursion.

Example:

```
def display(n):    if n == 0:        return    display(n - 1)    print(n)
```

Here, `print(n)` executes after the recursive call returns.

# **9. Recursion vs Iteration**

Iteration means repeating a block of code using loops such as `for` and `while`.

Recursion means repeating a task through function calls.

| Recursion                                    | Iteration                                                     |
| -------------------------------------------- | ------------------------------------------------------------- |
| Uses function calls                          | Uses loops                                                    |
| Requires call stack frames                   | Does not create a new function frame for every loop iteration |
| Usually requires more memory                 | Usually requires less memory                                  |
| Can make code shorter for recursive problems | Can be simpler for repetitive tasks                           |
| Must have a proper stopping condition        | Must have a proper loop termination condition                 |
| May cause `RecursionError`                   | Does not have a recursion-depth limit                         |

**Example: Print 1 to 5 using iteration**

```
for i in range(1, 6):    print(i)
```

**Example: Print 1 to 5 using recursion**

```
def display(n):    if n == 6:        return    print(n)    display(n + 1)display(1)
```

Both programs produce the same output.

# **10. Advantages and Disadvantages of Recursion**

**Advantages:**

1. Reduces code complexity for problems that naturally have smaller subproblems.
2. Makes code easier to understand for problems involving trees and graphs.
3. Useful in divide-and-conquer algorithms.
4. Helps solve problems such as factorial, Fibonacci and tree traversal.
5. Can make some algorithms shorter and cleaner.

**Disadvantages:**

1. Uses additional memory for function calls.
2. Can be slower than iteration because of function-call overhead.
3. May cause `RecursionError` if recursion depth becomes too large.
4. Debugging can be difficult for beginners.
5. Incorrect base cases can cause infinite recursion.

# **11. Applications of Recursion**

Recursion is widely used in computer science and DSA.

| Application      | Use                                           |
| ---------------- | --------------------------------------------- |
| Factorial        | Calculating the factorial of a number.        |
| Fibonacci Series | Generating Fibonacci numbers.                 |
| Binary Search    | Searching in a sorted array.                  |
| Merge Sort       | Dividing an array and sorting it.             |
| Quick Sort       | Sorting using a pivot element.                |
| Tree Traversal   | Visiting tree nodes.                          |
| Tower of Hanoi   | Solving a disk-moving puzzle.                 |
| Backtracking     | Solving problems such as N-Queens and Sudoku. |
| Graph Algorithms | DFS traversal.                                |

# **12. Important Python Recursive Programs**

These are some of the most important programs to practise after understanding the concepts.

## **A. Factorial Using Recursion**

**Definition:** Factorial is the product of all positive integers from 1 to a given number.

For example:

\\[ 5! = 5 \times 4 \times 3 \times 2 \times 1 = 120 \\]

Mathematical formula:

\\[ n! = n \times (n-1)! \\]

Base case:

\\[ 0! = 1 \\]

Python code:

```
def factorial(n):    if n == 0 or n == 1:        return 1    return n * factorial(n - 1)print(factorial(5))
```

Output:

```
120
```

## **B. Sum of Natural Numbers**

**Problem:** Find the sum of numbers from 1 to n.

Formula:

\\[ sum(n)=n+sum(n-1) \\]

Python code:

```
def total(n):    if n == 0:        return 0    return n + total(n - 1)print(total(5))
```

Output:

```
15
```

## **C. Fibonacci Series**

**Definition:** Fibonacci is a series in which each number is the sum of the previous two numbers.

Series:

```
0 1 1 2 3 5 8 13 21
```

Python code:

```
def fib(n):    if n <= 1:        return n    return fib(n - 1) + fib(n - 2)for i in range(7):    print(fib(i), end=" ")
```

Output:

```
0 1 1 2 3 5 8
```

## **D. Power of a Number**

**Problem:** Calculate the value of a number raised to a power.

\\[ a^n = a \times a^{n-1} \\]

Python code:

```
def power(a, n):    if n == 0:        return 1    return a * power(a, n - 1)print(power(2, 3))
```

Output:

```
8
```

## **E. Sum of Digits**

**Problem:** Find the sum of all digits of a number.

Example:

\\[ 1234 = 1+2+3+4=10 \\]

Python code:

```
def sum_digit(n):    if n == 0:        return 0    return (n % 10) + sum_digit(n // 10)print(sum_digit(1234))
```

Output:

```
10
```

# **13. Time and Space Complexity of Recursion**

Time complexity tells us how the execution time increases as the input size increases.

Space complexity tells us how much additional memory an algorithm uses.

For recursion, we must consider the function calls stored in the call stack.

| Program                     | Time Complexity | Auxiliary Space |
| --------------------------- | --------------- | --------------- |
| Print 1 to n                | O(n)            | O(n)            |
| Factorial                   | O(n)            | O(n)            |
| Sum of n numbers            | O(n)            | O(n)            |
| Fibonacci (basic recursive) | O(2ⁿ)           | O(n)            |
| Recursive power (basic)     | O(n)            | O(n)            |

**Why does factorial have O(n) space complexity?**

For `factorial(5)`, Python creates these active function calls:

```
factorial(5)
factorial(4)
factorial(3)
factorial(2)
factorial(1)
```

There are five active calls at the deepest point.

Therefore, the auxiliary stack space is O(n).

# **14. Recursion Limit in Python**

Python has a limit on how deeply function calls can be nested.

When the recursion depth exceeds the permitted limit, Python raises:

```
RecursionError: maximum recursion depth exceeded
```

You can check the recursion limit using:

```
import sysprint(sys.getrecursionlimit())
```

You can change it using:

```
import syssys.setrecursionlimit(2000)
```

**Important:** Increasing the recursion limit does not make recursion more efficient. Setting it too high can risk a program crash due to stack or memory exhaustion.

# **15. Common Mistakes Beginners Make**

| Mistake                                 | Why is it wrong?                                                       |
| --------------------------------------- | ---------------------------------------------------------------------- |
| Forgetting the base case                | Function keeps calling itself.                                         |
| Incorrect base condition                | Function may stop too early or too late.                               |
| Not changing the argument               | Function may never reach the base case.                                |
| Confusing print and return              | Printing displays a value; returning sends a value back to the caller. |
| Not understanding call stack            | Makes internal execution confusing.                                    |
| Forgetting what happens after recursion | Operations after the recursive call still need to execute.             |

**Very important difference:&#x20;**`print`**&#x20;vs&#x20;**`return`

```
def fun():    print(10)
```

This displays 10 but does not return 10.

```
def fun():    return 10
```

This returns the value 10 to the caller.

In recursive mathematical problems such as factorial and sum, `return` is essential because each call must pass its result back to the previous call.

# **16. Practice Questions (Test Your Understanding)**

Try these questions without looking at the answers first.

**Recursion knowledge test**

0/6 answered

**Q1. What is recursion?**

A function calling itself

A function calling another program

A type of loop only

A data structure

**Q2. What is the purpose of a base case?**

To repeat the function

To stop recursive calls

To increase memory

To print the output

**Q3. What is the output of this code: fun(3), where the function prints n and then calls fun(n-1), stopping at 0?**

1 2 3

3 2 1

0 1 2 3

3 3 3

**Q4. Which principle does the call stack follow?**

FIFO

LIFO

Random order

Ascending order

**Q5. What happens when a recursive call is placed before print(n)?**

Print happens while going down

Print happens while returning

The program always stops

No output is produced

**Q6. What is the time complexity of recursive factorial?**

O(1)

O(log n)

O(n)

O(n²)

Submit answers

# **17. How to Approach Any Recursion Problem**

Whenever you receive a recursion question in DSA, follow these five steps:

1. **Understand the problem:** What do you need to calculate or print?
2. **Identify the base case:** At what point should the function stop?
3. **Identify the recursive case:** How can you reduce the problem?
4. **Write the recursive function:** Make sure each call moves towards the base case.
5. **Dry-run the code:** Track the function calls, base case, returning values and output.

For example, if the question asks you to calculate the sum of 5 numbers:

- Problem: Calculate `1 + 2 + 3 + 4 + 5`.
- Base case: `n == 0`.
- Recursive case: `n + total(n-1)`.
- Function: `total(n)`.
- Dry-run: Follow the calls from 5 down to 0, then calculate the result while returning.

# **18. Final Revision Sheet**

These are the points you should remember before an examination or placement interview.

| Concept            | Remember                             |
| ------------------ | ------------------------------------ |
| Recursion          | Function calling itself              |
| Base Case          | Stopping condition                   |
| Recursive Case     | Function calling itself              |
| Call Stack         | Manages function calls               |
| Stack Principle    | LIFO                                 |
| Push               | New function call                    |
| Pop                | Completed function call              |
| Unwinding          | Returning from recursive calls       |
| Direct Recursion   | Function calls itself                |
| Indirect Recursion | Functions call each other            |
| Tail Recursion     | Recursive call is the last operation |
| Non-Tail Recursion | Work remains after recursive call    |
| Recursion Error    | Recursion limit exceeded             |

## **My recommended learning order**

Do not jump directly into difficult recursion problems. Learn in this order:

1. **Level 1 – Basic understanding**

   What is recursion, base case and recursive case.
2. **Level 2 – Internal execution**

   Call stack, stack frames, going down and coming up.
3. **Level 3 – Basic programs**

   Print 1 to n, print n to 1, sum of numbers, factorial.
4. **Level 4 – Intermediate programs**

   Sum of digits, reverse a number, palindrome, power.
5. **Level 5 – Advanced recursion**

   Fibonacci, binary search, recursive sorting and backtracking.

**One final piece of advice:** Spend more time on dry-running recursive programs than memorizing their code. If you can independently explain the call stack and returning process for `display(3)` and `factorial(4)`, you have understood the foundation of recursion.

Your next best step is to practise 10 beginner recursion problems with complete call-stack dry runs before moving to advanced DSA.





# **What is Stack Space in Recursion?**

**Definition:** Stack space is the amount of memory used by function calls stored in the call stack during program execution.

In simple words, whenever a recursive function calls itself, Python creates a new stack frame to remember that particular function call. These frames require memory. This memory is called **stack space**.

Let's understand it with an example.

## **1. Example: Factorial Using Recursion**

```
def factorial(n):    if n == 0:        return 1    return n * factorial(n - 1)print(factorial(4))
```

**Output:**

```
24
```

## **2. How Python uses stack space internally**

When we call `factorial(4)`, Python creates new function calls.

**Phase 1: Function calls (Going Down)**

| Step | Function call  | What happens?        |
| ---- | -------------- | -------------------- |
| 1    | `factorial(4)` | Calls `factorial(3)` |
| 2    | `factorial(3)` | Calls `factorial(2)` |
| 3    | `factorial(2)` | Calls `factorial(1)` |
| 4    | `factorial(1)` | Calls `factorial(0)` |
| 5    | `factorial(0)` | Base case reached    |

At this point, all five function calls are active.

**Call Stack:**

**TOP OF STACK**

**factorial(0)  ← Base case**

**factorial(1)  ← Waiting**

**factorial(2)  ← Waiting**

**factorial(3)  ← Waiting**

**factorial(4)  ← Waiting**

BOTTOM OF STACK

Why are the previous calls waiting?

Because Python must remember the pending multiplication:

- `factorial(4)` is waiting to calculate `4 * factorial(3)`.
- `factorial(3)` is waiting to calculate `3 * factorial(2)`.
- `factorial(2)` is waiting to calculate `2 * factorial(1)`.
- `factorial(1)` is waiting to calculate `1 * factorial(0)`.

## **3. Phase 2: Returning (Coming Up)**

Now the base case returns 1.

| Function call  | Calculation | Result |
| -------------- | ----------- | ------ |
| `factorial(0)` | Returns 1   | 1      |
| `factorial(1)` | 1 × 1       | 1      |
| `factorial(2)` | 2 × 1       | 2      |
| `factorial(3)` | 3 × 2       | 6      |
| `factorial(4)` | 4 × 6       | 24     |

As each function finishes, its stack frame is removed (popped) from the call stack.

**Stack space is released**

Maximum active calls

# **5**

# **5 → 4 → 3 → 2 → 1 → 0**

Active function calls decrease as recursive calls return.

## **4. How to calculate Stack Space Complexity?**

For the factorial example:

```
factorial(4)factorial(3)factorial(2)factorial(1)factorial(0)
```

There are 5 active function calls at maximum.

For an input of `n`, the maximum number of active calls is `n + 1` (including the base case).

Therefore:

\\[ S(n)=O(n) \\]

Final Space Complexity: O(n)

## **5. Important Difference: Time vs Stack Space**

| Time Complexity                             | Stack Space Complexity                          |
| ------------------------------------------- | ----------------------------------------------- |
| Measures how much time the algorithm takes. | Measures memory used by active recursive calls. |
| Factorial makes n + 1 calls.                | Factorial stores n + 1 active calls at maximum. |
| O(n)                                        | O(n)                                            |

**Remember this for DSA exams and interviews:**

- Every recursive call creates a new stack frame.
- Each stack frame stores information about that function call.
- The maximum number of simultaneously active calls determines recursive stack space.
- When a function returns, its stack frame is removed.
- Factorial recursion has O(n) auxiliary stack space.

