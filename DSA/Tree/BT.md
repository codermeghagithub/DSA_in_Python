# Algorithm for Insertion in Normal Binary Tree

**Purpose:** Insert nodes in a binary tree where the user chooses whether to insert to the left or right.

---

# Algorithm 1: INSERT(root, value)

### Steps

1. If `root = NULL`
   → Create a new node with `value`
   → Return new node

2. Set `current = root`

3. Repeat forever (`while True`)

4. Ask user:
   **Insert value to Left(L) or Right(R) of current.data**

5. If choice = **L**

   * If `current.left = NULL`
     → Create new node
     → Assign to `current.left`
     → Stop loop (`break`)

   * Else
     → Move to left child

     ```text
     current = current.left
     ```

6. Else if choice = **R**

   * If `current.right = NULL`
     → Create new node
     → Assign to `current.right`
     → Stop loop (`break`)

   * Else
     → Move to right child

     ```text
     current = current.right
     ```

7. Else
   → Print **Invalid choice**

8. Return `root`

---

### Pseudocode

```text id="ib0z12"
INSERT(root, value)

IF root == NULL
      CREATE new node(value)
      RETURN new node

current = root

WHILE TRUE

      INPUT choice (L or R)

      IF choice == L

            IF current.left == NULL
                  current.left = new node(value)
                  BREAK

            ELSE
                  current = current.left

      ELSE IF choice == R

            IF current.right == NULL
                  current.right = new node(value)
                  BREAK

            ELSE
                  current = current.right

      ELSE
            PRINT Invalid Choice

RETURN root
```

---

# Algorithm 2: INORDER Traversal

**Purpose:** Visit nodes in Left → Root → Right order.

### Steps

1. If `root` is not NULL

2. Traverse left subtree

3. Print root data

4. Traverse right subtree

---

### Pseudocode

```text id="5x1nmk"
INORDER(root)

IF root != NULL

      CALL INORDER(root.left)

      PRINT root.data

      CALL INORDER(root.right)
```

---

# Main Program Algorithm

### Steps

1. Create BinaryTree object

2. Set `root = NULL`

3. Input number of nodes `n`

4. Repeat `n` times

   a. Input value

   b. If root is NULL
   → Make first node root

   c. Else
   → Call INSERT(root, value)

5. Call INORDER(root)

---

### Pseudocode

```text id="7wxiw3"
START

Create BinaryTree object

root = NULL

INPUT n

FOR i = 1 to n

      INPUT value

      IF root == NULL
            root = new Node(value)

      ELSE
            CALL INSERT(root, value)

PRINT Inorder Traversal

CALL INORDER(root)

STOP
```

---

### Example

Input:

```text id="slnqcg"
10   ← root

30   → L of 10

5    → R of 10

40   → L of 10, then L of 30
```

Tree:

```text id="snn6qf"
        10
       /  \
      30   5
     /
    40
```

Inorder:

```text id="53bfm1"
40 30 10 5
```

**normal Binary Tree insertion**, because **there is no BST rule (`<` or `>`)**. The **user decides the position.**

# Algorithm for Deletion in Normal Binary Tree

## Algorithm 1: DELETE(root, key)

**Purpose:** Delete a node from a normal binary tree.

**Steps:**

1. If `root = NULL`
   → Return `NULL`

2. If tree has only one node

   * If `root.data = key`
     → Return `NULL`
   * Else
     → Return `root`

3. Create a queue and insert `root`

4. Initialize

   * `key_node = NULL`  → stores node to delete
   * `temp = NULL` → stores deepest node

5. Repeat until queue is empty:

   a. Remove front node and store in `temp`

   b. If `temp.data = key`
   → Store `temp` in `key_node`

   c. If left child exists
   → Insert left child into queue

   d. If right child exists
   → Insert right child into queue

6. If `key_node` is found:

   a. Copy deepest node value into `key_node`

   ```text
   key_node.data = temp.data
   ```

   b. Delete deepest node by calling `DELETE_DEEPEST(root, temp)`

7. Return `root`

---

### Pseudocode

```text id="ytjlwm"
DELETE(root, key)

IF root == NULL
    RETURN NULL

IF root has no left and no right
    IF root.data == key
         RETURN NULL
    ELSE
         RETURN root

Create Queue
Insert root into Queue

key_node = NULL
temp = NULL

WHILE Queue is not empty

     temp = Delete front node

     IF temp.data == key
          key_node = temp

     IF temp.left exists
          Insert temp.left into Queue

     IF temp.right exists
          Insert temp.right into Queue

IF key_node != NULL

     key_node.data = temp.data

     CALL DELETE_DEEPEST(root, temp)

RETURN root
```

---

# Algorithm 2: DELETE_DEEPEST(root, d_node)

**Purpose:** Delete the deepest/rightmost node.

### Steps

1. Create queue and insert root

2. Repeat until queue is empty:

   a. Remove front node and store in `temp`

   b. If left child exists:

   * If left child = `d_node`
     → Set left child = NULL
     → Return

   * Else insert left child into queue

   c. If right child exists:

   * If right child = `d_node`
     → Set right child = NULL
     → Return

   * Else insert right child into queue

---

### Pseudocode

```text id="m8b50q"
DELETE_DEEPEST(root, d_node)

Create Queue
Insert root into Queue

WHILE Queue is not empty

     temp = Delete front node

     IF temp.left exists

          IF temp.left == d_node
               temp.left = NULL
               RETURN

          Insert temp.left into Queue

     IF temp.right exists

          IF temp.right == d_node
               temp.right = NULL
               RETURN

          Insert temp.right into Queue
```

---

## Example Dry Run

Tree:

```text id="vf3f2s"
        10
       /  \
      20   30
     /  \
    40   50
```

Delete `20`

Traversal finds:

* `key_node = 20`
* deepest node = `50`

Replace:

```text id="7iflt8"
20 → 50
```

Delete original deepest node.

Final tree:

```text id="0izfop"
        10
       /  \
      50   30
     /
    40
```

---

### Time Complexity

* Level order traversal = **O(n)**
* Delete deepest node = **O(n)**

Total:

```text id="r7p3ol"
O(n)
```

(You can write this directly for exam answers.)
