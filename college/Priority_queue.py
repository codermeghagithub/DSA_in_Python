class Priority:
  def __init__(self,size):
    self.queue=[]
    self.size=size
  def IsEmpty(self):
    return len(self.queue)==0


  def isFull(self):   
    return len(self.queue)==self.size
  
  def enqueue(self,data,priority):
    if self.isFull():
      print("Queue is full")
      return 
    
    # **it's create 2d array like
    item=[data,priority] 

    if self.IsEmpty():
      self.queue.append(item)

    else:  
      inserted=False

      for i in range (len(self.queue)):
        if priority>self.queue[i][1]:
          self.queue.insert(i,item)
          inserted=True
          break
        
      if not inserted:
          self.queue.append(item)
    print("Successfully Inserted") 



  def dequeue(self):
    if self.IsEmpty():
      print("Queue is Empty")
      return 
    
    deleted=self.queue.pop(0)
    print("Deleted element :",deleted[0])

  def Display(self):
    if self.IsEmpty():
      print("Queue is Empty.")
      
    else:
      print("\n queue elements are:")
      for i in self.queue:
        print("Element: ",i[0],"Priority:",i[1])

size=int(input("Enter size of Q:"))
q=Priority(size)

while True:
  print("\n 1.Insert: ")
  print("2.delete :")
  print("3. Display:")
  print("4.Exit")
  choice=int(input("Enter your choice:"))
  
  if (choice==1):
    data=int(input("Enter a data:"))
    priority=int(input("Enter priority value:"))
    q.enqueue(data,priority)
  elif(choice==2):
    q.dequeue()
  elif(choice==3):
    q.Display()
  elif(choice==4):
    print("Exit")
    break 
  else:
    print("Invalid choice😔")

