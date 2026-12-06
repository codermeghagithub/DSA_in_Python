# Algorithm for Stack using Array

### Definition

**Stack** is a linear data structure that follows **LIFO (Last In First Out)** principle.
Main operations are **Push, Pop, Peek, Display**.

---

# 1. Initialize Stack

```text
STACK(size)

1. Input size
2. Create array stack[size]
3. Set top = -1
```

* `top = -1` means stack is empty.

---

# 2. Push Operation

**Purpose:** Insert element into stack.

```text
PUSH(data)

1. If top == size - 1
      Print "Overflow"

2. Else
      top = top + 1
      stack[top] = data
      Print "Inserted"
```

Example:

```text
Size = 3

Push 10
Push 20

Stack = [10,20]
top = 1
```

---

# 3. Pop Operation

**Purpose:** Remove top element.

```text
POP()

1. If top == -1
      Print "Underflow"

2. Else
      rem = stack[top]
      stack[top] = NULL
      top = top - 1
      Print removed element
```

Example:

```text
Stack = [10,20,30]

Pop

Stack = [10,20]
top = 1
```

---

# 4. Peek Operation

**Purpose:** Show top element without deleting.

```text
PEEK()

1. If top == -1
      Print "Underflow"

2. Else
      Print stack[top]
```

Example:

```text
Stack = [10,20,30]

Output = 30
```

---

# 5. Display Operation

**Purpose:** Display all stack elements.

```text
DISPLAY()

1. If top == -1
      Print "Underflow"

2. Else
      Print "Elements are"

3. For i = top to 0
      Print stack[i]
```

Example:

```text
Stack = [10,20,30]

Output:
30
20
10
```

---

# 6. Main Program Algorithm

```text
MAIN()

1. Input size
2. Create stack object

3. Repeat until user exits

      Print menu
      1. Push
      2. Pop
      3. Peek
      4. Display
      5. Exit

4. Input choice

5. If choice = 1
        Input data
        Call PUSH(data)

6. Else if choice = 2
        Call POP()

7. Else if choice = 3
        Call PEEK()

8. Else if choice = 4
        Call DISPLAY()

9. Else if choice = 5
        Exit program

10. Else
        Print Invalid choice
```

---

### Small exam note (write at top)

**“Stack is an Abstract Data Type (ADT) which follows LIFO order. It can be implemented using Array or Linked List.”**

---

**One small thing in your code:** your menu has a mistake:

You wrote:

```python
3. Display
4. Exit
```

but in conditions:

```python
elif ch == 3:
    s1.peek()      # this is Peek, not Display

elif ch == 4:
    s1.display()   # this is Display, not Exit

elif ch == 5:
    break
```





# Algorithm for Stack Operations using Linked List

### Step 1: Create Node

```text
Node(data)

1. Create a node
2. Store data in node
3. Set next = NULL
```

---

### Step 2: Initialize Stack

```text
STACK()

1. Create stack
2. Set top = NULL
```

`top` stores the address of the top element of stack.

---

### Step 3: Push Operation

**Purpose:** Insert element at top.

```text
PUSH(data)

1. Create new node
2. Store data in new node
3. Set new_node.next = top
4. Set top = new_node
5. Print "Element pushed"
```

Example:

```text
Before: 10 → 20
Push 5

After: 5 → 10 → 20
```

---

### Step 4: Pop Operation

**Purpose:** Remove top element.

```text
POP()

1. If top == NULL
      Print "Stack Underflow"
      Return

2. Store top in temp
3. Move top = top.next
4. Print temp.data
5. Delete temp
```

Example:

```text
Before: 5 → 10 → 20
Pop

After: 10 → 20
```

---

### Step 5: Peek Operation

**Purpose:** View top element.

```text
PEEK()

1. If top == NULL
      Print "Stack Empty"

2. Else
      Print top.data
```

Example:

```text
Stack: 5 → 10 → 20

Output = 5
```

---

### Step 6: Display Operation

**Purpose:** Show all stack elements.

```text
DISPLAY()

1. If top == NULL
      Print "Stack Empty"
      Return

2. temp = top
3. While temp != NULL
      Print temp.data
      temp = temp.next
4. Stop
```

Example:

```text
Stack = 5 → 10 → 20

Output: 5 10 20
```

---

### Step 7: Main Menu Algorithm

```text
MAIN()

1. Create Stack object s

2. Repeat until user exits

      Display menu:
      1. Push
      2. Pop
      3. Peek
      4. Display
      5. Exit

3. Input choice

4. If choice = 1
        Input data
        Call PUSH(data)

5. Else if choice = 2
        Call POP()

6. Else if choice = 3
        Call PEEK()

7. Else if choice = 4
        Call DISPLAY()

8. Else if choice = 5
        Exit program

9. Else
        Print Invalid Choice
```


