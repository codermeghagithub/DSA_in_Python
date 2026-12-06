class CircularQueue:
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
        return (self.rear + 1) % self.size == self.front

    # Insert (enqueue)
    def insert(self, value):
        if self.isFull():
            print("Overflow (Queue is Full)")
            return

        if self.isEmpty():
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size

        self.queue[self.rear] = value
        print(value, "inserted")

    # Delete (dequeue)
    def delete(self):
        if self.isEmpty():
            print("Underflow (Queue is Empty)")
            return

        removed = self.queue[self.front]
        print(removed, "deleted")

        # Only one element
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    # Display
    def display(self):
        if self.isEmpty():
            print("Queue is Empty")
            return

        print("Queue elements:", end=" ")

        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()



size = int(input("Enter queue size: "))
cq = CircularQueue(size)

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        val = int(input("Enter value: "))
        cq.insert(val)

    elif choice == 2:
        cq.delete()

    elif choice == 3:
        cq.display()

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice")