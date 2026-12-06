Here’s a **complete exam-style + concept-style note** for your unit on **Graphs** in **Data Structures**. I’ll cover **every topic one by one** in simple but standard language (good for university exams + understanding).

---

# 1. Graph

A **Graph** is a non-linear data structure consisting of **vertices (nodes)** and **edges (connections)**.

It is written as:

[
G=(V,E)
]

Where:

* **V = Set of Vertices**
* **E = Set of Edges**

Example:

```text
      A
     / \
    B---C
     \
      D
```

Here:

* Vertices = {A, B, C, D}
* Edges = {(A,B), (A,C), (B,C), (B,D)}

---

# 2. Graph Terminology

## (a) Vertex (Node)

Basic element of graph.

Example:

```text
A, B, C, D
```

---

## (b) Edge

Connection between two vertices.

Example:

```text
(A,B)
```

---

## (c) Adjacent Vertices

Two vertices connected directly by an edge.

Example:

```text
A ---- B
```

A and B are adjacent.

---

## (d) Degree

Number of edges connected to a vertex.

Example:

```text
A --- B --- C
```

Degree of B = 2

---

## (e) In-degree (Directed Graph)

Number of incoming edges.

Example:

```text
A → B ← C
```

In-degree of B = 2

---

## (f) Out-degree

Number of outgoing edges.

Example:

```text
B → A
B → C
```

Out-degree of B = 2

---

## (g) Path

Sequence of connected vertices.

Example:

```text
A → B → C → D
```

Path length = 3 edges

---

## (h) Cycle

Path starts and ends at same vertex.

Example:

```text
A → B → C → A
```

---

## (i) Connected Graph

Every vertex can reach every other vertex.

```text
A --- B --- C
      |
      D
```

---

## (j) Disconnected Graph

Some vertices cannot be reached.

```text
A --- B      C --- D
```

---

## (k) Weighted Graph

Edges have values (cost/distance).

```text
A ---5--- B
```

Weight = 5

---

## (l) Directed Graph (Digraph)

Edges have direction.

```text
A → B
```

---

## (m) Undirected Graph

Edges have no direction.

```text
A --- B
```

---

# 3. Representation of Graphs

Graphs can be represented mainly in **2 ways**.

---

# (A) Adjacency Matrix

It is a **2D array**.

If edge exists → 1
If edge does not exist → 0

Example:

```text
     A B C D

A    0 1 1 0
B    1 0 1 1
C    1 1 0 0
D    0 1 0 0
```

Graph:

```text
      A
     / \
    B---C
     \
      D
```

### Advantages

* Fast edge checking
* Simple implementation

### Disadvantages

* Wastes memory

Space complexity:

[
O(V^2)
]

---

# (B) Adjacency List

Each vertex stores list of connected vertices.

Example:

```text
A → B → C
B → A → C → D
C → A → B
D → B
```

### Advantages

* Saves memory

### Disadvantages

* Searching takes time

Space complexity:

[
O(V+E)
]

---

# 4. Path Matrix

A **Path Matrix** shows whether a path exists between vertices.

If path exists = 1
If no path = 0

Example:

Graph:

```text
A → B → C
```

Path Matrix:

```text
     A B C

A    0 1 1
B    0 0 1
C    0 0 0
```

Meaning:

* A can reach B → 1
* A can reach C → 1

---

# 5. Graph Traversal

Traversal means visiting all nodes.

Two methods:

1. BFS
2. DFS

---

# 6. BFS (Breadth First Search)

BFS visits nodes **level by level**.

Uses **Queue (FIFO)**.

Example graph:

```text
        A
      /   \
     B     C
    / \     \
   D   E     F
```

Start from A.

Traversal:

```text
A → B → C → D → E → F
```

---

## BFS Algorithm

```text
Step 1: Start from source node

Step 2: Mark source visited

Step 3: Insert source into queue

Step 4: Repeat until queue empty

      Delete front node

      Visit all unvisited adjacent nodes

      Mark visited

      Insert into queue
```

---

## BFS Python Code

```python
from collections import deque

def bfs(graph, start):
    visited = set()
    q = deque()

    visited.add(start)
    q.append(start)

    while q:
        node = q.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                q.append(neighbour)

graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':[],
    'F':[]
}

bfs(graph,'A')
```

Output:

```text
A B C D E F
```

---

## Time Complexity

[
O(V+E)
]

---

# 7. DFS (Depth First Search)

DFS goes **deep first**.

Uses **Stack** (or recursion).

Example:

```text
        A
      /   \
     B     C
    / \
   D   E
```

Traversal:

```text
A → B → D → E → C
```

---

## DFS Algorithm

```text
Step 1: Start node

Step 2: Mark visited

Step 3: Push into stack

Step 4: Visit unvisited adjacent node

Step 5: Repeat until stack empty
```

---

## DFS Python Code

```python
def dfs(graph, node, visited):

    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)

graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':[],
    'D':[],
    'E':[]
}

visited = set()
dfs(graph,'A',visited)
```

Output:

```text
A B D E C
```

---

## Time Complexity

[
O(V+E)
]

---

# BFS vs DFS

| BFS                 | DFS                              |
| ------------------- | -------------------------------- |
| Uses Queue          | Uses Stack                       |
| Level wise          | Depth wise                       |
| Finds shortest path | Does not guarantee shortest path |
| More memory         | Less memory                      |
| FIFO                | LIFO                             |

---

# 8. Minimum Spanning Tree (MST)

A **Spanning Tree** connects all vertices without cycle.

A **Minimum Spanning Tree** has **minimum total edge weight**.

Conditions:

* Connect all vertices
* No cycle
* Minimum cost

For n vertices:

[
Edges=n-1
]

Example:

```text
      A
   2 / \ 3
    B---C
      1
```

Possible MST:

```text
B --- C = 1
A --- B = 2
```

Total cost = 3

---

# 9. Kruskal’s Algorithm

Used to find MST.

Idea:

* Sort edges by weight
* Pick smallest edge
* Avoid cycle

---

Example

```text
      A
   4 / \ 2
    B---C
      1
```

Edges:

```text
BC =1
AC =2
AB =4
```

Choose:

```text
BC =1
AC =2
```

Total cost = 3

---

## Kruskal Algorithm

```text
Step 1: Sort edges in ascending order

Step 2: Select smallest edge

Step 3: Check cycle

Step 4: If no cycle, include edge

Step 5: Repeat until n-1 edges selected
```

---

## Python Code

```python
def kruskal(edges):

    edges.sort(key=lambda x: x[2])

    mst = []

    for edge in edges:
        mst.append(edge)

    return mst

edges = [
    ('B','C',1),
    ('A','C',2),
    ('A','B',4)
]

print(kruskal(edges))
```

---

## Time Complexity

[
O(E\log E)
]

---

# 10. Prim’s Algorithm

Also used for MST.

Idea:

* Start from one vertex
* Select minimum weight edge
* Expand tree gradually

---

Example

```text
      A
   4 / \ 2
    B---C
      1
```

Start from A

Choose:

```text
A-C =2
C-B =1
```

Total cost = 3

---

## Prim Algorithm

```text
Step 1: Start from any vertex

Step 2: Find minimum edge connected to tree

Step 3: Add new vertex

Step 4: Repeat until all vertices covered
```

---

## Python Code

```python
import heapq

def prim(graph,start):

    visited=set()
    min_heap=[(0,start)]

    while min_heap:

        weight,node=heapq.heappop(min_heap)

        if node not in visited:

            visited.add(node)
            print(node,end=" ")

            for neighbor,w in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap,(w,neighbor))


graph={
    'A':[('B',4),('C',2)],
    'B':[('A',4),('C',1)],
    'C':[('A',2),('B',1)]
}

prim(graph,'A')
```

---

## Time Complexity

[
O(E\log V)
]

---

# Kruskal vs Prim

| Kruskal               | Prim                     |
| --------------------- | ------------------------ |
| Edge based            | Vertex based             |
| Sort all edges        | Start from one vertex    |
| Uses Union Find       | Uses Priority Queue      |
| Good for sparse graph | Good for dense graph     |
| Can start anywhere    | Must start from a vertex |

---

# Short Exam Definitions (Important)

### Graph

Collection of vertices and edges.

### BFS

Level order traversal using queue.

### DFS

Depth first traversal using stack.

### MST

Tree connecting all vertices with minimum cost.

### Kruskal

Choose smallest edge without cycle.

### Prim

Grow tree by selecting minimum edge from current tree.

### Path Matrix

Matrix showing existence of path between vertices.

---

## Very Important Exam Questions

1. Define graph and explain graph terminology.
2. Explain adjacency matrix and adjacency list.
3. What is path matrix?
4. Explain BFS with algorithm and example.
5. Explain DFS with algorithm and example.
6. What is minimum spanning tree?
7. Explain Kruskal’s algorithm with example.
8. Explain Prim’s algorithm with example.
9. Differentiate BFS and DFS.
10. Differentiate Prim and Kruskal.

## BFS Algorithm
BFS(G, start)

Step 1: Create an empty queue.
Step 1: Start from source vertex.

Step 2: Mark source vertex as visited.

Step 3: Insert source vertex into queue.

Step 4: Repeat while queue is not empty

        a) Delete front element from queue

        b) Print/Process that element

        c) Visit all adjacent vertices

        d) If adjacent vertex is unvisited

              Mark it visited

              Insert it into queue              

Step 5: Stop when queue becomes empty.

Time Complexity
O(V+E)

Where:

V = Number of vertices
E = Number of edges   


### DFS Algorithm
Step 1: Start from the source vertex.

Step 2: Mark the current vertex as visited.

Step 3: Print/Process the current vertex.

Step 4: Visit all adjacent vertices one by one.

Step 5: For every unvisited adjacent vertex,
        call DFS recursively.

Step 6: Repeat until all vertices are visited.



###  Short Exam Algorithm
KRUSKAL(Graph)

1. Sort all edges by weight

2. Create empty MST

3. For each edge

4. Check cycle

5. If cycle does not form

      Add edge to MST

6. Else discard edge

7. Repeat until V-1 edges selected

8. End


### Algorithm PRIM(G)

Step 1: Choose any starting vertex.

Step 2: Mark starting vertex as visited.

Step 3: Find minimum weight edge connected
        to visited vertex.

Step 4: Select that edge.

Step 5: Add new vertex to visited set.

Step 6: Repeat Step 3 to Step 5 until all
        vertices are visited.

Step 7: Stop when MST contains (V-1) edges.

Time Complexity
O(ElogV)

Where: