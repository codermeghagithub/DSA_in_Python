### **PRINT FROM N TO 1 (recursion and BACKTRACK)

def Print_n_o(i,n):
  if(i>n):
    return 
  Print_n_o(i+1,n)
  print(i)
n=int(input("Enter a number :"))
Print_n_o(1,n)



Your code is **correct for printing from N to 1 using recursion and backtracking**, but your function name and initial call indicate `1 to N` rather than `N to 1`.

Let's understand it.

### **1. Your code**

```
def Print_O_n(i, n):    if i > n:        return    Print_O_n(i + 1, n)    print(i)n = int(input("Enter a number: "))Print_O_n(1, n)
```

### **2. Dry run (n = 4)**

**Phase 1: Going down (Recursive calls)**

| Step | Function call    | Condition     |
| ---- | ---------------- | ------------- |
| 1    | `Print_O_n(1,4)` | False         |
| 2    | `Print_O_n(2,4)` | False         |
| 3    | `Print_O_n(3,4)` | False         |
| 4    | `Print_O_n(4,4)` | False         |
| 5    | `Print_O_n(5,4)` | True → Return |

**Phase 2: Backtracking (Coming up)**

Because `print(i)` is written after the recursive call, printing happens while returning.

| Step | Returning call   | Output |
| ---- | ---------------- | ------ |
| 1    | `Print_O_n(4,4)` | 4      |
| 2    | `Print_O_n(3,4)` | 3      |
| 3    | `Print_O_n(2,4)` | 2      |
| 4    | `Print_O_n(1,4)` | 1      |

**Output:**

```
4
3
2
1
```

Your logic is correct!

### **3. Why is this called backtracking?**

Look at these two statements:

```
Print_O_n(i + 1, n)print(i)
```

- First, recursion goes deeper until the base case.
- Then, the function starts returning.
- During returning, `print(i)` executes.
- Therefore, numbers are printed in reverse order.

### **4. Difference: Recursion vs Backtracking**

To understand the difference, compare these two programs.

**A. Print 1 to N (Normal recursion)**

```
def Print(i, n):    if i > n:        return    print(i)    Print(i + 1, n)Print(1, 4)
```

Output: `1 2 3 4`

**B. Print N to 1 (Backtracking)**

```
def Print(i, n):    if i > n:        return    Print(i + 1, n)    print(i)Print(1, 4)
```

Output: `4 3 2 1`

### **5. Complexity of your program**

- **Time Complexity:** O(n)
- **Auxiliary Stack Space:** O(n)

**Important:** Your code prints N to 1, but it reaches the base case at `i = n + 1` and prints while returning.

This is a very good example to understand recursion and backtracking.