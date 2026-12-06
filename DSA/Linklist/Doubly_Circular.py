class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyCircularLL:
    def __init__(self):
        self.head = None

    # Insert at end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return

        last = self.head.prev

        last.next = new_node
        new_node.prev = last
        new_node.next = self.head
        self.head.prev = new_node

    # Delete a node
    def delete(self, key):
        if self.head is None:
            print("List is Empty")
            return

        current = self.head

        while True:
            if current.data == key:

                # Only one node
                if current.next == current:
                    self.head = None

                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev

                    if current == self.head:
                        self.head = current.next

                print(key, "deleted")
                return

            current = current.next

            if current == self.head:
                break

        print("Element not found")

    # Display forward
    def display_forward(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head

        print("Forward Traversal:")
        while True:
            print(temp.data, end=" ")
            temp = temp.next

            if temp == self.head:
                break
        print()

    # Display backward
    def display_backward(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head.prev

        print("Backward Traversal:")
        while True:
            print(temp.data, end=" ")
            temp = temp.prev

            if temp == self.head.prev:
                break
        print()


# Main Program
dll = DoublyCircularLL()

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Display Forward")
    print("4. Display Backward")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter element: "))
        dll.insert(data)

    elif choice == 2:
        key = int(input("Enter element to delete: "))
        dll.delete(key)

    elif choice == 3:
        dll.display_forward()

    elif choice == 4:
        dll.display_backward()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid Choice")