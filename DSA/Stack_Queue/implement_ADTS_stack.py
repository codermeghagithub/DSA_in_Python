# class Stack:
#     def __init__(self, size):
#         self.size = size
#         self.stack = [None] * size
#         self.top = -1

#     # Push operation
#     def push(self, data):
#         if self.top == self.size - 1:
#             print("Stack is Full")
#         else:
#             self.top = self.top + 1
#             self.stack[self.top] = data
#             print(data, "Inserted")

#     # Pop operation
#     def popElement(self):
#         if self.top == -1:
#             print("Stack is Empty")
#         else:
#             removed = self.stack[self.top]
#             self.stack[self.top] = None
#             self.top = self.top - 1
#             print("Deleted:", removed)

#     # Display operation
#     def display(self):
#         if self.top == -1:
#             print("Stack is Empty")
#         else:
#             print("Stack elements:")
#             for i in range(self.top, -1, -1):
#                 print(self.stack[i])


# size = int(input("Enter stack size: "))
# s = Stack(size)

# while True:
#     print("\n1.Push")
#     print("2.Pop")
#     print("3.Display")
#     print("4.Exit")

#     choice = int(input("Enter choice: "))

#     if choice == 1:
#         data = input("Enter element: ")
#         s.push(data)

#     elif choice == 2:
#         s.popElement()

#     elif choice == 3:
#         s.display()

#     elif choice == 4:
#         print("Program Ended")
#         break

#     else:
#         print("Invalid choice")


        # Linear Linked List(insert, delete and print) and stack using Linked List


class Stack:
  def __init__(self,size):
    self.size=size
    self.stack=[None]*size 
    self.top=-1

  def push(self,data):
    if (self.top==self.size-1):
      print("Overflow")  
    else:
      self.top+=1
      self.stack[self.top]=data 
      print(data,"Inserted")   

  def popele(self):
    if(self.top==-1):
      print("underflow")
    else:
      rem=self.stack[self.top]
      self.stack[self.top]=None 
      self.top-=1
      print(rem,"poped") 

  def peek(self):
    if(self.top==-1):
      print("inderflow")
    else:
      print("Peek ele:",self.stack[self.top])

  def display(self):
     if(self.top==-1):
        print("underflow")
     else:
          print("Ele are")
          for i in range(self.top,-1,-1):
            print(self.stack[i])

size=int(input("Enter size:"))
s1=Stack(size)
while(1):
     print("\n1.Push")
     print("2.Pop")
     print("3.Display")
     print("4.Exit")

     ch = int(input("Enter choice: "))

     if(ch==1):
        data=int(input("Enter ele"))
        s1.push(data)
     elif ch== 2:
      s1.popele()

     elif ch == 3:
        s1.peek()
     elif(ch==4):
        s1.display()   

     elif ch== 5:
        print("Program Ended")
        break

     else:
        print("Invalid choice")
  

        
    
