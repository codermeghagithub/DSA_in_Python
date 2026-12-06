def selection(lis):
   n=len(lis)
   for i in range(n):
      min_ele=i
      for j in range(i+1,n):
         if(lis[j]<lis[min_ele]):
            min_ele=j
      temp=lis[i]
      lis[i]=lis[min_ele]
      lis[min_ele]=temp
   return lis  
            
def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True

def main():
  lis=[]
  n=input("Enter a size:")
  while(n.isdigit()==False):
     n=input("Enter a int size:")
  n=int(n)
  for i in range(n):
     ele=input("Enter  data:")
     while(ele.isdigit()==False):
        ele=input("Enter int data:")
     ele=int(ele)
     lis.append(ele)

  return lis

r=main()
if is_sorted(r):
   print("Array isalready sorted")
else:   
   res=selection(r)
   print("Sorted list:",res)


     


