

#### dry run Find Maximum and Minimum from List
```python
def find_max_min(l1):
    max_val = l1[0]
    min_val = l1[0]

    for i in range(1, len(l1)):

        if l1[i] > max_val:
            max_val = l1[i]

        if l1[i] < min_val:
            min_val = l1[i]

    print("Max element =", max_val)
    print("Min element =", min_val)

    return max_val, min_val


n = int(input("Enter size of list: "))
l1 = []

for i in range(n):
    val = int(input(f"Enter element {i + 1}: "))
    l1.append(val)

max_min = find_max_min(l1)
print("Max and Min elements are:", max_min)
```

## **2. Assume the following input**

```plaintext
Enter size of list: 5

Enter element 1: 10
Enter element 2: 5
Enter element 3: 25
Enter element 4: 3
Enter element 5: 18
```

Our list becomes:

```python
l1 = [10, 5, 25, 3, 18]
```

## **3. Dry run of the input section**

**Step 1:**

```python
n = int(input("Enter size of list: "))
```

User enters `5`.

So:

`n = 5`

**Step 2:**

```python
l1 = []
```

An empty list is created.

**Step 3:**

```python
for i in range(n):
```

Since `n = 5`, the loop runs 5 times.

| Iteration | i | val | l1 after append    |
| --------- | - | --- | ------------------ |
| 1         | 0 | 10  | [10]               |
| 2         | 1 | 5   | [10, 5]            |
| 3         | 2 | 25  | [10, 5, 25]        |
| 4         | 3 | 3   | [10, 5, 25, 3]     |
| 5         | 4 | 18  | [10, 5, 25, 3, 18] |

Now the list is ready.

## **4. Dry run of find_max_min(l1)**

Now this function is called:

```python
max_min = find_max_min(l1)
```

The list is passed to the function.

### **Step 1: Initialization**

```python
max_val = l1[0]
min_val = l1[0]
```

Remember, `l1[0] = 10`.

Therefore:

**max_val**

# **10**

**min_val**

# **10**

Both initially contain 10.

### **Step 2: Understand the for loop**

```python
for i in range(1, len(l1)):
```

Here:

- `len(l1) = 5`
- `range(1, 5)` means `1, 2, 3, 4`.

Why start from 1? Because index 0 is already considered during initialization.

### **Step 3: First iteration (i = 1)**

Current element:

```python
l1[1] = 5
```

First condition:

```python
if l1[i] > max_val:
```

Substitute values:

```python
if 5 > 10:
```

False. So `max_val` remains 10.

Second condition:

```python
if l1[i] < min_val:
```

Substitute values:

```python
if 5 < 10:
```

True!

Therefore:

```python
min_val = 5
```

Current values:

- `max_val = 10`
- `min_val = 5`

### **Step 4: Second iteration (i = 2)**

Current element:

```python
l1[2] = 25
```

First condition:

```python
if 25 > 10:
```

True!

Therefore:

```python
max_val = 25
```

Second condition:

```python
if 25 < 5:
```

False.

Current values:

- `max_val = 25`
- `min_val = 5`

### **Step 5: Third iteration (i = 3)**

Current element:

```python
l1[3] = 3
```

First condition:

```python
if 3 > 25:
```

False.

Second condition:

```python
if 3 < 5:
```

True!

Therefore:

```python
min_val = 3
```

Current values:

- `max_val = 25`
- `min_val = 3`

### **Step 6: Fourth iteration (i = 4)**

Current element:

```python
l1[4] = 18
```

First condition:

```python
if 18 > 25:
```

False.

Second condition:

```python
if 18 < 3:
```

False.

No changes!

Final values:

- `max_val = 25`
- `min_val = 3`

## **5. Complete iteration table**

This is the most important table for your exam.

| i       | l1[i] | l1[i] > max_val | l1[i] < min_val | max_val | min_val |
| ------- | ----- | --------------- | --------------- | ------- | ------- |
| Initial | 10    | -               | -               | 10      | 10      |
| 1       | 5     | False           | True            | 10      | 5       |
| 2       | 25    | True            | False           | 25      | 5       |
| 3       | 3     | False           | True            | 25      | 3       |
| 4       | 18    | False           | False           | 25      | 3       |

## **6. Return and final output**

After the loop finishes:

```python
return max_val, min_val
```

It returns:

```python
(25, 3)
```

This value is stored in:

```python
max_min = find_max_min(l1)
```

Finally:

```python
print("Max and Min elements are:", max_min)
```

Final output

```plaintext
Max element = 25
Min element = 3
























