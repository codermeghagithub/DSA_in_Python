# https://pynative.com/python-list-exercise-with-solutions/ (follow this for practice)

def sum_avg(lis1):
  t=0
  avg=0
  for i in range(len(lis1)):
    t+=lis1[i]
  for j in range(len(lis1)) :
    avg=t/len(lis1)
    return t,avg



n=int(input("Enter size of :"))
lis1=[]
for i in range(n):
    ele=int(input(f"Enter ele {i} : "))
    
    lis1.append(ele)

r=sum_avg(lis1)
print("Sum and average =",r)
