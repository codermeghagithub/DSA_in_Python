class Node:
  def __init__(self,data):
    self.data=data
    self.left=None
    self.right=None

class BST:
  def __init__(self):
    self.root=None   #** when I create obj it calllike self.root->tree.root

  def insert(self,root,val):
    if root is None:
      return Node(val)
    
    if val<root.data :
      root.left=self.insert(root.left,val)

    else:
      root.right=self.insert(root.right,val)
    return root

#    # **Inorder: Left Root Right

  def inorder(self,root):
    if root is not None:

        self.inorder(root.left)     
        print(root.data ,end=" ") 
        self.inorder(root.right)
#     # **Preorder: Root Left Right

  def preorder(self,root):
    if root is not None:
      print(root.data ,end=" ")
      self.preorder(root.left)
      self.preorder(root.right) 
#     # Postorder: Left Right Root

  def postorder(self,root):
    if root is not None:
      self.postorder(root.left)
      self.postorder(root.right)
      print(root.data ,end=" ")

  def Min_ele(self,root):
    if root is None:
      return None
    while root.left is not None :
      root=root.left

    return root.data  
    
  def Max_ele(self,root):
    if root is None:
      return None
    while root.right is not None :
      root=root.right

    return root.data  
    

  def find_ele(self, root, key, path="Root"):
    if root is None:
        return "Not found"

    if root.data == key:
        return path

    if key < root.data:
        return self.find_ele(root.left, key, path + " -> Left")
    else:
        return self.find_ele(root.right, key, path + " -> Right")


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
      

tree=BST()

n=int(input("Enter number od nodes: "))

for i in range(n):
  val=int(input("Enter a value: "))
  tree.root=tree.insert(tree.root,val)

print("\nInorder traversal:")
tree.inorder(tree.root)
print("\npreorder traversal:")
tree.preorder(tree.root)
print("\nPost traversal:")
tree.postorder(tree.root)

print("\nMinelement is :",tree.Min_ele(tree.root))

print("\nMAximim element is :",tree.Max_ele(tree.root))
print


delete_val = int(input("Enter value to delete: "))

tree.root = tree.delete(tree.root, delete_val)

print("\nAfter deletion Inorder Traversal:")
tree.inorder(tree.root)
key = int(input("Enter ele which you want to search: "))


result = tree.find_ele(tree.root, key)

if result == "Not found":
    print("Element Not Found")
else:
    print("Element Found")
    print("Position:", result)


# ** Easy but does not give position 
    # Search element
#     def search(self, root, key):
#       if root is None:
#         return None

#       if root.data == key:
#         return root      # return node

#       if key < root.data:
#         return self.search(root.left, key)
#       else:
#         return self.search(root.right, key)


# # Search
# key = int(input("Enter element to search: "))

# if tree.search(tree.root, key):
#     print("Element Found")
# else:
#     print("Element Not Found")
