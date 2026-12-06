def create_lis():
  lis=[]
  n=input("Enter size of list:")
  while n.isdigit()==False:
    n=input("Enter integer type size :")
  n=int(n)
  
  for i in range(n):
    ele=input(f"Enter ele {i} : ")
    while ele.isdigit()==False:
      ele=input("Enter int type ele:")

    ele=int(ele)
    lis.append(ele)
  return lis  


def Bubble_s(lis):
   n=len(lis)
   for i in range(n-1):
      for j in range(0,n-i-1):
         if(lis[j]>lis[j+1]):
            t=lis[j]
            lis[j]=lis[j+1]
            lis[j+1]=t
   return lis
res=create_lis()
sort_lis=Bubble_s(res)
print("Sorted arr:",sort_lis)



