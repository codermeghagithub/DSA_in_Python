# # # python do not have array so List 
# # # **list2d=[[5,20,30],[7,-10,9],[1,21,6]]
# # # lest take this userinput


r=int(input("Enter row : "))
c=int(input("Enter column :"))

lis=[]

for i in range(r):
  f=list(map(int,input().split()))[:c]  # if i only use f=list(int,input().split())[:c]  it gives error : list expected at most 1 argument, got 2  why ?
#   map() applies the conversion function to every element.
# list() collects the results into a list.

  lis.append(f)
print("Row wise : ")
for i in range(r):
  for j in range(c):
    print(lis[i][j],end=" ")
  print()

print("Column -wise: ")
for j in range(c):
  for i in range(r):
    print(lis[i][j],end=" ")
  print()


# f=list(map(int,input().split()))
