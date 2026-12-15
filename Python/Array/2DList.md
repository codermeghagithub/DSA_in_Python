
```py

r=int(input("Enter row : "))
c=int(input("Enter column :"))

lis=[]

for i in range(r):
  f=list(map(int,input().split()))[:c]  # if i only use f=list(int,input().split())[:c]  it gives error : list expected at most 1 argument, got 2  why ?
# **   map() applies the conversion function to every element.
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


f=list(map(int,input().split()))
```
**Explaination :**
Suppose cols = 3, and you accidentally type 4 numbers on one line: 5 20 3 99
input() — Reads everything you typed as one single string:

Python
"5 20 3 99"
**.split() —** Cuts that string wherever there is a space, turning it into a list of small strings:

Python
["5", "20", "3", "99"]
**map(int, ...)** — Converts every string inside that list into an actual integer (int):

Python
5, 20, 3, 99   # (ready to be packed into a list)
**list(...) — Packs those integers into a standard Python list:**

Python
[5, 20, 3, 99]
[:cols] (List Slicing) — Since cols = 3, [:3] keeps only the first 3 items (indices 0, 1, 2) and chops off anything extra (99):

Python
row = [5, 20, 3]
**Why [:cols] is Useful**
If you type the exact right number of values (5 20 3), [:3] keeps all 3: [5, 20, 3].

If a user or test case accidentally types extra numbers on that line (5 20 3 99), [:3] safely trims the extra number so your matrix row never becomes wider than cols (preventing bugs later).

**(Note: If you completely trust the input to always have the exact number of columns, you can leave out [:cols] and just write row = list(map(int, input().split())).)**