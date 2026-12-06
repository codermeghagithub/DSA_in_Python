class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:

    # Insert manually
    def insert(self, root, value):
        if root is None:
            return Node(value)

        current = root

        while True:
            choice = input(f"Insert {value} to Left(L) or Right(R) of {current.data}: ")

            if choice.upper() == "L":
                if current.left is None:
                    current.left = Node(value)
                    break
                else:
                    current = current.left

            elif choice.upper() == "R":
                if current.right is None:
                    current.right = Node(value)
                    break
                else:
                    current = current.right

            else:
                print("Invalid choice. Enter L or R.")

        return root

    # Inorder traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Main
tree = BinaryTree()
root = None

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input("Enter value: "))

    if root is None:
        root = Node(value)      # first node becomes root
    else:
        root = tree.insert(root, value)

print("Inorder Traversal:")
tree.inorder(root)

