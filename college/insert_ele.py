# def Array_ins_del(list1,n):
# def Display_arr(arr,n):
#     for i in range(n):
#      print(list1[i])
   
# def insert(arr,ele): 
#   idx=int(input("Enter the index of the array:"))
#   ele=int(input("Add an ele in arr:"))
#   for i in range(0,len(list1)):
#     list1[i+1]=arr[i]
   
#   list1.insert(idx,ele)
#   def delete_ele(arr,ele):
   
    
  
#   n=int(input("Enter the size of array "))
#   for i in range(n):
#     list1.append(int(input("Enter  ele of errar:")))
#     Display()


# res=Array_ins_del(list1,n)


# # **using array module in python 
# from array import *;
# val=array('i',[1,2,3,4,5])
# for i in range(0,len(val)):
#   print(val[i], end=" ")

                      

# ** 
# ✅ Understanding This Line
# for i in range(len(lis)-1, idx, -1):
# 🔹 Format of range()
# range(start, stop, step)
# start → where to begin
# stop → where to stop (NOT included)
# step → how to move



# def get_integer():
#   val=input("Enter a number :")

#   while val.isdigit()==False:
#     print("Invalid input")
#     val=input("Enter nuber :")
#   return int(val)  

# # Create arr
# def create_arr():
#   lis=[]

#   print("Enter size of arr:")
#   n=get_integer()

#   for i in range(n):
#      print(f"Enter ele of arr:{i}")
#      lis.append(get_integer())
#   return lis

# def Display(lis):
#    print("travers the array:")
#    for i in range (len(lis)):
#      print(lis[i],end=' ')

# # Insert
# def insert_ele(lis):
#   print("Enter idx :")
#   idx=get_integer()

#   if 0<=idx and idx<=len(lis):
#      print("Enter ele:")
#      ele=get_integer()

#      lis.append(0)
#      for i in range(len(lis)-1,idx,-1):
#         lis[i]=lis[i-1]

#      lis[idx]=ele   
#      print("Inserted")
#   else:
#     print("Invalid index")


# # del
# def Delete_ele(lis):
#    print("Enter index which you want to delete:")
#    idx=get_integer()
#    if idx<0 or idx>=len(lis):
#       print("Invalid idx")
#    else:   
#       lis.pop(idx)
#       # lis[i]=lis[idx+1]
#       print("Deleted ")     

# arr = create_arr()

# while True:
#     print("\n1. Traverse")
#     print("2. Insert")
#     print("3. Delete")
#     print("4. Exit")
    
#     choice = input("Enter choice: ")
    
#     if choice == '1':
#         Display(arr)
        
#     elif choice == '2':
#         insert_ele(arr)
        
#     elif choice == '3':
#         Delete_ele(arr)
        
#     elif choice == '4':
#         print("Program Ended")
#         break
        
#     else:
#         print("❌ Wrong choice")






def getInteger():
  val=input("Enter ele:")
  while val.isdigit()==False:
    print("Invalit inp")
    val=input("Enter ele:")
  return int(val)


def create_lis():
  lis=[]

  print("Enter size of arr")
  n=getInteger()

  print("Enter ele of arr")
  for i in range(n):
    lis.append(getInteger())
  return lis

def display(lis):
  for i in range(len(lis)):
    print(lis[i],end=" ")

def insert_ele(lis):
  print("Enter idx:")
  idx=getInteger()
  
  if 0<=idx and idx<=len(lis):
     print("insert ele which you want :")
     ele=getInteger()
     lis.insert(idx,ele)
     print("Inserted")
  else:
    print("Invalid idx")

def delete_ele(lis):
  print("Enter idx:")
  idx=getInteger()

  if idx>=0 and idx<len(lis):
    lis.pop(idx)
    print ("Deleted")


arr=create_lis()  # *obj creation
while True:
   print("\n1. Traversal:")
   print("\n2. Insert:")
   print("\n3. Delete:")
   print("\n4. Exit : ")
   ch=input("Enter  choice:")
   if ch=='1':
     display(arr)
   elif ch=='2':
     insert_ele(arr) 
   elif ch=='3':
     delete_ele(arr)
   elif ch=='4':  
     print("Program is ended") 
     break  
   else:
       print("❌ Wrong choice") 

     



