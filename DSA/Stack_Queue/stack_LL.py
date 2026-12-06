class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push operation
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        print(data, "pushed into stack")

    # Pop operation
    def pop(self):
        if self.top is None:
            print("Stack Underflow")
            return

        temp = self.top
        self.top = self.top.next
        print(temp.data, "popped from stack")

    # Peek operation
    def peek(self):
        if self.top is None:
            print("Stack is Empty")
        else:
            print("Top element is:", self.top.data)

    # Display stack
    def display(self):
        if self.top is None:
            print("Stack is Empty")
            return

        temp = self.top
        print("Stack elements are:")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# Main Program
s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter element: "))
        s.push(data)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid Choice")


 