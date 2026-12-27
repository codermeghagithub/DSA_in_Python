# https://pynative.com/python-list-exercise-with-solutions/ (follow this for practice)


# **Calculate List Sum and Average
# def sum_avg(lis1):
#   t=0
#   avg=0
#   for i in range(len(lis1)):
#     t+=lis1[i]
#   for j in range(len(lis1)) :
#     avg=t/len(lis1)
#     return t,avg



# n=int(input("Enter size of :"))
# lis1=[]
# for i in range(n):
#     ele=int(input(f"Enter ele {i} : "))
    
#     lis1.append(ele)

# r=sum_avg(lis1)
# print("Sum and average =",r)



# **  Find Maximum and Minimum from List

def find_max_min(l1):
  max_val=l1[0]
  min_val=l1[0]
  for i in range(1,len(l1)): #** [10,2,34,1] so here 1=2 not 10 .10 Because index 0 is already considered during initialization
    
    if(l1[i]>max_val):  #
      max_val=l1[i]
    if(l1[i]<min_val)  :
      min_val=l1[i] 
    print("MAx ele=",max_val)  
    print("MAx ele=",min_val)
  return max_val,min_val  

n=int(input("enter size of list:"))
l1=[]
for i in range(n):
  val = int(input(f"Enter element {i + 1}: "))
  l1.append(val)

max_min=find_max_min(l1)  
print("MAx and Min ele is :",max_min)

