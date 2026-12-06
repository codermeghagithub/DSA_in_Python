class Deque:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # Check empty
    def isEmpty(self):
        return self.front == -1

    # Check full
    def isFull(self):
        return self.rear == self.size - 1 and self.front == 0

    # Insert at front
    def insertFront(self, value):
        if self.isFull():
            print("Overflow (Deque is Full)")
            return

        if self.isEmpty():
            self.front = self.rear = 0
        elif self.front > 0:
            self.front -= 1
        else:
            print("No space at front")
            return

        self.queue[self.front] = value
        print(value, "inserted at front")

    # Insert at rear
    def insertRear(self, value):
        if self.isFull():
            print("Overflow (Deque is Full)")
            return

        if self.isEmpty():
            self.front = self.rear = 0
        elif self.rear < self.size - 1:
            self.rear += 1
        else:
            print("No space at rear")
            return

        self.queue[self.rear] = value
        print(value, "inserted at rear")

    # Delete from front
    def deleteFront(self):
        if self.isEmpty():
            print("Underflow (Deque is Empty)")
            return

        removed = self.queue[self.front]
        print(removed, "deleted from front")

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front += 1

    # Delete from rear
    def deleteRear(self):
        if self.isEmpty():
            print("Underflow (Deque is Empty)")
            return

        removed = self.queue[self.rear]
        print(removed, "deleted from rear")

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.rear -= 1

    # Display
    def display(self):
        if self.isEmpty():
            print("Deque is Empty")
            return

        print("Deque elements:", end=" ")
        for i in range(self.front, self.rear + 1):
            print(self.queue[i], end=" ")
        print()


size = int(input("Enter size of deque: "))
dq = Deque(size)

while True:
    print("\n1. Insert at Front")
    print("2. Insert at Rear")
    print("3. Delete from Front")
    print("4. Delete from Rear")
    print("5. Display")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        val = int(input("Enter value: "))
        dq.insertFront(val)

    elif choice == 2:
        val = int(input("Enter value: "))
        dq.insertRear(val)

    elif choice == 3:
        dq.deleteFront()

    elif choice == 4:
        dq.deleteRear()

    elif choice == 5:
        dq.display()

    elif choice == 6:
        break

    else:
        print("Invalid choice")        