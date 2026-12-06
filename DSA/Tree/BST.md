## Infix to Postfix

Example

Infix:
A + B * C

Postfix:
ABC*+

### Algorithm (Using Stack)
Initialize an empty stack for operators.
Initialize an empty output string.
Scan the infix expression from left to right.
For each character:
If operand (A–Z, a–z, 0–9) → add to output.
If ( → push to stack.
If ) → pop from stack and add to output until ( is found.
If operator (+, -, *, /, ^)
While stack is not empty and precedence of top operator ≥ current operator
→ pop and add to output.
Push current operator into stack.
After scanning complete expression, pop all remaining operators to output.
Return postfix expression.
Precedence Table
Operator	Priority
^	3
*, /	2
+, -	1


## Infix to Prefix

Example

Infix:
A + B * C

Prefix:
+A*BC

Idea Behind Conversion

To convert Infix → Prefix, use this trick:

Reverse the infix expression.
Replace:
( with )
) with (
Convert the new expression to Postfix.
Reverse the postfix expression.
Result = Prefix.
Algorithm
Reverse the infix expression.
Change brackets:
( → )
) → (
Create an empty stack and empty output.
Scan expression from left to right.
For each character:
If operand → add to output.
If ( → push into stack.
If ) → pop until ( is found.
If operator:
While stack is not empty and precedence(top) ≥ precedence(current), pop to output.
Push current operator.
Pop all remaining operators.
Reverse the output.
Return prefix expression.
Precedence Table
Operator	Priority
^	3
*, /	2
+, -	1



```js 
def delete(self, root, key):

    # Case 0 : Tree empty
    if root is None:
        return root

    # Search the node
    if key < root.data:
        root.left = self.delete(root.left, key)

    elif key > root.data:
        root.right = self.delete(root.right, key)

    else:
        # Case 1 : No child
        if root.left is None and root.right is None:
            return None

        # Case 2 : One child
        elif root.left is None:
            return root.right

        elif root.right is None:
            return root.left

        # Case 3 : Two children
        # Find minimum in right subtree (Inorder Successor)
        temp = root.right
        while temp.left is not None:
            temp = temp.left

        # Replace value
        root.data = temp.data

        # Delete successor
        root.right = self.delete(root.right, temp.data)

    return root

```
Algorithm for deletion of BST =>


    Step 1: If root = NULL
            Return root

Step 2: If key < root.data
            root.left = DELETE(root.left, key)

Step 3: Else If key > root.data
            root.right = DELETE(root.right, key)

Step 4: Else (Node found)

        Case 1: If node has NO child
                    Return NULL

        Case 2: If node has only RIGHT child
                    Return root.right

        Case 3: If node has only LEFT child
                    Return root.left

        Case 4: If node has TWO children

                a) Find minimum element in right subtree
                   (Inorder Successor)

                b) Copy successor value to current node

                c) Delete successor node from right subtree

                   root.right = DELETE(root.right, successor.data)

Step 5: Return root





## Insertion Algorithm (Short Form)
Algorithm INSERT(value)
``` 
Step 1: Create new node.

Step 2: If root is NULL
            root = new node
            return

Step 3: Start current = root

Step 4: Repeat until break

        If value < current.data

             If leftThread = False
                   move to left child
             Else
                   break

        Else

             If rightThread = False
                   move to right child
             Else
                   break

Step 5: If value < parent.data

            new.left = parent.left
            new.right = parent

            parent.left = new
            parent.leftThread = False

        Else

            new.left = parent
            new.right = parent.right

            parent.right = new
            parent.rightThread = False

Step 6: Stop
2. Leftmost Function Algorithm
Algorithm LEFTMOST(node)

Repeat while node.leftThread = False
       node = node.left

Return node
3. Inorder Traversal Algorithm (Very Important)
Algorithm INORDER()

Step 1: current = LEFTMOST(root)

Step 2: Repeat while current != NULL

            Print current.data

            If current.rightThread = True
                  current = current.right

            Else
                  current = LEFTMOST(current.right)

Step 3: Stop
Logic to Remember (Fast Revision)

Tree:

      50
     /  \
   30    70

Thread means:

leftThread = True → left stores predecessor
rightThread = True → right stores successor

Example:

20 → 30 → 40 → 50 → 60 → 70 → 80